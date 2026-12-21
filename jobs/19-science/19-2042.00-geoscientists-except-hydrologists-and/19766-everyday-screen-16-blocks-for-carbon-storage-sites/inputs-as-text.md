# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SS-04\_Site\_Screening\_Standard\_Rev3.docx

[Open the file](inputs/SS-04_Site_Screening_Standard_Rev3.docx) · Word document, 40 KB

#### SS-04 Saline Storage Site Screening

| **Rev** | **Date**    | **By**                | **Change**                                                        |
|---------|-------------|-----------------------|-------------------------------------------------------------------|
| 1       | 14 Mar 2023 | D. Haddad             | First issue                                                       |
| 2       | 2 May 2024  | D. Haddad             | Added Class I setback and equal-weight check                      |
| 3       | 1 Oct 2025  | D. Haddad / T. Palmer | Land score changed from acres per owner to tracts per 1,000 acres |

##### 1 What this covers

Desk screening of candidate blocks for CO2 storage in the Mt. Simon Sandstone, with the Eau Claire Formation as the confining zone, in southwest Ohio and east-central Indiana. It picks where to spend money on leases, seismic and a test well. It does not replace site characterization or any part of a Class VI application.

Screening runs in two stages. Stage 1 drops blocks that cannot work. Stage 2 scores and ranks whatever is left. All distances are straight line from the proposed well point.

##### 2 Stage 1 cut-offs

A block that misses any one of these is out. Record every cut-off it misses, not just the first.

| **No.** | **Item**       | **Block stays in if**                                                                                               |
|---------|----------------|---------------------------------------------------------------------------------------------------------------------|
| 1       | Depth          | Top of Mt. Simon is at least 2,600 ft below ground at the well point                                                |
| 2       | Salinity       | Mt. Simon TDS is above 10,000 mg/L in the nearest control well                                                      |
| 3       | Confining zone | Eau Claire net shale is at least 100 ft                                                                             |
| 4       | Capacity       | P50 capacity is at least 1.5 times the total project mass                                                           |
| 5       | Faults         | No mapped basement fault within 2.0 miles                                                                           |
| 6       | Old wells      | No well within 3.0 miles reaches the Eau Claire or deeper and is either unplugged or has no plugging record on file |
| 7       | Class I wells  | No active Mt. Simon disposal well within 8.0 miles                                                                  |
| 8       | Pipeline       | Distance from the source is within the client's limit                                                               |

Wells that stop above the Eau Claire do not count under cut-off 6, whatever their plugging status. Where the formation at TD is missing, compare TD with the Eau Claire top.

##### 3 Capacity

Use the DOE-NETL volumetric method for saline formations, over the whole block:

**M = A × h × φ × ρ × E**

| **Term** | **Meaning**                         | **Use**                        |
|----------|-------------------------------------|--------------------------------|
| A        | Block area                          | GIS acres from the block table |
| h        | Gross Mt. Simon thickness           | Top minus base                 |
| φ        | Average total porosity              | Block table                    |
| ρ        | CO2 density at reservoir conditions | 750 kg/m³ (see below)          |
| E        | Storage efficiency, clastics        | P10 0.51%, P50 2.0%, P90 5.4%  |

The E values already allow for net-to-gross and effective porosity, so do not cut h or φ again. Between about 2,900 and 3,500 ft in this area the rise in pressure and the rise in temperature nearly cancel, and density stays close to 750 kg/m³. Report capacity in million metric tons (Mt).

##### 4 Stage 2 scores

Score each surviving block 1 to 5 on six items. Apply the bands to unrounded values.

| **Item**                                            | **Weight** | **5**    | **4**               | **3**               | **2**               | **1**          |
|-----------------------------------------------------|------------|----------|---------------------|---------------------|---------------------|----------------|
| Capacity: P50 ÷ project mass                        | 25%        | ≥ 3.0    | 2.5 to \< 3.0       | 2.0 to \< 2.5       | 1.75 to \< 2.0      | 1.5 to \< 1.75 |
| Injectivity: perm × gross h (mD-ft)                 | 20%        | ≥ 40,000 | 32,000 to \< 40,000 | 24,000 to \< 32,000 | 18,000 to \< 24,000 | \< 18,000      |
| Plugged wells reaching the Eau Claire within 3.0 mi | 20%        | 0        | 1                   | 2                   | 3                   | 4 or more      |
| Land: tracts per 1,000 acres                        | 15%        | ≤ 8      | \> 8 to 11          | \> 11 to 14         | \> 14 to 17         | \> 17          |
| Control: distance to nearest control well (mi)      | 10%        | ≤ 3      | \> 3 to 6           | \> 6 to 9           | \> 9 to 12          | \> 12          |
| Pipeline: distance from source (mi)                 | 10%        | ≤ 5      | \> 5 to 8           | \> 8 to 12          | \> 12 to 16         | \> 16          |

The total is the weighted average, out of 5.00. Rank on the total.

Then rank again with all six items weighted equally. If that changes the top three, say so, and say which block moves.

##### 5 What goes out

The workbook stays with us. It shows every block, every input, each cut-off result, the scores, both rankings and the well-by-well list behind cut-off 6 and the plugged-well score. Keep the formulas live so the next person can change a weight.

The site shortlist goes to the client. It is two pages. Page 1 is the map: all blocks colored by result, the source, the faults, the old wells that knocked blocks out, county lines, scale bar and north arrow. Page 2 covers the top three in order, with the P10, P50 and P90 capacity, why each one made it, and what has to be proved first at each. Write it for people who are not geologists.

Two things are not scored but must be mentioned for any shortlisted block they touch:

- a well point over a sole-source aquifer

- an earthquake of M 3.0 or larger within 10 miles of the well point

## Simpson\_project\_numbers.eml

[Open the file](inputs/Simpson_project_numbers.eml) · email, 1 KB

```
From: Andrew Simpson <asimpson@twincreekethanol.com>
To: Duane Haddad <dhaddad@losantivilleland.com>
Cc: Teresa Palmer <tpalmer@losantivilleland.com>
Date: Thu, 08 Jan 2026 15:42:10 -0500
Subject: CO2 storage sites - project numbers for your screening

Duane,

Following up on Tuesday's call. Here are the numbers to screen against.

- Plant: 105 million gal/yr nameplate, south of Eaton on the rail spur.
- CO2 to store: 300,000 metric tons a year off the fermenters. It is
  better than 99% pure once it is dried.
- Injection period: 20 years. That makes 6.0 million metric tons total.
- Pipeline: the board will not look at anything more than 20 miles from
  the plant, straight line. Cost per mile is what kills this for us, so
  please treat that as a hard stop.
- One site, one injection well. We do not want to split the stream.
- Ohio or Indiana are both fine.

What I need is the three places you would go first, in order, so Teresa's
people can start talking to landowners. The board meets Tuesday,
February 3 and I want to put your map in front of them. Most of them
farm around here and none of them are geologists.

They will ask why we can't just drill at the plant. We own 212 acres
there and it would save us the whole pipeline. If the answer is no, I
need a reason I can say out loud in one or two sentences.

Thanks,

Andrew Simpson
General Manager
Twin Creek Ethanol, LLC
Eaton, Ohio
```

## TCE\_basemap.geojson

[Open the file](inputs/TCE_basemap.geojson) · map data, 14 KB

```
{"type":"FeatureCollection","name":"TCE_basemap","features":[{"type":"Feature","properties":{"layer":"county","name":"Preble","state":"OH"},"geometry":{"type":"Polygon","coordinates":[[[-84.815,39.567],[-84.478,39.567],[-84.478,39.918],[-84.815,39.918],[-84.815,39.567]]]}},{"type":"Feature","properties":{"layer":"county","name":"Darke","state":"OH"},"geometry":{"type":"Polygon","coordinates":[[[-84.812,39.918],[-84.432,39.918],[-84.432,40.354],[-84.812,40.354],[-84.812,39.918]]]}},{"type":"Feature","properties":{"layer":"county","name":"Butler","state":"OH"},"geometry":{"type":"Polygon","coordinates":[[[-84.817,39.3],[-84.34,39.3],[-84.34,39.567],[-84.817,39.567],[-84.817,39.3]]]}},{"type":"Feature","properties":{"layer":"county","name":"Montgomery","state":"OH"},"geometry":{"type":"Polygon","coordinates":[[[-84.478,39.58],[-84.05,39.58],[-84.05,39.918],[-84.478,39.918],[-84.478,39.58]]]}},{"type":"Feature","properties":{"layer":"county","name":"Wayne","state":"IN"},"geometry":{"type":"Polygon","coordinates":[[[-85.201,39.725],[-84.815,39.725],[-84.815,40.006],[-85.201,40.006],[-85.201,39.725]]]}},{"type":"Feature","properties":{"layer":"county","name":"Union","state":"IN"},"geometry":{"type":"Polygon","coordinates":[[[-85.036,39.525],[-84.817,39.525],[-84.817,39.725],[-85.036,39.725],[-85.036,39.525]]]}},{"type":"Feature","properties":{"layer":"county","name":"Randolph","state":"IN"},"geometry":{"type":"Polygon","coordinates":[[[-85.219,40.006],[-84.812,40.006],[-84.812,40.308],[-85.219,40.308],[-85.219,40.006]]]}},{"type":"Feature","properties":{"layer":"county","name":"Fayette","state":"IN"},"geometry":{"type":"Polygon","coordinates":[[[-85.3,39.525],[-85.036,39.525],[-85.036,39.725],[-85.3,39.725],[-85.3,39.525]]]}},{"type":"Feature","properties":{"layer":"aquifer","name":"Great Miami buried valley (sole-source)"},"geometry":{"type":"Polygon","coordinates":[[[-84.18317317717262,39.71657161301612],[-84.26657393571672,39.61125914857337],[-84.34878679656441,39.528786796564404],[-84.42991736292859,39.49104068647517],[-84.4774226991588,39.42024486176394],[-84.54946775719006,39.33812702568937],[-84.57094804033589,39.330014983416355],[-84.59187297431063,39.33946775719006],[-84.5995938163923,39.35508003746571],[-84.59599752061622,39.37497093590289],[-84.52387140381664,39.458276163406985],[-84.47326922646768,39.533935234342245],[-84.41199852816803,39.56437111117006],[-84.50033507586345,39.642785819434096],[-84.54466934913403,39.69022822469968],[-84.56073266759293,39.742087411733486],[-84.55616233043739,39.756463087682064],[-84.5447873325128,39.76099858657944],[-84.53353691231794,39.75616233043738],[-84.5176910545975,39.708118455101534],[-84.47894583814636,39.666605723189605],[-84.3823994949366,39.58002691193458],[-84.31238809963823,39.65003830723297],[-84.23641172165111,39.745008779716834],[-84.20382256207863,39.82823418591575],[-84.19241408832904,39.83731099432388],[-84.17807393487114,39.839938107373705],[-84.15746862754654,39.82980750502621],[-84.1500618926263,39.80807393487113],[-84.18317317717262,39.71657161301612]]]}},{"type":"Feature","properties":{"layer":"block","block":"TC-01","township":"Gasper","county":"Preble","state":"OH","acres":18580},"geometry":{"type":"Polygon","coordinates":[[[-84.68,39.658],[-84.68,39.672],[-84.701,39.672],[-84.701,39.741],[-84.625,39.741],[-84.625,39.715],[-84.592,39.715],[-84.592,39.658],[-84.68,39.658]]]}},{"type":"Feature","properties":{"layer":"block","block":"TC-02","township":"Dixon","county":"Preble","state":"OH","acres":20670},"geometry":{"type":"Polygon","coordinates":[[[-84.812,39.742],[-84.703,39.742],[-84.703,39.657],[-84.78,39.657],[-84.78,39.672],[-84.812,39.672],[-84.812,39.742]]]}},{"type":"Feature","properties":{"layer":"block","block":"TC-03","township":"Lanier","county":"Preble","state":"OH","acres":19510},"geometry":{"type":"Polygon","coordinates":[[[-84.48,39.68],[-84.5,39.68],[-84.5,39.657],[-84.59,39.657],[-84.59,39.742],[-84.56,39.742],[-84.56,39.727],[-84.52,39.727],[-84.52,39.742],[-84.48,39.742],[-84.48,39.68]]]}},{"type":"Feature","properties":{"layer":"block","block":"TC-04","township":"Israel","county":"Preble","state":"OH","acres":17190},"geometry":{"type":"Polygon","coordinates":[[[-84.812,39.58],[-84.812,39.655],[-84.708,39.655],[-84.708,39.592],[-84.75,39.592],[-84.75,39.58],[-84.812,39.58]]]}},{"type":"Feature","properties":{"layer":"block","block":"TC-05","township":"Somers","county":"Preble","state":"OH","acres":18980},"geometry":{"type":"Polygon","coordinates":[[[-84.7,39.655],[-84.592,39.655],[-84.592,39.6],[-84.612,39.6],[-84.612,39.569],[-84.7,39.569],[-84.7,39.655]],[[-84.664,39.64],[-84.664,39.618],[-84.636,39.618],[-84.636,39.64],[-84.664,39.64]]]}},{"type":"Feature","properties":{"layer":"block","block":"TC-06","township":"Washington","county":"Preble","state":"OH","acres":9570},"geometry":{"type":"Polygon","coordinates":[[[-84.612,39.782],[-84.69,39.782],[-84.69,39.792],[-84.701,39.792],[-84.701,39.829],[-84.612,39.829],[-84.612,39.782]]]}},{"type":"Feature","properties":{"layer":"block","block":"TC-07","township":"Jackson","county":"Preble","state":"OH","acres":20570},"geometry":{"type":"Polygon","coordinates":[[[-84.812,39.745],[-84.812,39.829],[-84.703,39.829],[-84.703,39.76],[-84.73,39.76],[-84.73,39.745],[-84.812,39.745]]]}},{"type":"Feature","properties":{"layer":"block","block":"TC-08","township":"Jefferson","county":"Preble","state":"OH","acres":17940},"geometry":{"type":"Polygon","coordinates":[[[-84.724,39.916],[-84.724,39.895],[-84.703,39.895],[-84.703,39.832],[-84.812,39.832],[-84.812,39.843],[-84.775,39.843],[-84.775,39.872],[-84.812,39.872],[-84.812,39.916],[-84.724,39.916]]]}},{"type":"Feature","properties":{"layer":"block","block":"TC-09","township":"Harrison","county":"Preble","state":"OH","acres":17810},"geometry":{"type":"Polygon","coordinates":[[[-84.59,39.916],[-84.5,39.916],[-84.5,39.895],[-84.481,39.895],[-84.481,39.832],[-84.515,39.832],[-84.515,39.858],[-84.56,39.858],[-84.56,39.832],[-84.59,39.832],[-84.59,39.916]]]}},{"type":"Feature","properties":{"layer":"block","block":"TC-10","township":"Butler","county":"Darke","state":"OH","acres":20790},"geometry":{"type":"Polygon","coordinates":[[[-84.715,40.005],[-84.602,40.005],[-84.602,39.921],[-84.715,39.921],[-84.715,39.96],[-84.69,39.96],[-84.69,39.985],[-84.715,39.985],[-84.715,40.005]]]}},{"type":"Feature","properties":{"layer":"block","block":"TC-11","township":"Boston","county":"Wayne","state":"IN","acres":17700},"geometry":{"type":"Polygon","coordinates":[[[-84.915,39.727],[-84.915,39.806],[-84.818,39.806],[-84.818,39.727],[-84.915,39.727]],[[-84.846,39.746],[-84.858,39.746],[-84.858,39.735],[-84.846,39.735],[-84.846,39.746]]]}},{"type":"Feature","properties":{"layer":"block","block":"TC-12","township":"Abington","county":"Wayne","state":"IN","acres":16210},"geometry":{"type":"Polygon","coordinates":[[[-85.022,39.8],[-84.922,39.8],[-84.922,39.727],[-84.995,39.727],[-84.995,39.742],[-85.022,39.742],[-85.022,39.8]]]}},{"type":"Feature","properties":{"layer":"block","block":"TC-13","township":"Webster","county":"Wayne","state":"IN","acres":22470},"geometry":{"type":"Polygon","coordinates":[[[-85.02,39.889],[-85.02,39.975],[-84.905,39.975],[-84.905,39.889],[-84.93,39.889],[-84.93,39.903],[-84.952,39.903],[-84.952,39.889],[-85.02,39.889]]]}},{"type":"Feature","properties":{"layer":"block","block":"TC-14","township":"Harrison","county":"Union","state":"IN","acres":21650},"geometry":{"type":"Polygon","coordinates":[[[-84.925,39.723],[-84.818,39.723],[-84.818,39.632],[-84.895,39.632],[-84.895,39.65],[-84.925,39.65],[-84.925,39.723]]]}},{"type":"Feature","properties":{"layer":"block","block":"TC-15","township":"Madison","county":"Butler","state":"OH","acres":15360},"geometry":{"type":"Polygon","coordinates":[[[-84.505,39.563],[-84.405,39.563],[-84.405,39.53],[-84.425,39.53],[-84.425,39.485],[-84.44,39.485],[-84.44,39.498],[-84.47,39.498],[-84.47,39.485],[-84.505,39.485],[-84.505,39.563]]]}},{"type":"Feature","properties":{"layer":"block","block":"TC-16","township":"Jackson","county":"Montgomery","state":"OH","acres":17300},"geometry":{"type":"Polygon","coordinates":[[[-84.476,39.741],[-84.372,39.741],[-84.372,39.7],[-84.395,39.7],[-84.395,39.657],[-84.476,39.657],[-84.476,39.741]],[[-84.44,39.688],[-84.44,39.672],[-84.415,39.672],[-84.415,39.688],[-84.44,39.688]]]}},{"type":"Feature","properties":{"layer":"well_point","block":"TC-01"},"geometry":{"type":"Point","coordinates":[-84.648,39.7]}},{"type":"Feature","properties":{"layer":"well_point","block":"TC-02"},"geometry":{"type":"Point","coordinates":[-84.756,39.702]}},{"type":"Feature","properties":{"layer":"well_point","block":"TC-03"},"geometry":{"type":"Point","coordinates":[-84.535,39.701]}},{"type":"Feature","properties":{"layer":"well_point","block":"TC-04"},"geometry":{"type":"Point","coordinates":[-84.758,39.619]}},{"type":"Feature","properties":{"layer":"well_point","block":"TC-05"},"geometry":{"type":"Point","coordinates":[-84.646,39.612]}},{"type":"Feature","properties":{"layer":"well_point","block":"TC-06"},"geometry":{"type":"Point","coordinates":[-84.656,39.798]}},{"type":"Feature","properties":{"layer":"well_point","block":"TC-07"},"geometry":{"type":"Point","coordinates":[-84.752,39.787]}},{"type":"Feature","properties":{"layer":"well_point","block":"TC-08"},"geometry":{"type":"Point","coordinates":[-84.755,39.874]}},{"type":"Feature","properties":{"layer":"well_point","block":"TC-09"},"geometry":{"type":"Point","coordinates":[-84.536,39.872]}},{"type":"Feature","properties":{"layer":"well_point","block":"TC-10"},"geometry":{"type":"Point","coordinates":[-84.657,39.962]}},{"type":"Feature","properties":{"layer":"well_point","block":"TC-11"},"geometry":{"type":"Point","coordinates":[-84.866,39.76]}},{"type":"Feature","properties":{"layer":"well_point","block":"TC-12"},"geometry":{"type":"Point","coordinates":[-84.971,39.759]}},{"type":"Feature","properties":{"layer":"well_point","block":"TC-13"},"geometry":{"type":"Point","coordinates":[-84.964,39.933]}},{"type":"Feature","properties":{"layer":"well_point","block":"TC-14"},"geometry":{"type":"Point","coordinates":[-84.869,39.672]}},{"type":"Feature","properties":{"layer":"well_point","block":"TC-15"},"geometry":{"type":"Point","coordinates":[-84.456,39.524]}},{"type":"Feature","properties":{"layer":"well_point","block":"TC-16"},"geometry":{"type":"Point","coordinates":[-84.423,39.698]}},{"type":"Feature","properties":{"layer":"plant","name":"Twin Creek Ethanol"},"geometry":{"type":"Point","coordinates":[-84.64,39.715]}},{"type":"Feature","properties":{"layer":"fault","name":"BF-1","note":"basement fault, reprocessed 2D"},"geometry":{"type":"LineString","coordinates":[[-84.692,39.651],[-84.672,39.636],[-84.64,39.612],[-84.606,39.578],[-84.585,39.545]]}},{"type":"Feature","properties":{"layer":"fault","name":"BF-2","note":"basement fault, reprocessed 2D"},"geometry":{"type":"LineString","coordinates":[[-85.12,40.06],[-85.09,40.02],[-85.075,39.985],[-85.068,39.94]]}},{"type":"Feature","properties":{"layer":"epicenter","date":"1954-06-11","mag":2.6},"geometry":{"type":"Point","coordinates":[-84.905,39.478]}},{"type":"Feature","properties":{"layer":"epicenter","date":"1976-02-02","mag":2.4},"geometry":{"type":"Point","coordinates":[-84.205,39.83]}},{"type":"Feature","properties":{"layer":"epicenter","date":"1986-10-19","mag":3.2},"geometry":{"type":"Point","coordinates":[-84.598,40.052]}},{"type":"Feature","properties":{"layer":"epicenter","date":"1994-03-27","mag":2.3},"geometry":{"type":"Point","coordinates":[-85.066,40.128]}},{"type":"Feature","properties":{"layer":"epicenter","date":"2004-09-13","mag":2.1},"geometry":{"type":"Point","coordinates":[-84.668,39.425]}},{"type":"Feature","properties":{"layer":"epicenter","date":"2015-05-08","mag":2.5},"geometry":{"type":"Point","coordinates":[-84.532,40.232]}},{"type":"Feature","properties":{"layer":"class_I_well","name":"Class I Disposal Well 1","api":"34-017-20

… (the rest is in the original file)
```

## TCE\_candidate\_blocks.xlsx

[Open the file](inputs/TCE_candidate_blocks.xlsx) · Excel workbook, 12 KB

**Sheet: Blocks**

| Twin Creek Ethanol - candidate storage blocks, pass 1 layout |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Job 25-118   \|   Layout: T. Palmer, Land   \|   Grid values: N. Powell, GIS   \|   9 Jan 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Block | Township | County | State | Well point lat (NAD83) | Well point lon (NAD83) | Ground elev at well point (ft MSL) | Block area (GIS acres) | Surface tracts | Eau Claire top (ft subsea) | Eau Claire net shale (ft) | Mt. Simon top (ft subsea) | Mt. Simon base (ft subsea) | Mt. Simon avg porosity (%) | Mt. Simon avg perm (mD) | Over sole-source aquifer? |
| TC-01 | Gasper | Preble | OH | 39.7 | -84.648 | 1040 | 18580 | 168 | -1813 | 178 | -2272 | -2575 | 12.3 | 88 | N |
| TC-02 | Dixon | Preble | OH | 39.702 | -84.756 | 1062 | 20670 | 176 | -1845 | 224 | -2295 | -2611 | 12.6 | 92 | N |
| TC-03 | Lanier | Preble | OH | 39.701 | -84.535 | 905 | 19510 | 262 | -1780 | 131 | -2248 | -2528 | 11.6 | 74 | Y |
| TC-04 | Israel | Preble | OH | 39.619 | -84.758 | 985 | 17190 | 208 | -1851 | 219 | -2312 | -2612 | 11.9 | 85 | N |
| TC-05 | Somers | Preble | OH | 39.612 | -84.646 | 930 | 18980 | 214 | -1819 | 171 | -2290 | -2576 | 11.8 | 79 | N |
| TC-06 | Washington | Preble | OH | 39.798 | -84.656 | 1085 | 9570 | 188 | -1808 | 188 | -2253 | -2568 | 12.2 | 90 | N |
| TC-07 | Jackson | Preble | OH | 39.787 | -84.752 | 1128 | 20570 | 131 | -1837 | 228 | -2276 | -2614 | 13.3 | 122 | N |
| TC-08 | Jefferson | Preble | OH | 39.874 | -84.755 | 1105 | 17940 | 262 | -1833 | 235 | -2259 | -2604 | 12.8 | 101 | N |
| TC-09 | Harrison | Preble | OH | 39.872 | -84.536 | 1010 | 17810 | 245 | -1768 | 137 | -2212 | -2523 | 11.9 | 71 | N |
| TC-10 | Butler | Darke | OH | 39.962 | -84.657 | 1092 | 20790 | 196 | -1798 | 200 | -2220 | -2561 | 12.5 | 97 | N |
| TC-11 | Boston | Wayne | IN | 39.76 | -84.866 | 1074 | 17700 | 122 | -1873 | 275 | -2306 | -2664 | 13.7 | 124 | N |
| TC-12 | Abington | Wayne | IN | 39.759 | -84.971 | 985 | 16210 | 181 | -1904 | 319 | -2329 | -2696 | 13.1 | 113 | N |
| TC-13 | Webster | Wayne | IN | 39.933 | -84.964 | 1140 | 22470 | 128 | -1889 | 329 | -2291 | -2695 | 13.9 | 131 | N |
| TC-14 | Harrison | Union | IN | 39.672 | -84.869 | 1018 | 21650 | 171 | -1880 | 270 | -2325 | -2664 | 12.7 | 96 | N |
| TC-15 | Madison | Butler | OH | 39.524 | -84.456 | 702 | 15360 | 371 | -1768 | 124 | -2267 | -2503 | 11.4 | 68 | Y |
| TC-16 | Jackson | Montgomery | OH | 39.698 | -84.423 | 880 | 17300 | 296 | -1747 | 74 | -2224 | -2477 | 10.1 | 55 | N |

… (more columns in the original file)

**Sheet: Control wells**

| Wells with core or log porosity through the full Mt. Simon |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| These are the wells the regional grids are tied to. All of them are also in the well CSV. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| API | Well | County | State | Lat (NAD83) | Lon (NAD83) | KB elev (ft MSL) | Eau Claire top (ft MD) | Eau Claire net shale (ft) | Mt. Simon top (ft MD) | Middle Run top (ft MD) | Avg porosity (%) | Avg perm (mD) | Mt. Simon TDS (mg/L) | Porosity source |
| 34-017-20031 | Class I Disposal Well 1 | Butler | OH | 39.4985 | -84.401 | 664 | 2418 | 126 | 2925 | 3143 | 11.5 | 66 | 121000 | Core + sonic |
| 34-037-20048 | Strat Test BR-1 | Darke | OH | 40.022 | -84.703 | 1103 | 2910 | 188 | 3320 | 3685 | 12.6 | 99 | 168000 | Core + triple combo |
| 34-113-20032 | Stiver 1 | Montgomery | OH | 39.725 | -84.448 | 902 | 2654 | 70 | 3126 | 3392 | 10.9 | 52 | 134000 | Density-neutron |
| 34-135-20150 | Ridenour 1-A | Preble | OH | 39.601 | -84.783 | 1002 | 2861 | 186 | 3323 | 3630 | 12 | 80 | 147000 | Density-neutron |
| 34-135-20155 | Locke 1 | Preble | OH | 39.861 | -84.562 | 1021 | 2797 | 139 | 3241 | 3552 | 11.7 | 73 | 152000 | Density-neutron |
| 13-135-10017 | Strat Test RA-1 | Randolph | IN | 40.061 | -84.902 | 1171 | 3033 | 246 | 3422 | 3831 | 14 | 134 | 189000 | Core + triple combo |
| 13-161-10063 | Retherford 1 | Union | IN | 39.631 | -84.989 | 1001 | 2919 | 224 | 3360 | 3711 | 12.9 | 102 | 176000 | Density-neutron |
| 13-177-10086 | Strat Test WY-2 | Wayne | IN | 39.762 | -84.822 | 1109 | 2968 | 206 | 3405 | 3747 | 13.5 | 121 | 171000 | Core + triple combo |

**Sheet: Data notes**

| Data notes - N. Powell, 9 Jan 2026 |   |
|---|---|
| Blocks |   |
| Well point | Proposed injection well location. Teresa put it on the largest farm tract near the middle of each block. All distances and depths get measured from here. |
| Formation tops | Sampled at the well point from our regional structure grids (rev. Nov 2025). Subsea elevations, negative is below sea level. Mt. Simon base is the top of the Middle Run. |
| Porosity, perm, net shale | Block averages from the regional grids. Porosity is total porosity over the gross Mt. Simon. Perm is horizontal, thickness-weighted. |
| Block area | NAD83 / UTM 16N acres from the polygon, rounded to 10. Towns, parks and cut-outs already removed. |
| Surface tracts | Count of auditor parcels over 2 acres that fall at least half inside the block. |
| Sole-source aquifer | Y where the well point falls inside the Great Miami buried valley outline on our base map. |
| Well CSV (TCE\_wells\_over\_1000ft.csv) |   |
| Coverage | Every well we have on file deeper than 1,000 ft in and around the blocks, state records plus our own scout cards. Pulled 7 Jan 2026. |
| TD\_FM | Formation at total depth: TRN Trenton, BR Black River, KNX Knox, EC Eau Claire, MTS Mt. Simon, MDR Middle Run. Blank = not on the card. |
| STATUS | P&amp;A plugged and abandoned; D&amp;A dry and abandoned; TA temporarily abandoned; INJ active injection; UNK unknown. |
| PLUG\_REC | Y = plugging affidavit in the state file. N = looked, none on file. Blank = well not plugged. |
| TD\_FT | Measured from KB. All of these are vertical holes. |
| Base map (TCE\_basemap.geojson) |   |
| Layers | One file, lat/lon NAD83. Use the "layer" property to split it: block, well\_point, plant, county, fault, epicenter, class\_I\_well, aquifer, park\_lake, town, highway. |
| Faults | Basement faults BF-1 and BF-2, picked on reprocessed 2D lines. County, aquifer, lake and highway outlines are generalized, fine for a page-size map but not for survey. |
| Epicenters | Our compilation from the public catalogs, M 2.0 and up, 1950 to 2025. |

## TCE\_wells\_over\_1000ft.csv

[Open the file](inputs/TCE_wells_over_1000ft.csv) · CSV table, 7 KB

| API | STATE | COUNTY | TWP | OPERATOR | LEASE | WELL\_NO | LAT83 | LON83 | KB\_ELEV\_FT | TD\_FT | TD\_FM | YR\_COMPL | STATUS | PLUG\_DATE | PLUG\_REC |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 34-017-20031 | OH | Butler | Madison | (industrial, Class I) | Disposal Well | 1 | 39.4985 | -84.4010 | 664 | 3232 | MDR | 1967 | INJ |   |   |
| 34-017-20032 | OH | Butler | Madison | (industrial, Class I) | Disposal Well | 2 | 39.5010 | -84.3985 | 668 | 3255 | MDR | 1968 | INJ |   |   |
| 34-017-20041 | OH | Butler | Milford | Kessling Petroleum | Pierson | 1 | 39.5370 | -84.6380 | 812 | 1875 | KNX | 1970 | P&amp;A | 1970-06-24 | Y |
| 34-017-20047 | OH | Butler | Oxford | Kessling Petroleum | Beckett | 1 | 39.5160 | -84.7080 | 944 | 3325 | MTS | 1971 | P&amp;A | 1971-04-03 | Y |
| 34-037-20020 | OH | Darke | Butler | Greenville Nat. Gas | Ary | 1 | 39.9700 | -84.6720 | 1094 | 1173 | TRN | 1927 | UNK |   | N |
| 34-037-20021 | OH | Darke | Butler | Greenville Nat. Gas | Coning | 1 | 39.9510 | -84.6690 | 1089 | 1168 | TRN | 1927 | P&amp;A | 1944-04-11 | Y |
| 34-037-20028 | OH | Darke | Butler | Greenville Nat. Gas | Coning | 2 | 39.9530 | -84.6740 | 1091 | 1170 | TRN | 1928 | UNK |   | N |
| 34-037-20030 | OH | Darke | Twin | Greenville Nat. Gas | Rhoades | 1 | 39.9810 | -84.5510 | 1051 | 1129 | TRN | 1930 | D&amp;A |   | N |
| 34-037-20032 | OH | Darke | Liberty | Greenville Nat. Gas | Sharp | 1 | 40.0410 | -84.7520 | 1140 | 1226 | TRN | 1931 | UNK |   | N |
| 34-037-20033 | OH | Darke | Butler | Whitewater Drilling Co | Baughman | 1 | 39.9470 | -84.6330 | 1088 | 2075 | KNX | 1960 | P&amp;A | 1960-08-16 | Y |
| 34-037-20037 | OH | Darke | Harrison | Seven Mile Oil &amp; Gas | Noggle | 1 | 39.9790 | -84.7630 | 1134 | 2160 | KNX | 1964 | P&amp;A | 1964-09-09 | Y |
| 34-037-20044 | OH | Darke | Neave | Seven Mile Oil &amp; Gas | Deeter | 2 | 40.0350 | -84.6280 | 1079 | 2310 | KNX | 1965 | P&amp;A | 1965-10-12 | Y |
| 34-037-20048 | OH | Darke | Butler | Stillwater Basin Research | Strat Test | BR-1 | 40.0220 | -84.7030 | 1103 | 3762 | MDR | 2007 | P&amp;A | 2008-02-12 | Y |
| 34-113-20019 | OH | Montgomery | Clay | Whitewater Drilling Co | Niswonger | 1 | 39.8870 | -84.4130 | 1004 | 3310 |   | 1960 | P&amp;A | 1961-01-18 | Y |
| 34-113-20024 | OH | Montgomery | Perry | Whitewater Drilling Co | Heeter | 1 | 39.7810 | -84.4250 | 958 | 1390 | BR | 1960 | P&amp;A | 1960-03-29 | Y |
| 34-113-20027 | OH | Montgomery | German | Dravo Run Exploration | Emerick | 1 | 39.6390 | -84.3980 | 846 | 1940 | KNX | 1982 | P&amp;A | 1982-12-03 | Y |
| 34-113-20032 | OH | Montgomery | Jackson | Dravo Run Exploration | Stiver | 1 | 39.7250 | -84.4480 | 902 | 3455 | MDR | 1983 | P&amp;A | 1983-09-16 | Y |
| 34-135-20021 | OH | Preble | Jefferson | Eldorado Gas Co | Reid Heirs | 1 | 39.8690 | -84.7690 | 1100 | 1120 |   | 1928 | UNK |   | N |
| 34-135-20027 | OH | Preble | Jefferson | Eldorado Gas Co | Paxton | 1 | 39.8810 | -84.7410 | 1117 | 1146 | TRN | 1929 | UNK |   | N |
| 34-135-20036 | OH | Preble | Jackson | Eldorado Gas Co | Schlientz | 1 | 39.8080 | -84.7690 | 1141 | 1164 | TRN | 1931 | D&amp;A |   | N |
| 34-135-20037 | OH | Preble | Jackson | Eldorado Gas Co | Schlientz | 2 | 39.8040 | -84.7740 | 1138 | 1152 | TRN | 1932 | UNK |   | N |
| 34-135-20045 | OH | Preble | Monroe | Eldorado Gas Co | Banta | 4 | 39.9010 | -84.6630 | 1110 | 1205 | TRN | 1933 | P&amp;A | 1951-06-05 | Y |
| 34-135-20051 | OH | Preble | Harrison | Lewisburg Fuel | Kimmel | 1 | 39.8790 | -84.5270 | 1018 | 1096 | TRN | 1936 | UNK |   | N |
| 34-135-20059 | OH | Preble | Twin | Lewisburg Fuel | Leiber | 1 | 39.7960 | -84.5400 | 985 | 1071 | TRN | 1937 | D&amp;A |   | N |
| 34-135-20064 | OH | Preble | Monroe | H. Coblentz | Coblentz | 1 | 39.8920 | -84.6410 | 1102 | 1188 | TRN | 1938 | D&amp;A |   | N |
| 34-135-20067 | OH | Preble | Lanier | Lewisburg Fuel | Unger | 1 | 39.6950 | -84.5480 | 912 | 1015 | TRN | 1939 | D&amp;A |   | N |
| 34-135-20069 | OH | Preble | Dixon | F. Toney | Toney | 1 | 39.7080 | -84.7780 | 1068 | 1093 | TRN | 1941 | D&amp;A |   | N |
| 34-135-20078 | OH | Preble | Jefferson | Whitewater Drilling Co | Murray Trust | 1 | 39.8880 | -84.7760 | 1131 | 3462 | MTS | 1959 | P&amp;A | 1959-06-20 | Y |
| 34-135-20084 | OH | Preble | Jackson | Whitewater Drilling Co | Crumbaker | 1 | 39.7710 | -84.7860 | 1119 | 1962 | KNX | 1959 | D&amp;A |   | N |
| 34-135-20089 | OH | Preble | Gasper | Seven Mile Oil &amp; Gas | Ulrich, H. | 1 | 39.6860 | -84.6290 | 1041 | 3655 | MDR | 1962 | TA |   |   |
| 34-135-20091 | OH | Preble | Gasper | Seven Mile Oil &amp; Gas | Focht | 1 | 39.7180 | -84.6720 | 1049 | 2104 | KNX | 1963 | P&amp;A | 1963-03-18 | Y |
| 34-135-20098 | OH | Preble | Jefferson | Seven Mile Oil &amp; Gas | Hapner | 3 | 39.8530 | -84.7330 | 1098 | 3088 | EC | 1964 | P&amp;A | 1964-12-11 | Y |
| 34-135-20104 | OH | Preble | Jackson | Seven Mile Oil &amp; Gas | Petry | 1 | 39.7990 | -84.7330 | 1140 | 2185 | KNX | 1964 | P&amp;A | 1964-04-22 | Y |
| 34-135-20112 | OH | Preble | Lanier | Kessling Petroleum | Aukerman Unit | 1 | 39.7210 | -84.5180 | 921 | 3205 | MTS | 1966 | P&amp;A | 1966-09-14 | Y |
| 34-135-20113 | OH | Preble | Dixon | Kessling Petroleum | Swisher Bros | 1 | 39.6790 | -84.7360 | 1070 | 3104 | EC | 1967 | P&amp;A | 1967-08-30 | Y |
| 34-135-20122 | OH | Preble | Israel | Kessling Petroleum | McQuiston | 1 | 39.6290 | -84.7410 | 978 | 1415 | BR | 1967 | P&amp;A | 1967-12-19 | Y |
| 34-135-20128 | OH | Preble | Lanier | Kessling Petroleum | Voge | 2 | 39.6800 | -84.5610 | 958 | 2895 | EC | 1968 | P&amp;A | 1968-11-02 | Y |
| 34-135-20136 | OH | Preble | Somers | Kessling Petroleum | Dillman | 1 | 39.6310 | -84.6750 | 948 | 1990 | KNX | 1968 | P&amp;A | 1968-05-29 | Y |
| 34-135-20138 | OH | Preble | Gratis | Kessling Petroleum | Zehring | 1 | 39.6360 | -84.5290 | 882 | 1322 | BR | 1968 | P&amp;A | 1968-03-05 | Y |
| 34-135-20143 | OH | Preble | Washington | Kessling Petroleum | Glander | 1 | 39.8010 | -84.6330 | 1092 | 2240 | KNX | 1969 | P&amp;A | 1969-07-01 | Y |
| 34-135-20145 | OH | Preble | Lanier | Dravo Run Exploration | Brubaker | 1 | 39.7130 | -84.5010 | 884 | 3442 | MDR | 1984 | P&amp;A | 1984-07-27 | Y |
| 34-135-20150 | OH | Preble | Israel | Dravo Run Exploration | Ridenour | 1-A | 39.6010 | -84.7830 | 1002 | 3688 | MDR | 1985 | P&amp;A | 1985-10-08 | Y |
| 34-135-20155 | OH | Preble | Harrison | Dravo Run Exploration | Locke | 1 | 39.8610 | -84.5620 | 1021 | 3610 | MDR | 1986 | P&amp;A | 1986-05-19 | Y |
| 13-041-10038 | IN | Fayette | Waterloo | Hoosier Crest Oil | Henwood | 1 | 39.7050 | -85.0750 | 962 | 2095 | KNX | 1965 | P&amp;A | 1965-11-30 | Y |
| 13-135-10017 | IN | Randolph | Greensfork | Stillwater Basin Research | Strat Test | RA-1 | 40.0610 | -84.9020 | 1171 | 3905 | MDR | 2009 | P&amp;A | 2010-01-15 | Y |
| 13-161-10033 | IN | Union | Center | Liberty Light &amp; Fuel | Huddleston | 1 | 39.6440 | -84.9340 | 985 | 1040 | TRN | 1915 | UNK |   | N |
| 13-161-10041 | IN | Union | Harrison | Hoosier Crest Oil | Stanton | 1 | 39.6560 | -84.8930 | 1027 | 3410 |   | 1958 | D&amp;A |   | N |
| 13-161-10045 | IN | Union | Center | Hoosier Crest Oil | Bertch | 1 | 39.6420 | -84.9230 | 989 | 2130 | KNX | 1961 | P&amp;A | 1961-05-16 | Y |
| 13-161-10048 | IN | Union | Harrison | Hoosier Crest Oil | Filer | 1 | 39.6790 | -84.8580 | 1032 | 1448 | BR | 1963 | P&amp;A | 1963-07-19 | Y |
| 13-161-10055 | IN | Union | Harrison | Hoosier Crest Oil | Gavin Unit | 1 | 39.6900 | -84.8450 | 1036 | 3097 | EC | 1964 | P&amp;A | 1964-08-13 | Y |
| 13-161-10063 | IN | Union | Liberty | Dravo Run Exploration | Retherford | 1 | 39.6310 | -84.9890 | 1001 | 3776 | MDR | 1986 | P&amp;A | 1986-11-21 | Y |
| 13-177-10016 | IN | Wayne | Wayne | Richmond Natural Gas | Test Creek | 1 | 39.7960 | -84.8590 | 1031 | 1058 |   | 1908 | UNK |   | N |
| 13-177-10023 | IN | Wayne | Franklin | Richmond Natural Gas | Jessup | 1 | 39.9420 | -84.8410 | 1152 | 1180 | TRN | 1909 | UNK |   | N |
| 13-177-10026 | IN | Wayne | Centre | Richmond Natural Gas | King | 1 | 39.8110 | -84.9830 | 1010 | 1066 | TRN | 1909 | UNK |   | N |
| 13-177-10035 | IN | Wayne | Franklin | Richmond Natural Gas | Jessup | 2 | 39.9450 | -84.8380 | 1155 | 1190 | TRN | 1910 | UNK |   | N |
| 13-177-10042 | IN | Wayne | Webster | Richmond Natural Gas | Dougan | 1 | 39.9120 | -84.9530 | 1128 | 1162 | TRN | 1910 | UNK |   | N |
| 13-177-10049 | IN | Wayne | New Garden | Richmond Natural Gas | Hough | 1 | 39.9580 | -84.9020 | 1163 | 1204 | TRN | 1911 | UNK |   | N |
| 13-177-10052 | IN | Wayne | Boston | Richmond Natural Gas | Beard | 1 | 39.7710 | -84.8890 | 1082 | 1107 | TRN | 1912 | UNK |   | N |
| 13-177-10055 | IN | Wayne | Boston | Richmond Natural Gas | Beard | 2 | 39.7680 | -84.8940 | 1079 | 1110 | TRN | 1912 | UNK |   | N |

… (7 more rows in the original file)
