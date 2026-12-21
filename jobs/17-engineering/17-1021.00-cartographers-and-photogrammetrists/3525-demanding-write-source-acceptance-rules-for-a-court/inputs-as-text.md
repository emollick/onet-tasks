# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Lewis\_to\_Simpson\_2026-08-07.eml

[Open the file](inputs/Lewis_to_Simpson_2026-08-07.eml) · email, 1 KB

```
From: Walter Lewis <wlewis@muldraughphotomap.com>
To: Stephen Simpson <ssimpson@muldraughphotomap.com>
Cc: Delia Franklin <dfranklin@muldraughphotomap.com>
Date: Fri, 07 Aug 2026 16:21:08 -0400
Subject: The 2012 standard

Stephen,

I put Rev. 2 of the source standard in the Tarrant folder. It is the last one
we issued. I wrote it when nearly everything we did was road widening, 1"=400'
highway prints, and I don't think it has been opened since you were deposed in
Hollis in March 2019. It went in there as Exhibit 14. Thomas Arnold was their
expert. He spent most of his rebuttal on rule 1 and rule 5, and he will have
kept his copy.

The trust's lawyers have already asked Leilani whether we have a written
standard. She told them yes.

Janet's permit list is in the folder too. Delia and I went through the highway
drawer at the archives twice and there is no film and no flight index for the
two loose prints.

I'm in Monday and then out until the 17th.

Walter
```

## MPMR\_Source\_Material\_Standard\_rev2\_2012.docx

[Open the file](inputs/MPMR_Source_Material_Standard_rev2_2012.docx) · Word document, 35 KB

**Muldraugh Photo & Map Research, LLC**

**Source Material Standard**

Revision 2, April 2, 2012. Prepared by W. Lewis. Approved by S. Simpson.

**Purpose**

This standard sets out what photographs, maps and drawings the firm will use as source material. It applies to all jobs.

**Rules**

> 1\. Photographs shall be 1:12,000 or larger. Maps shall be 1:4,800 or larger. Smaller scales may be used for general orientation only.
>
> 2\. Rectified images shall have an RMSE of 15 feet or less as reported by the software. Images over 15 feet shall not be used.
>
> 3\. Prints shall be scanned at 600 dpi or higher. Higher is better.
>
> 4\. The date of a source is the date marked on it. Undated items shall not be used.
>
> 5\. Any feature shown on a final map shall appear in at least two sources.
>
> 6\. Federal, state and county sources are preferred. Commercial reprints may be used if the source agency is named.
>
> 7\. Originals shall be returned within 30 days. Scans are kept for seven years.

**Rating**

Each source is rated Accept or Reject on the job sheet. A source that fails any one rule is rejected.

| **Item**             | **Scale** | **RMSE, ft** | **Rating**     |
|----------------------|-----------|--------------|----------------|
| Highway print 98-114 | 1:4,800   | 3.1          | Accept         |
| County topo sheet 22 | 1:2,400   | 2.0          | Accept         |
| USDA print, 1971     | 1:20,000  | 11.6         | Reject, rule 1 |
| Subdivision plat     | 1:1,200   | 22.4         | Reject, rule 2 |

Example ratings, Bullitt County road job, 2011.

**Revisions**

Rev. 0, June 2008. First issue.

Rev. 1, January 2010. Rule 6 added.

Rev. 2, April 2012. Rule 3 raised from 300 to 600 dpi.

## fit\_log\_2026-08-06.txt

[Open the file](inputs/fit_log_2026-08-06.txt) · text, 4 KB

```
FIT LOG   job 26-041 Tarrant yard   D. Howard   8/6/2026
Project CRS: NAD 83 / Kentucky Single Zone, US survey feet
Point file: fit_points_2026-08-06.csv   role C = used in the fit, K = held out
Printout gives RMSE for C points only. K residuals are in the point file, I did not summarize them.
fit_ = where the fitted image puts the point, ref_ = where the reference puts it. d = fit minus ref, feet.
==============================================================================

S-02   Fire insurance map, same sheet, corrected volume
   reference   S-30
   transform   affine (1st order)
   points      C 6   K 5
   RMSE (C)    1.62 ft
   note        Slabs of the old buildings still show on the ortho.

S-03   USDA aerial photograph KJ-14-77
   reference   S-30
   transform   affine (1st order)
   points      C 8   K 7
   RMSE (C)    4.04 ft

S-06   USDA aerial photograph KJ-1E-31
   reference   S-30
   transform   polynomial, 2nd order
   points      C 6   K 0
   RMSE (C)    0.00 ft
   note        Print curl, so went to second order. Only found six points I trusted. All used.

S-08   USDA aerial photographs KJ-3R-88, 89
   reference   S-30
   transform   affine (1st order)
   points      C 10   K 9
   RMSE (C)    3.92 ft
   note        Frame 88. Frame center from fiducials: col 10800 row 10800.

S-10   USDA aerial photograph KJ-5AA-118
   reference   S-30
   transform   affine (1st order)
   points      C 9   K 9
   RMSE (C)    4.82 ft
   note        Frame center from fiducials: col 5400 row 5400. Not many roads out here in 1960, so took whatever was sharp.

S-11   Highway photographs, untitled
   reference   S-30
   transform   spline
   points      C 12   K 9
   RMSE (C)    0.00 ft
   note        First print. Tried affine, then spline. Spline came out perfect, kept it.

S-12   USGS 7.5-minute quadrangle
   reference   graticule (NAD 27 to 83)
   transform   affine (1st order)
   points      C 12   K 4
   RMSE (C)    2.71 ft
   note        Fitted to the printed graticule ticks.

S-15   Planning Commission topographic map, sheet 47
   reference   sheet grid (NAD 27 to 83)
   transform   affine (1st order)
   points      C 13   K 3
   RMSE (C)    0.69 ft
   note        Fitted to the printed grid ticks, sheet grid converted from NAD 27.

S-16   USDA aerial photographs KJ-2HH-41, 42
   reference   S-08 (rectified)
   transform   affine (1st order)
   points      C 9   K 8
   RMSE (C)    5.19 ft
   note        Frame 41. Ortho server was down that afternoon so I read the coordinates off my rectified S-08 instead. Same points, so should be the same thing.

S-18   Declassified reconnaissance frame, KH-4A forward camera
   reference   S-30
   transform   polynomial, 2nd order
   points      C 14   K 6
   RMSE (C)    11.84 ft
   note        Panoramic, affine was hopeless.

S-20   Highway photographs 70-HD-3-112, 113
   reference   S-30
   transform   affine (1st order)
   points      C 10   K 10
   RMSE (C)    2.71 ft
   note        Frame 112.

S-21   USGS 7.5-minute quadrangle, photorevised
   reference   graticule (NAD 27 to 83)
   transform   affine (1st order)
   points      C 12   K 4
   RMSE (C)    2.07 ft
   note        Graticule ticks, same as S-12.

S-22   Planning Commission photographs 4-17, 4-18
   reference   S-30
   transform   affine (1st order)
   points      C 9   K 12
   RMSE (C)    1.29 ft
   note        4-17. Loads of points.

S-24   National High Altitude Photography, frame 142-61, 62
   reference   S-30
   transform   affine (1st order)
   points      C 10   K 10
   RMSE (C)    5.26 ft
   note        142-61.

==============================================================================
Not fitted: everything else. S-28 came in on its own grid, it lines up with the plates in S-23.
All fits under 15 ft.
```

## fit\_points\_2026-08-06.csv

[Open the file](inputs/fit_points_2026-08-06.csv) · CSV table, 28 KB

| source\_id | pt | role | description | ref | px\_col | px\_row | ref\_E | ref\_N | fit\_E | fit\_N | dE | dN | dist |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S-02 | B1 | C | SW cor cooper shop, sheet bldg 3 | S-30 | 3313.6 | 4836.1 | 4887985.7 | 3953343.1 | 4887986.0 | 3953342.0 | 0.3 | -1.1 | 1.1 |
| S-02 | B4 | C | SE cor stave dryer slab | S-30 | 4732.2 | 5736.3 | 4888288.9 | 3953048.1 | 4888286.9 | 3953049.5 | -2.0 | 1.4 | 2.4 |
| S-02 | B5 | C | NE cor warehouse A | S-30 | 5451.4 | 4501.1 | 4888525.7 | 3953315.4 | 4888527.3 | 3953314.0 | 1.6 | -1.4 | 2.1 |
| S-02 | B7 | C | NW cor office | S-30 | 2507.8 | 5177.3 | 4887770.4 | 3953300.4 | 4887770.9 | 3953300.2 | 0.5 | -0.2 | 0.5 |
| S-02 | B10 | C | cor warehouse B | S-30 | 3991.6 | 6401.0 | 4888070.3 | 3952925.4 | 4888070.9 | 3952925.4 | 0.6 | 0.0 | 0.6 |
| S-02 | B11 | C | cor dwelling, Tarrant Ln | S-30 | 3975.9 | 3662.5 | 4888210.3 | 3953592.9 | 4888209.3 | 3953594.4 | -1.0 | 1.5 | 1.8 |
| S-02 | B2 | K | SE cor cooper shop | S-30 | 4713.0 | 4331.8 | 4888352.0 | 3953391.0 | 4888355.2 | 3953393.2 | 3.2 | 2.2 | 3.9 |
| S-02 | B3 | K | NW cor stave dryer slab | S-30 | 3325.5 | 5879.1 | 4887935.6 | 3953083.5 | 4887934.8 | 3953087.0 | -0.8 | 3.5 | 3.6 |
| S-02 | B6 | K | SE cor warehouse A | S-30 | 5872.6 | 5648.8 | 4888574.1 | 3953014.1 | 4888570.9 | 3953012.3 | -3.2 | -1.8 | 3.7 |
| S-02 | B8 | K | SW cor office | S-30 | 2745.3 | 5669.6 | 4887804.7 | 3953167.2 | 4887803.5 | 3953167.9 | -1.2 | 0.7 | 1.4 |
| S-02 | B9 | K | int. property line / Tarrant Ln | S-30 | 4918.6 | 3779.9 | 4888433.3 | 3953519.2 | 4888434.2 | 3953517.3 | 0.9 | -1.9 | 2.1 |
| S-03 | G01 | C | CL int. Tarrant Ln / Stites Rd | S-30 | 5045.3 | 4571.0 | 4887887.3 | 3954083.8 | 4887889.1 | 3954084.1 | 1.8 | 0.3 | 1.8 |
| S-03 | G04 | C | CL RR xing, Tarrant Ln | S-30 | 5486.3 | 6035.5 | 4888606.1 | 3952082.5 | 4888611.2 | 3952084.0 | 5.1 | 1.5 | 5.3 |
| S-03 | G14 | C | S headwall, pipe culvert, river rd | S-30 | 3334.3 | 3464.7 | 4885434.4 | 3955494.2 | 4885431.5 | 3955490.7 | -2.9 | -3.5 | 4.5 |
| S-03 | G15 | C | CL int. Cane Run Rd / Bohne Av | S-30 | 7571.6 | 3519.9 | 4891317.4 | 3955736.9 | 4891315.7 | 3955734.9 | -1.7 | -2.0 | 2.6 |
| S-03 | G16 | C | CL farm lane / river rd | S-30 | 3382.1 | 7228.2 | 4885785.0 | 3950272.1 | 4885781.0 | 3950268.6 | -4.0 | -3.5 | 5.3 |
| S-03 | G17 | C | CL RR xing, Cane Run Rd | S-30 | 6062.7 | 7535.7 | 4889526.2 | 3950041.1 | 4889523.9 | 3950044.6 | -2.3 | 3.5 | 4.2 |
| S-03 | G22 | C | CL int. river rd / ferry lane | S-30 | 2352.5 | 2772.8 | 4884015.2 | 3956372.9 | 4884017.0 | 3956377.1 | 1.8 | 4.2 | 4.6 |
| S-03 | G24 | C | CL int. river rd / Greenwood Rd | S-30 | 3995.0 | 8271.0 | 4886707.7 | 3948867.4 | 4886709.9 | 3948867.0 | 2.2 | -0.4 | 2.2 |
| S-03 | G02 | K | CL int. Stites Rd / section rd E | S-30 | 5918.1 | 4772.4 | 4889105.0 | 3953861.7 | 4889115.4 | 3953870.6 | 10.4 | 8.9 | 13.7 |
| S-03 | G07 | K | CL int. Stites Rd / Bohne Av | S-30 | 6519.7 | 4300.6 | 4889900.6 | 3954575.7 | 4889914.7 | 3954571.2 | 14.1 | -4.5 | 14.8 |
| S-03 | G09 | K | CL int. Tarrant Ln / Greenwood spur | S-30 | 5119.5 | 6534.5 | 4888143.9 | 3951372.0 | 4888139.7 | 3951363.4 | -4.2 | -8.6 | 9.6 |
| S-03 | G12 | K | CL RR xing, Bohne Av | S-30 | 5855.5 | 3767.3 | 4888957.1 | 3955258.5 | 4888952.9 | 3955261.4 | -4.2 | 2.9 | 5.1 |
| S-03 | G13 | K | CL int. Cane Run Rd / dairy drive | S-30 | 7206.6 | 6460.2 | 4891026.7 | 3951637.0 | 4891030.4 | 3951624.6 | 3.7 | -12.4 | 12.9 |
| S-03 | G18 | K | cor. stone wall, church lot | S-30 | 4911.4 | 2696.0 | 4887558.5 | 3956671.3 | 4887562.2 | 3956677.5 | 3.7 | 6.2 | 7.2 |
| S-03 | G20 | K | N headwall, river rd | S-30 | 2394.0 | 5479.8 | 4884281.0 | 3952630.5 | 4884278.3 | 3952621.5 | -2.7 | -9.0 | 9.4 |
| S-06 | G06 | C | SW cor foundation, pump house | S-30 | 3437.6 | 2982.9 | 4887311.5 | 3954742.7 | 4887311.5 | 3954742.7 | 0.0 | 0.0 | 0.0 |
| S-06 | G09 | C | CL int. Tarrant Ln / Greenwood spur | S-30 | 3899.9 | 4592.4 | 4888143.9 | 3951372.0 | 4888143.9 | 3951372.0 | 0.0 | 0.0 | 0.0 |
| S-06 | G13 | C | CL int. Cane Run Rd / dairy drive | S-30 | 5289.7 | 4412.9 | 4891026.7 | 3951637.0 | 4891026.7 | 3951637.0 | 0.0 | 0.0 | 0.0 |
| S-06 | G15 | C | CL int. Cane Run Rd / Bohne Av | S-30 | 5345.6 | 2438.5 | 4891317.4 | 3955736.9 | 4891317.4 | 3955736.9 | 0.0 | 0.0 | 0.0 |
| S-06 | G18 | C | cor. stone wall, church lot | S-30 | 3523.1 | 2056.5 | 4887558.5 | 3956671.3 | 4887558.5 | 3956671.3 | 0.0 | 0.0 | 0.0 |
| S-06 | G20 | C | N headwall, river rd | S-30 | 2028.7 | 4058.0 | 4884281.0 | 3952630.5 | 4884281.0 | 3952630.5 | 0.0 | 0.0 | 0.0 |
| S-08 | G01 | C | CL int. Tarrant Ln / Stites Rd | S-30 | 8684.1 | 7357.1 | 4887887.3 | 3954083.8 | 4887888.3 | 3954083.4 | 1.0 | -0.4 | 1.1 |
| S-08 | G05 | C | frog of switch, yard spur | S-30 | 11273.5 | 9704.4 | 4889730.4 | 3952496.1 | 4889726.6 | 3952497.2 | -3.8 | 1.1 | 4.0 |
| S-08 | G10 | C | fence cor, cemetery NW | S-30 | 11954.0 | 8438.2 | 4890177.2 | 3953385.5 | 4890177.3 | 3953388.4 | 0.1 | 2.9 | 2.9 |
| S-08 | G11 | C | center of cattle guard, levee ramp | S-30 | 6238.4 | 10416.3 | 4886239.9 | 3951920.6 | 4886242.6 | 3951916.4 | 2.7 | -4.2 | 5.0 |
| S-08 | G14 | C | S headwall, pipe culvert, river rd | S-30 | 5200.1 | 5237.0 | 4885434.4 | 3955494.2 | 4885432.8 | 3955496.3 | -1.6 | 2.1 | 2.6 |
| S-08 | G15 | C | CL int. Cane Run Rd / Bohne Av | S-30 | 13677.1 | 5096.9 | 4891317.4 | 3955736.9 | 4891316.4 | 3955738.9 | -1.0 | 2.0 | 2.2 |
| S-08 | G17 | C | CL RR xing, Cane Run Rd | S-30 | 10902.7 | 13230.2 | 4889526.2 | 3950041.1 | 4889529.6 | 3950041.8 | 3.4 | 0.7 | 3.5 |
| S-08 | G20 | C | N headwall, river rd | S-30 | 3440.0 | 9311.7 | 4884281.0 | 3952630.5 | 4884280.6 | 3952635.7 | -0.4 | 5.2 | 5.2 |
| S-08 | G24 | C | CL int. river rd / Greenwood Rd | S-30 | 6796.3 | 14825.5 | 4886707.7 | 3948867.4 | 4886705.7 | 3948863.2 | -2.0 | -4.2 | 4.7 |
| S-08 | G27 | C | CL int. ferry lane / lock rd | S-30 | 10021.5 | 1047.1 | 4888707.1 | 3958494.7 | 4888708.6 | 3958489.4 | 1.5 | -5.3 | 5.5 |
| S-08 | G03 | K | N headwall, box culvert, Stites Rd | S-30 | 7294.3 | 9142.9 | 4886951.4 | 3952813.4 | 4886953.9 | 3952819.1 | 2.5 | 5.7 | 6.2 |
| S-08 | G07 | K | CL int. Stites Rd / Bohne Av | S-30 | 11603.2 | 6707.4 | 4889900.6 | 3954575.7 | 4889904.0 | 3954584.7 | 3.4 | 9.0 | 9.6 |
| S-08 | G09 | K | CL int. Tarrant Ln / Greenwood spur | S-30 | 8946.4 | 11268.6 | 4888143.9 | 3951372.0 | 4888137.6 | 3951370.8 | -6.3 | -1.2 | 6.4 |
| S-08 | G13 | K | CL int. Cane Run Rd / dairy drive | S-30 | 13103.5 | 10984.2 | 4891026.7 | 3951637.0 | 4891019.2 | 3951639.6 | -7.5 | 2.6 | 7.9 |
| S-08 | G18 | K | cor. stone wall, church lot | S-30 | 8304.0 | 3623.8 | 4887558.5 | 3956671.3 | 4887560.3 | 3956670.1 | 1.8 | -1.2 | 2.2 |
| S-08 | G19 | K | cemetery gate, ctr | S-30 | 14710.2 | 7936.3 | 4892082.7 | 3953787.8 | 4892082.5 | 3953784.3 | -0.2 | -3.5 | 3.5 |
| S-08 | G23 | K | CL RR xing, ferry lane | S-30 | 12519.8 | 2269.7 | 4890457.5 | 3957681.0 | 4890464.3 | 3957683.0 | 6.8 | 2.0 | 7.1 |
| S-08 | G30 | K | gate post, plant S gate | S-30 | 8386.2 | 9901.1 | 4887733.6 | 3952318.3 | 4887725.1 | 3952311.1 | -8.5 | -7.2 | 11.1 |
| S-08 | H01 | K | NE cor roof, grain elevator headhouse (118 ft) | S-30 | 13881.2 | 13521.9 | 4891585.0 | 3949906.7 | 4891602.8 | 3949890.2 | 17.8 | -16.5 | 24.3 |
| S-10 | G02 | C | CL int. Stites Rd / section rd E | S-30 | 7048.9 | 3926.9 | 4889105.0 | 3953861.7 | 4889111.0 | 3953855.2 | 6.0 | -6.5 | 8.8 |
| S-10 | G04 | C | CL RR xing, Tarrant Ln | S-30 | 6699.6 | 5212.0 | 4888606.1 | 3952082.5 | 4888602.8 | 3952077.7 | -3.3 | -4.8 | 5.8 |
| S-10 | G08 | C | E end bridge deck at grade, Mill Cr cutoff | S-30 | 5165.8 | 3677.2 | 4886505.1 | 3954237.6 | 4886501.8 | 3954240.2 | -3.3 | 2.6 | 4.2 |
| S-10 | G12 | C | CL RR xing, Bohne Av | S-30 | 6925.8 | 2915.5 | 4888957.1 | 3955258.5 | 4888958.6 | 3955262.2 | 1.5 | 3.7 | 4.0 |
| S-10 | G16 | C | CL farm lane / river rd | S-30 | 4690.1 | 6541.9 | 4885785.0 | 3950272.1 | 4885789.3 | 3950271.8 | 4.3 | -0.3 | 4.3 |
| S-10 | G17 | C | CL RR xing, Cane Run Rd | S-30 | 7382.7 | 6665.0 | 4889526.2 | 3950041.1 | 4889524.5 | 3950046.1 | -1.7 | 5.0 | 5.3 |
| S-10 | G18 | C | cor. stone wall, church lot | S-30 | 5903.7 | 1914.6 | 4887558.5 | 3956671.3 | 4887558.1 | 3956672.9 | -0.4 | 1.6 | 1.6 |
| S-10 | G22 | C | CL int. river rd / ferry lane | S-30 | 3354.9 | 2168.4 | 4884015.2 | 3956372.9 | 4884015.7 | 3956372.3 | 0.5 | -0.6 | 0.8 |

… (177 more rows in the original file)

## permit\_abstract\_4410\_Tarrant.xlsx

[Open the file](inputs/permit_abstract_4410_Tarrant.xlsx) · Excel workbook, 7 KB

**Sheet: 4410 Tarrant Ln**

| Building permits, 4410 Tarrant Lane, 1946 to 1974. Abstracted from county inspection ledgers by Janet Owens, Calloway Strand PLLC, 8/6/2026. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| The county did not require permits for earthwork before 1971. |   |   |   |   |   |   |
| Permit no. | Issued | Type | Owner on permit | Work | Final or closed | Status |
| 46-0418 | 1946-03-11 | New structure | Tarrant Cooperage Co. | Boiler house, brick, with 80-ft stack | 1946-09-20 | Final |
| 46-0951 | 1946-07-02 | Tank, aboveground | Tarrant Cooperage Co. | Tank no. 1, 20,000 gal, west row | 1946-10-08 | Final |
| 47-1330 | 1947-10-21 | Alteration | Tarrant Cooperage Co. | Cooper shop, convert N bay to drum wash | 1948-02-17 | Final |
| 48-0277 | 1948-02-26 | Tank, aboveground | Tarrant Cooperage Co. | Tank no. 2, 20,000 gal, west row | 1948-06-30 | Final |
| 49-1102 | 1949-08-15 | Electrical | Tarrant Cooperage Co. | Yard lighting, 6 poles | 1949-09-12 | Final |
| 50-0730 | 1950-05-24 | Plumbing | Tarrant Cooperage Co. | Wash house, 4 fixtures | 1950-07-06 | Final |
| 51-1488 | 1951-11-05 | Sign | Tarrant Cooperage Co. | Painted wall sign, 8 x 30 ft | 1951-11-19 | Final |
| 53-1276 | 1953-09-14 | Repair, fire | Tarrant Cooperage Co. | Warehouse B, roof and N wall after fire | 1954-03-02 | Final |
| 54-0388 | 1954-03-29 | Tank, aboveground | Tarrant Cooperage Co. | Tank no. 3, 20,000 gal, west row | 1954-08-11 | Final |
| 55-0619 | 1955-05-03 | New structure | Tarrant Cooperage Co. | Guard shed, 8 x 10 ft, frame | 1955-05-27 | Final |
| 56-1041 | 1956-07-18 | Electrical | Tarrant Cooperage Co. | Service upgrade, drum furnace | 1956-10-01 | Final |
| 57-0203 | 1957-02-08 | Fence | Tarrant Cooperage Co. | Chain link, 6 ft, south line, 410 ft | 1957-03-15 | Final |
| 58-0866 | 1958-06-10 | Tank, aboveground | Tarrant Cooperage Co. | Tank no. 4, 20,000 gal, west row |   | Expired 12/10/1958, no work |
| 59-0540 | 1959-04-22 | Repair | Tarrant Cooperage Co. | Boiler house stack, reline and band | 1959-06-19 | Final |
| 60-0127 | 1960-02-01 | Plumbing | Tarrant Cooperage Co. | Replace 3-in. wash water line | 1960-02-24 | Final |
| 60-1219 | 1960-09-08 | Alteration | Tarrant Cooperage Co. | Office, partitions | 1960-11-30 | Final |
| 61-0807 | 1961-07-19 | Sign | Ridgeway Container Corp. | Change of name, wall sign and gate | 1961-08-04 | Final |
| 61-1140 | 1961-10-03 | Electrical | Ridgeway Container Corp. | Warehouse A, rewire | 1962-01-15 | Final |
| 62-0419 | 1962-04-17 | Tank, aboveground | Ridgeway Container Corp. | Tank no. 4, 20,000 gal, west row, on new ring footing | 1962-11-09 | Final |
| 62-1003 | 1962-08-27 | Plumbing | Ridgeway Container Corp. | Drum wash, floor drains | 1962-10-12 | Final |
| 63-0688 | 1963-06-03 | Alteration | Ridgeway Container Corp. | Warehouse A, loading door, E wall | 1963-07-22 | Final |
| 63-1415 | 1963-11-18 | Mechanical | Ridgeway Container Corp. | Package gas boilers (2) in cooper shop, to replace boiler house | 1964-05-28 | Final |
| 64-0932 | 1964-08-03 | Demolition | Ridgeway Container Corp. | Boiler house and stack | 1964-08-20 | Closed, site cleared |
| 65-0355 | 1965-03-22 | Tank, aboveground | Ridgeway Container Corp. | Tank no. 5, 10,000 gal |   | Void at owner's request |
| 65-1190 | 1965-09-13 | Repair | Ridgeway Container Corp. | Warehouse B roof | 1965-10-29 | Final |
| 66-0741 | 1966-06-07 | Electrical | Ridgeway Container Corp. | Yard lighting, replace 4 poles | 1966-07-01 | Final |
| 67-0482 | 1967-04-18 | Fence | Ridgeway Container Corp. | Gate, S entrance | 1967-05-02 | Final |
| 68-0910 | 1968-07-30 | Sign | Falls Drum Service, Inc. | Change of name | 1968-08-16 | Final |
| 70-0233 | 1970-02-19 | Repair | Falls Drum Service, Inc. | Cooper shop, roof deck | 1970-04-10 | Final |
| 72-1077 | 1972-09-26 | Electrical | Falls Drum Service, Inc. | Disconnect service | 1972-10-03 | Final |
| 73-0654 | 1973-06-12 | Demolition | Falls Drum Service, Inc. | Tanks 1 to 4 | 1973-08-30 | Closed, site cleared |
| 74-0301 | 1974-03-18 | Grading | Falls Drum Service, Inc. | Regrade yard, approx. 5 acres | 1974-07-25 | Final |

## scope\_letter\_2026-07-22.pdf

[Open the file](inputs/scope_letter_2026-07-22.pdf) · PDF, 46 KB

```
--- page 1 of 2 ---
Calloway Strand PLLC
Attorneys   |   410 West Market Street, Suite 1900   |   Louisville, Kentucky 40202
Page 1
July 22, 2026
Stephen Simpson
Muldraugh Photo & Map Research, LLC
1118 East Washington Street
Louisville, Kentucky 40206
Re: Falls Drum Service Liquidating Trust v. Ridgeway Container Corp., U.S. District Court,
Western District of Kentucky. Scope of work, 4410 Tarrant Lane
Dear Stephen:
This confirms what we need from your firm. You are retained as a testifying expert. Expert
disclosures are due Friday, September 18, 2026. The trust has retained Thomas Arnold on the same
subject.
Background
The Tarrant family ran a cooperage at 4410 Tarrant Lane from 1919 and began reconditioning steel
drums there in 1946. Ridgeway Container Corp. took title and possession on June 14, 1961 and sold
to Falls Drum Service, Inc. on March 30, 1968. The yard closed in 1972 and was regraded in 1974.
The trust wants Ridgeway to pay for all of the cleanup. How much Ridgeway owes will turn largely
on which basins were dug before it arrived, which were dug while it was there, and how much went
into them. Lagoon C carries most of the solvent.
What the maps have to do
Job 1. Presence. Say whether each feature in the table was on the ground or not on the date of a
given source, and place that date before or after June 14, 1961 and March 30, 1968.
Job 2. Size. Give the surface area of each basin and pit at each date, within 10 percent of the true
area at 95 percent confidence.
Job 3. Location. Put the edges of each feature in present-day coordinates, within 15 feet
horizontally at 95 percent confidence. Coordinates are to be NAD 83, Kentucky single zone, to
match the 2025 survey. The east edge of Lagoon C is close to the parcel line, about 22 feet off it.
Job 4. Elevation. Give elevations of berm crests and exposed basin floors, NAVD 88, within 3
feet at 95 percent confidence, so our engineers can work out fill thickness against the 2019 lidar.
The jobs are separate. We would rather have a source for one of them than lose it for all four. Where
you cannot reach a tolerance, tell us what you can reach.

--- page 2 of 2 ---
Stephen Simpson
July 22, 2026
Page 2
Features
Feature
Approximate size
Where
Lagoon A
150 x 240 ft
North end of yard, open ground
Lagoon B
90 x 140 ft
Center of yard, open ground
Lagoon C
70 x 110 ft
East side of yard, open ground
Pit 3 (the south pit)
35 x 50 ft
Along the south fence, under the tree line
Drum storage area
200 x 300 ft
West of Lagoon B
Outfall ditch
About 6 ft wide, 400 ft long
North fence to the levee
Sizes are rough, for planning only. A sketch of the yard is enclosed.
Certified copies
Any photograph or public map your opinions rest on must be backed by a certified copy from the
office that holds the original. The certified copy has to be in our hands on the day of disclosure.
Source rules
Before you measure anything, please put in writing which source material you will accept and for
what. I expect to attach it to your report. Our documents, including plant drawings and the 2009
consultant set, are in the folder Janet Owens sent you.
Sincerely,
Leilani Harvey
Partner
Enclosure: yard sketch
```

## source\_cards\_2026-08-07.pdf

[Open the file](inputs/source_cards_2026-08-07.pdf) · PDF, 63 KB

```
--- page 1 of 13 ---
Muldraugh Photo & Map Research, LLC    26-041 source cards
1
Source cards, Tarrant yard
Job 26-041. Delia Franklin, August 7, 2026. One card per item, S-01 to S-33, same numbers as the inventory.
Scans. Ours are 16-bit grayscale TIFF off the flatbed with the fiducials in, unless the card says somebody else scanned
it. The dpi is what the bed was set to, against the sheet size on the card.
On the item. Copied as printed or written. I have not corrected anything.
Dating marks. What I could see in the yard that might help fix a date. "West row" is the line of storage tanks along the
west fence.
Smallest thing seen. On screen, full zoom, my eyes. All the air photos were looked at the same afternoon.
Certified copies. The National Archives quoted 25 business days from the day they take the order (their email of
August 4). State and Metro offices are quicker, two weeks or less. Only S-08 is here so far. Stephen has to sign the
orders.
S-01
Fire insurance map, Louisville vol. 9, sheet 914
Type
Map.
Listed date
1928. Printed on title page.
Obtained from
Library of Congress, online scan.
Scale
1" = 100'.
What we have
Color scan of bound sheet. 1 sheet. Scanned at 300 dpi.
On the item
"Copyright 1928". Key: yellow = frame, pink = brick, blue = stone.
Dating marks
Cooper shop, stave sheds, office, warehouses A and B. No tanks.
Smallest thing seen
n/a
Rights
Public domain (published 1928).
Certified copy
Available, not ordered.
Remarks
Insured buildings only. Ground behind warehouse B left blank.
S-02
Fire insurance map, same sheet, corrected volume
Type
Map.
Listed date
Mar. 1963. Last line of correction record inside cover.
Obtained from
University library, special collections.
Scale
1" = 100'.
What we have
Color scan of bound sheet. 1 sheet. Scanned at 400 dpi.
On the item
Base "1928". Correction record: Nov. 1931, Aug. 1938, May 1947, Oct. 1951, Jan. 1955, June 1959, Mar.
1963.
Dating marks
Pasted slips over the cooper shop, warehouse A and the tank row. Four tanks on the top slip. Slips carry
no dates of their own.
Smallest thing seen
n/a
Rights
Copyright status not checked by library. Reading-room copy, ask before publishing.
Certified copy
Library will not certify.
Remarks
At least three layers of paste-overs at the tank row. Yard behind warehouse B has a slip lettered "DRUMS"
and "SETTLING BASINS", three outlines, no dimensions.

--- page 2 of 13 ---
Muldraugh Photo & Map Research, LLC    26-041 source cards
2
S-03
USDA aerial photograph KJ-14-77
Type
Aerial photo.
Listed date
Oct. 14, 1937. Printed in frame margin.
Obtained from
National Archives, cartographic branch.
Scale
1:20,000.
What we have
Scan of 9 x 9 in. contact print. 1 frame. Scanned at 1200 dpi.
Camera
f = 8.25 in.
On the item
"KJ 14 77 10-14-37"
Dating marks
Cooperage buildings. No tanks, no basins.
Smallest thing seen
Wagon tracks, single trees.
Rights
Public domain.
Certified copy
Available, not ordered.
Remarks
Emulsion scratch across the NE corner, clear of the yard.
S-04
USDA photo index sheet 3 of 5, Jefferson County
Type
Index mosaic.
Listed date
1937. Title block.
Obtained from
National Archives, cartographic branch.
Scale
1:63,360.
What we have
Scan of 20 x 24 in. print. 1 sheet. Scanned at 600 dpi.
On the item
"Photo index. Aerial photographs taken Oct. 1937. Assembled for index purposes only."
Dating marks
Yard falls across the join of two prints.
Smallest thing seen
Roads, field edges.
Rights
Public domain.
Certified copy
Available, not ordered.
Remarks
Prints were laid by eye. Road steps about a sixteenth of an inch at the join.
S-05
Army Map Service sheet, 1:25,000
Type
Map.
Listed date
1947. Printed edition date.
Obtained from
University library, map room.
Scale
1:25,000.
What we have
Color scan of printed sheet. 1 sheet. Scanned at 400 dpi.
On the item
"Compiled 1946 by photogrammetric methods from aerial photographs dated 1944. Not field checked.
Reliability: fair." Contour interval 20 ft. 1927 North American Datum.
Dating marks
One building block at the yard.
Smallest thing seen
n/a
Rights
Public domain.
Certified copy
Library will not certify.
Remarks
Fold wear through the sheet center.

--- page 3 of 13 ---
Muldraugh Photo & Map Research, LLC    26-041 source cards
3
S-06
USDA aerial photograph KJ-1E-31
Type
Aerial photo.
Listed date
May 9, 1949. Printed in frame margin.
Obtained from
National Archives, cartographic branch.
Scale
1:20,000.
What we have
Scan of 9 x 9 in. contact print. 1 frame. Scanned at 800 dpi.
Camera
f = 8.25 in.
On the item
"KJ 1E 31 5-9-49"
Dating marks
Two tanks in the west row. One basin (A). Boiler house and stack standing.
Smallest thing seen
Delivery trucks.
Rights
Public domain.
Certified copy
Available, not ordered.
Remarks
Scanned at the Archives for us at 800, not on our bed. Print curled when scanned.
S-07
Press photograph, cooperage fire
Type
Oblique photo.
Listed date
Sept. 6, 1953. Publication date on back.
Obtained from
Newspaper photo morgue, through the university archive.
Scale
No scale (oblique).
What we have
8 x 10 in. glossy, scanned. 1 print. Scanned at 600 dpi.
Camera
Hand-held, unknown lens.
On the item
Crop marks in grease pencil. Back: "Run Sun 9/6/53 p. 1 metro".
Dating marks
Two tanks, boiler house with stack. Looking NW over warehouse B. Smoke covers the east side.
Smallest thing seen
People.
Rights
Copyright held by the newspaper. Written permission and fee for each use.
Certified copy
Custodian letter possible.
Remarks
Taken from a light plane or the levee, cannot tell which.

--- page 4 of 13 ---
Muldraugh Photo & Map Research, LLC    26-041 source cards
4
S-08
USDA aerial photographs KJ-3R-88, 89
Type
Aerial photo.
Listed date
Nov. 3, 1956. Printed in frame margin.
Obtained from
National Archives, cartographic branch.
Scale
1:20,000.
What we have
Scan of 9 x 9 in. contact prints. 2 frames, consecutive. Scanned at 2400 dpi.
Camera
f = 8.25 in.
On the item
"KJ 3R 88 11-3-56"
Dating marks
Three tanks. Two basins (A and B). Boiler house standing. Trees mostly bare.
Smallest thing seen
Parked cars, separate.
Rights
Public domain.
Certified copy
In hand, July 14, 2026.
Remarks
Scanned at 2400 because counsel asked for the highest setting. Cannot see anything at 2400 that is not
there at 1200.
S-09
Tarrant Cooperage plant layout, drawing T-58-2
Type
Company drawing.
Listed date
Feb. 1958. Title block.
Obtained from
Ridgeway document production, RCC 004417.
Scale
1" = 40' (noted).
What we have
Scan of diazo print. 1 sheet. Scanned at 300 dpi.
On the item
Title block "General arrangement, proposed improvements". Rev. B, Feb. 1958. No north arrow. Sheet
stretched, 10-in. scale bar measures 10 3/16 in. long way and 10 1/16 in. across.
Dating marks
Tanks 1 to 3 solid, tank 4 dashed. Basins A and B solid. Third basin dashed, lettered "FUT. BASIN".
Smallest thing seen
n/a
Rights
Produced in the case, marked Confidential.
Certified copy
Custodian declaration would be needed.
Remarks
Penciled quantities in the margin.

--- page 5 of 13 ---
Muldraugh Photo & Map Research, LLC    26-041 source cards
5
S-10
USDA aerial photograph KJ-5AA-118
Type
Aerial photo.
Listed date
Oct. 22, 1960. Printed in frame margin.
Obtained from
National Archives, cartographic branch.
Scale
1:20,000.
What we have
Scan of 9 x 9 in. contact print. 1 frame. 117 and 119 not held. Scanned at 1200 dpi.
Camera
f = 8.25 in. Altimeter on data strip 14,200 ft. Field elevation about 450 ft.
On the item
"KJ 5AA 118 10-22-60"
Dating marks
Three tanks. Two basins (A and B). Boiler house standing. Leaves still on. South fence line is under solid
canopy for about 60 ft in from the fence. Rest of the yard open ground.
Smallest thing seen
Parked cars, separate. The 8-ft gap between tanks 2 and 3.
Rights
Public domain.
Certified copy
Available, not ordered.
Remarks
Low contrast, a bit soft at the corners. Yard is near the frame center.
S-11
Highway photographs, untitled
Type
Aerial photo.
Listed date
Spring 1961. Pencil on back of first print.
Obtained from
Found in a plan drawer, state archives, highway district records.
Scale
1:9,600 (from fit, not marked).
What we have
Scan of 9 x 9 in. contact prints. 2 prints, consecutive. Scanned at 1200 dpi.
Camera
f = 6 in. (marked on data strip).
On the item
Back of first print, pencil: "Spring 1961". No stamp. Front edge trimmed through the number:
"...-HD-7-52" and "...-HD-7-53", first characters cut off.
Dating marks
Four tanks in the west row. Boiler house and stack standing. Three basins and the south pit open. Trees
bare, long shadows.
Smallest thing seen
Individual drums at the edge of the stacks.
Rights
Public record.
Certified copy
Archives will certify the print as held. Film not located.
Remarks
Sharpest prints in the set. Fiducials all visible.

--- page 6 of 13 ---
Muldraugh Photo & Map Research, LLC    26-041 source cards
6
S-12
USGS 7.5-minute quadrangle
Type
Map.
Listed date
1961. Printed edition date.
Obtained from
USGS, online scan.
Scale
1:24,000.
What we have
Georeferenced scan. 1 sheet. Scanned at 508 dpi.
On the item
"Topography by photogrammetric methods from aerial photographs taken 1959. Field checked 1961."
Contour interval 10 ft, datum is mean sea level. 1927 North American Datum. "This map complies with
National Map Accuracy Standards."
Dating marks
Tank symbols (3). Two small ponds at the yard.
Smallest thing seen
n/a
Rights
Public domain.
Certified copy
Available, not ordered.
S-13
TerraRecord historical aerial package, page 4
Type
Vendor print.
Listed date
1961. Vendor caption.
Obtained from
Bought by Ridgeway in 2017 for a property sale.
Scale
1" = 500' (caption).
What we have
PDF page. 1 page. Scanned at 150 dpi.
On the item
Caption: "1961 Source: USDA 1 in. = 500 ft". Lower left corner of the crop shows part of a frame margin,
"KJ 5AA 118".
Dating marks
Three tanks. Boiler house standing.
Smallest thing seen
Buildings. Cars run together.
Rights
Licensed to the purchaser for its own due diligence. No reproduction in other reports.
Certified copy
Vendor will not certify.
Remarks
JPEG blocks at full zoom.
S-14
City directory, street listing
Type
Text record.
Listed date
1962. Title page.
Obtained from
Public library.
Scale
n/a
What we have
Photocopy. 2 pages. Scanned at 300 dpi.
On the item
"Canvass completed November 1961."
Dating marks
4410 Tarrant Ln: Ridgeway Container Corp., barrels and drums.
Smallest thing seen
n/a
Rights
Fair use copy.
Certified copy
Library will certify.
Remarks
No graphics.

--- page 7 of 13 ---
Muldraugh Photo & Map Research, LLC    26-041 source cards
7
S-15
Planning Commission topographic map, sheet 47
Type
Map.
Listed date
1964. Title block.
Obtained from
Metro archives.
Scale
1" = 200'.
What we have
Scan of mylar sepia. 1 sheet. Scanned at 400 dpi.
On the item
"Compiled by photogrammetric methods from aerial photographs dated March 12, 1963, Kentucky
Department of Highways roll 63-HD-7, exposures 44 to 58, scale 1:9,600." Contour interval 5 ft. Horizontal
datum NAD 1927, Kentucky coordinate system, North Zone. Vertical datum sea level 1929. "This map
complies with National Map Accuracy Standards."
Dating marks
Four tanks. Boiler house. Three basins drawn with spot elevations on the berms and water surface
elevations inside.
Smallest thing seen
n/a
Rights
Public record.
Certified copy
Available, two weeks.
Remarks
Contours dashed along the south trees.
S-16
USDA aerial photographs KJ-2HH-41, 42
Type
Aerial photo.
Listed date
Apr. 8, 1966. Printed in frame margin.
Obtained from
National Archives, cartographic branch.
Scale
1:20,000.
What we have
Scan of 9 x 9 in. contact prints. 2 frames, consecutive. Scanned at 1200 dpi.
Camera
f = 8.25 in.
On the item
"KJ 2HH 41 4-8-66"
Dating marks
Four tanks. Boiler house gone. Three basins, south pit. Trees in bud, ground visible through them.
Smallest thing seen
Parked cars, separate in most rows.
Rights
Public domain.
Certified copy
Available, not ordered.
Remarks
Slight haze.

--- page 8 of 13 ---
Muldraugh Photo & Map Research, LLC    26-041 source cards
8
S-17
Soil Survey of Jefferson County, map sheet 38
Type
Map on photo base.
Listed date
June 1966. Title page.
Obtained from
University library, map room.
Scale
1:15,840.
What we have
Scan of printed sheet. 1 sheet. Scanned at 600 dpi.
On the item
"Photobase from 1956 aerial photographs." Soil lines and symbols overprinted.
Dating marks
Three tanks.
Smallest thing seen
Buildings. Printed with a 133-line screen, dots plain at low zoom.
Rights
Public domain.
Certified copy
Library will not certify.
Remarks
Soil symbol printed across basin B.
S-18
Declassified reconnaissance frame, KH-4A forward camera
Type
Satellite photo.
Listed date
June 20, 1967. USGS catalog record.
Obtained from
USGS, online scan.
Scale
About 1:300,000.
What we have
Scan of film. 1 strip. Scanned at 3600 dpi.
Camera
Panoramic, f = 24 in.
On the item
Catalog: "Best ground resolution about 9 ft".
Dating marks
Yard is about 100 pixels across. Bright ground with a dark patch at the north end.
Smallest thing seen
Large buildings.
Rights
Public domain.
Certified copy
Available, not ordered.
Remarks
Scanned by USGS at 7 microns.
S-19
Sewer extension plan and profile, sheet 6 of 11
Type
Engineering drawing.
Listed date
Aug. 1968. Title block.
Obtained from
Sewer district plan room.
Scale
1" = 50'.
What we have
Scan of linen. 1 sheet. Scanned at 300 dpi.
On the item
Stamp "FOR BIDS". Elevations on city base. "Existing features from company drawings."
Dating marks
"Exist. basins (approx.)" lettered at the yard, three outlines.
Smallest thing seen
n/a
Rights
Public record.
Certified copy
Available, one week.
Remarks
No as-built stamp on this sheet. Plan room has no as-built set.

--- page 9 of 13 ---
Muldraugh Photo & Map Research, LLC    26-041 source cards
9
S-20
Highway photographs 70-HD-3-112, 113
Type
Aerial photo.
Listed date
Nov. 18, 1970. Printed in frame margin.
Obtained from
State archives, highway film.
Scale
1:12,000.
What we have
Scan of 9 x 9 in. contact prints. 2 frames, consecutive. Scanned at 1200 dpi.
Camera
f = 6 in.
On the item
"70-HD-3-112 11-18-70 1:12000"
Dating marks
Four tanks. Basins A and C hold water, B filled. South pit covered.
Smallest thing seen
Drum rows.
Rights
Public record.
Certified copy
Available, not ordered.
S-21
USGS 7.5-minute quadrangle, photorevised
Type
Map.
Listed date
1971. Printed edition date.
Obtained from
USGS, online scan.
Scale
1:24,000.
What we have
Georeferenced scan. 1 sheet. Scanned at 508 dpi.
On the item
"Photorevised 1971. Revisions shown in purple compiled from aerial photographs taken 1970. This
information not field checked." Base note as on the 1961 edition. 1927 North American Datum.
Dating marks
Ponds still drawn in blue, same shape as the 1961 edition. Purple pond added east of them.
Smallest thing seen
n/a
Rights
Public domain.
Certified copy
Available, not ordered.
S-22
Planning Commission photographs 4-17, 4-18
Type
Aerial photo.
Listed date
Mar. 27, 1974. Printed in frame margin.
Obtained from
Metro archives.
Scale
1:6,000.
What we have
Scan of 9 x 9 in. contact prints. 2 frames, consecutive. Scanned at 1200 dpi.
Camera
f = 6 in.
On the item
"LJCPC 4-17 3-27-74 1"=500'"
Dating marks
Yard closed. A and C drained, floors visible. Graders on site.
Smallest thing seen
Fence posts.
Rights
Public record.
Certified copy
Available, two weeks.

--- page 10 of 13 ---
Muldraugh Photo & Map Research, LLC    26-041 source cards
10
S-23
EPA aerial photographic analysis, Tarrant Lane site
Type
Report.
Listed date
Mar. 1983. Cover.
Obtained from
EPA regional records center.
Scale
Plates about 1:9,600.
What we have
PDF scan of report. 34 pages, 4 plates. Scanned at 300 dpi.
On the item
Plate list: Fig. 3, Nov. 1956, KJ-3R-88. Fig. 5, April 1966, KJ-2HH-41. Fig. 6, 1970, highway film. Fig. 7, Sept.
1979, agency contract film. Line overlays drawn on film positives by the analyst.
Dating marks
Basins numbered 1, 2, 3.
Smallest thing seen
n/a
Rights
Public record.
Certified copy
Agency will certify.
Remarks
Report says "boundaries approximate". We do not hold the 1979 film and have not found it.
S-24
National High Altitude Photography, frame 142-61, 62
Type
Aerial photo.
Listed date
Apr. 2, 1983. USGS catalog record.
Obtained from
USGS.
Scale
1:58,000.
What we have
Scan of color infrared film. 2 frames, consecutive. Scanned at 1800 dpi.
Camera
f = 8.25 in.
On the item
"NHAP 83 142-61"
Dating marks
Yard graded and grassed. No basins.
Smallest thing seen
Buildings, single large trees.
Rights
Public domain.
Certified copy
Available, not ordered.
S-25
Digital orthophoto quarter quad
Type
Orthophoto.
Listed date
Mar. 1997. Metadata file.
Obtained from
USGS.
Scale
1:12,000, 1 m pixel.
What we have
GeoTIFF. 1 tile.
On the item
Metadata: "Meets National Map Accuracy Standards at 1:12,000." NAD 83.
Dating marks
Vacant ground.
Smallest thing seen
Cars as blobs.
Rights
Public domain.
Certified copy
Available, not ordered.

--- page 11 of 13 ---
Muldraugh Photo & Map Research, LLC    26-041 source cards
11
S-26
NAIP orthophoto
Type
Orthophoto.
Listed date
Aug. 2004. Metadata file.
Obtained from
USDA.
Scale
1 m pixel.
What we have
GeoTIFF. 1 tile.
On the item
Metadata: "Within 5 m of the reference orthophoto quarter quad." NAD 83.
Dating marks
Full leaf.
Smallest thing seen
Cars as blobs.
Rights
Public domain.
Certified copy
Available, not ordered.
S-27
Globe viewer screen capture
Type
Screen capture.
Listed date
Mar. 2003. Date on screen.
Obtained from
Captured by Ridgeway, 2017.
Scale
None.
What we have
PNG. 1 image. Scanned at 96 dpi.
On the item
Status bar: "Imagery date 3/2003". Scale bar cropped.
Dating marks
Vacant ground.
Smallest thing seen
Cars as blobs.
Rights
Provider terms. Attribution line cropped off.
Certified copy
None.
Remarks
Tilt is on. Eye altitude reads 2,914 ft.
S-28
Site investigation drawing C-3, historical features
Type
CAD drawing.
Listed date
Oct. 2009. Title block.
Obtained from
Ridgeway document production, RCC 011902.
Scale
1" = 60'.
What we have
DWG and PDF. 1 sheet.
On the item
Note 4: "Historical basin limits digitized from Fig. 5, U.S. EPA, March 1983." Note 6: "Local site grid, tied to
NAD 27."
Dating marks
Basins 1, 2, 3 in plan with areas labeled.
Smallest thing seen
n/a
Rights
Produced in the case.
Certified copy
Custodian declaration would be needed.
Remarks
Areas on the sheet are given to the square foot.

--- page 12 of 13 ---
Muldraugh Photo & Map Research, LLC    26-041 source cards
12
S-29
Statewide lidar, bare-earth DEM and point cloud
Type
Lidar.
Listed date
Feb. 2019. Metadata file.
Obtained from
State GIS office.
Scale
2.5 ft cells.
What we have
LAZ and GeoTIFF. 2 tiles.
On the item
Vertical accuracy tested, RMSEz 0.28 ft, open ground. NAVD 88. NAD 83.
Dating marks
Graded cap over the yard.
Smallest thing seen
n/a
Rights
Public, no restriction.
Certified copy
Agency letter.
S-30
County orthophoto
Type
Orthophoto.
Listed date
Mar. 2022. Metadata file.
Obtained from
County GIS consortium.
Scale
3-in. pixel.
What we have
GeoTIFF. 6 tiles.
On the item
Horizontal accuracy tested, RMSEr 0.55 ft, 62 check points. NAD 83, Kentucky single zone, US survey feet.
Dating marks
n/a
Smallest thing seen
n/a
Rights
Licensed to us for this project, credit line required.
Certified copy
Agency letter.
Remarks
This is what the fits are run to.
S-31
ALTA/NSPS land title survey, 4410 Tarrant Lane
Type
Survey.
Listed date
Feb. 11, 2025. Surveyor's certificate.
Obtained from
Lawrence Gonzalez, PLS.
Scale
1" = 60'.
What we have
PDF and DWG, signed and sealed. 2 sheets.
On the item
"Field work completed January 30, 2025." NAD 83 (2011), Kentucky single zone. NAVD 88.
Dating marks
Parcel lines, monuments, present-day surface features.
Smallest thing seen
n/a
Rights
Use with surveyor's consent, given by letter.
Certified copy
Sealed original in hand.
Remarks
No historical features shown.

--- page 13 of 13 ---
Muldraugh Photo & Map Research, LLC    26-041 source cards
13
S-32
Sketch map by Opal Powell
Type

… (the rest is in the original file)
```

## source\_inventory\_2026-08-07.xlsx

[Open the file](inputs/source_inventory_2026-08-07.xlsx) · Excel workbook, 10 KB

**Sheet: Inventory**

| Tarrant yard, job 26-041. Source inventory. D. Franklin, 8/7/2026. Details of each item are on its card. |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ID | Title | Type | Listed date | Where the date comes from | Held by / obtained from | Scale as listed | What we have | Scan dpi | Frames or sheets | Fit | Fit RMSE, ft | Rights | Certified copy |
| S-01 | Fire insurance map, Louisville vol. 9, sheet 914 | Map | 1928 | Printed on title page | Library of Congress, online scan | 1" = 100' | Color scan of bound sheet | 300 | 1 sheet | Not fitted |   | Public domain (published 1928) | Available, not ordered |
| S-02 | Fire insurance map, same sheet, corrected volume | Map | Mar. 1963 | Last line of correction record inside cover | University library, special collections | 1" = 100' | Color scan of bound sheet | 400 | 1 sheet | Affine | 1.62 | Copyright status not checked by library. Reading-room copy, ask before publishing | Library will not certify |
| S-03 | USDA aerial photograph KJ-14-77 | Aerial photo | Oct. 14, 1937 | Printed in frame margin | National Archives, cartographic branch | 1:20,000 | Scan of 9 x 9 in. contact print | 1200 | 1 frame | Affine | 4.04 | Public domain | Available, not ordered |
| S-04 | USDA photo index sheet 3 of 5, Jefferson County | Index mosaic | 1937 | Title block | National Archives, cartographic branch | 1:63,360 | Scan of 20 x 24 in. print | 600 | 1 sheet | Not fitted |   | Public domain | Available, not ordered |
| S-05 | Army Map Service sheet, 1:25,000 | Map | 1947 | Printed edition date | University library, map room | 1:25,000 | Color scan of printed sheet | 400 | 1 sheet | Not fitted |   | Public domain | Library will not certify |
| S-06 | USDA aerial photograph KJ-1E-31 | Aerial photo | May 9, 1949 | Printed in frame margin | National Archives, cartographic branch | 1:20,000 | Scan of 9 x 9 in. contact print | 800 | 1 frame | 2nd-order polynomial | 0 | Public domain | Available, not ordered |
| S-07 | Press photograph, cooperage fire | Oblique photo | Sept. 6, 1953 | Publication date on back | Newspaper photo morgue, through the university archive | No scale (oblique) | 8 x 10 in. glossy, scanned | 600 | 1 print | Not fitted |   | Copyright held by the newspaper. Written permission and fee for each use | Custodian letter possible |
| S-08 | USDA aerial photographs KJ-3R-88, 89 | Aerial photo | Nov. 3, 1956 | Printed in frame margin | National Archives, cartographic branch | 1:20,000 | Scan of 9 x 9 in. contact prints | 2400 | 2 frames, consecutive | Affine | 3.92 | Public domain | In hand, July 14, 2026 |
| S-09 | Tarrant Cooperage plant layout, drawing T-58-2 | Company drawing | Feb. 1958 | Title block | Ridgeway document production, RCC 004417 | 1" = 40' (noted) | Scan of diazo print | 300 | 1 sheet | Not fitted |   | Produced in the case, marked Confidential | Custodian declaration would be needed |
| S-10 | USDA aerial photograph KJ-5AA-118 | Aerial photo | Oct. 22, 1960 | Printed in frame margin | National Archives, cartographic branch | 1:20,000 | Scan of 9 x 9 in. contact print | 1200 | 1 frame. 117 and 119 not held | Affine | 4.82 | Public domain | Available, not ordered |
| S-11 | Highway photographs, untitled | Aerial photo | Spring 1961 | Pencil on back of first print | Found in a plan drawer, state archives, highway district records | 1:9,600 (from fit, not marked) | Scan of 9 x 9 in. contact prints | 1200 | 2 prints, consecutive | Spline | 0 | Public record | Archives will certify the print as held. Film not located |
| S-12 | USGS 7.5-minute quadrangle | Map | 1961 | Printed edition date | USGS, online scan | 1:24,000 | Georeferenced scan | 508 | 1 sheet | Affine | 2.71 | Public domain | Available, not ordered |
| S-13 | TerraRecord historical aerial package, page 4 | Vendor print | 1961 | Vendor caption | Bought by Ridgeway in 2017 for a property sale | 1" = 500' (caption) | PDF page | 150 | 1 page | Not fitted |   | Licensed to the purchaser for its own due diligence. No reproduction in other reports | Vendor will not certify |
| S-14 | City directory, street listing | Text record | 1962 | Title page | Public library | n/a | Photocopy | 300 | 2 pages | Not fitted |   | Fair use copy | Library will certify |
| S-15 | Planning Commission topographic map, sheet 47 | Map | 1964 | Title block | Metro archives | 1" = 200' | Scan of mylar sepia | 400 | 1 sheet | Affine | 0.69 | Public record | Available, two weeks |
| S-16 | USDA aerial photographs KJ-2HH-41, 42 | Aerial photo | Apr. 8, 1966 | Printed in frame margin | National Archives, cartographic branch | 1:20,000 | Scan of 9 x 9 in. contact prints | 1200 | 2 frames, consecutive | Affine | 5.19 | Public domain | Available, not ordered |
| S-17 | Soil Survey of Jefferson County, map sheet 38 | Map on photo base | June 1966 | Title page | University library, map room | 1:15,840 | Scan of printed sheet | 600 | 1 sheet | Not fitted |   | Public domain | Library will not certify |
| S-18 | Declassified reconnaissance frame, KH-4A forward camera | Satellite photo | June 20, 1967 | USGS catalog record | USGS, online scan | About 1:300,000 | Scan of film | 3600 | 1 strip | 2nd-order polynomial | 11.84 | Public domain | Available, not ordered |
| S-19 | Sewer extension plan and profile, sheet 6 of 11 | Engineering drawing | Aug. 1968 | Title block | Sewer district plan room | 1" = 50' | Scan of linen | 300 | 1 sheet | Not fitted |   | Public record | Available, one week |
| S-20 | Highway photographs 70-HD-3-112, 113 | Aerial photo | Nov. 18, 1970 | Printed in frame margin | State archives, highway film | 1:12,000 | Scan of 9 x 9 in. contact prints | 1200 | 2 frames, consecutive | Affine | 2.71 | Public record | Available, not ordered |
| S-21 | USGS 7.5-minute quadrangle, photorevised | Map | 1971 | Printed edition date | USGS, online scan | 1:24,000 | Georeferenced scan | 508 | 1 sheet | Affine | 2.07 | Public domain | Available, not ordered |
| S-22 | Planning Commission photographs 4-17, 4-18 | Aerial photo | Mar. 27, 1974 | Printed in frame margin | Metro archives | 1:6,000 | Scan of 9 x 9 in. contact prints | 1200 | 2 frames, consecutive | Affine | 1.29 | Public record | Available, two weeks |
| S-23 | EPA aerial photographic analysis, Tarrant Lane site | Report | Mar. 1983 | Cover | EPA regional records center | Plates about 1:9,600 | PDF scan of report | 300 | 34 pages, 4 plates | Not fitted |   | Public record | Agency will certify |
| S-24 | National High Altitude Photography, frame 142-61, 62 | Aerial photo | Apr. 2, 1983 | USGS catalog record | USGS | 1:58,000 | Scan of color infrared film | 1800 | 2 frames, consecutive | Affine | 5.26 | Public domain | Available, not ordered |
| S-25 | Digital orthophoto quarter quad | Orthophoto | Mar. 1997 | Metadata file | USGS | 1:12,000, 1 m pixel | GeoTIFF | n/a | 1 tile | Not fitted |   | Public domain | Available, not ordered |
| S-26 | NAIP orthophoto | Orthophoto | Aug. 2004 | Metadata file | USDA | 1 m pixel | GeoTIFF | n/a | 1 tile | Not fitted |   | Public domain | Available, not ordered |
| S-27 | Globe viewer screen capture | Screen capture | Mar. 2003 | Date on screen | Captured by Ridgeway, 2017 | None | PNG | 96 | 1 image | Not fitted |   | Provider terms. Attribution line cropped off | None |
| S-28 | Site investigation drawing C-3, historical features | CAD drawing | Oct. 2009 | Title block | Ridgeway document production, RCC 011902 | 1" = 60' | DWG and PDF | n/a | 1 sheet | Not fitted |   | Produced in the case | Custodian declaration would be needed |
| S-29 | Statewide lidar, bare-earth DEM and point cloud | Lidar | Feb. 2019 | Metadata file | State GIS office | 2.5 ft cells | LAZ and GeoTIFF | n/a | 2 tiles | Not fitted |   | Public, no restriction | Agency letter |
| S-30 | County orthophoto | Orthophoto | Mar. 2022 | Metadata file | County GIS consortium | 3-in. pixel | GeoTIFF | n/a | 6 tiles | Not fitted |   | Licensed to us for this project, credit line required | Agency letter |
| S-31 | ALTA/NSPS land title survey, 4410 Tarrant Lane | Survey | Feb. 11, 2025 | Surveyor's certificate | Lawrence Gonzalez, PLS | 1" = 60' | PDF and DWG, signed and sealed | n/a | 2 sheets | Not fitted |   | Use with surveyor's consent, given by letter | Sealed original in hand |
| S-32 | Sketch map by Opal Powell | Hand sketch | Nov. 19, 2025 | Dated by her | Calloway Strand, interview file | None | Ballpoint on letter paper, scanned | 300 | 1 sheet | Not fitted |   | Counsel's file | n/a, she would testify |
| S-33 | 1956 photograph, enhanced | Processed image | Nov. 3, 1956 | Carried over from S-08 | Calloway Strand, graphics contractor | 1:20,000 | PNG, color | n/a | 1 image | Not fitted |   | Contractor's work for counsel | None |

## yard\_sketch.png

[Open the file](inputs/yard_sketch.png) · picture, 103 KB

Picture, 989 x 1121 pixels (103 KB).
