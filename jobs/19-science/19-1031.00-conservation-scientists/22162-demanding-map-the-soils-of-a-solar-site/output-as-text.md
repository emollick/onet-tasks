# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Dolan\_Creek\_Cover\_Note.docx

[Open the file](output/Dolan_Creek_Cover_Note.docx) · Word document, 39 KB

#### Dolan Creek soil map: what to use and where to be careful

**To:** Priya Little, Civil Design **Copy:** Adam Alvarez; Terrence Palmer  
**From:** Land and Soil Resources **Date:** July 17, 2026

The soil map is ready for your grading sheets. It has 12 map units plus the stock pond on 601.7 acres, with one topsoil depth for each unit. Three units have no topsoil to salvage: **ShC3, ZoAw and UdC**, 23.7 acres in all. The largest side-slope unit, **ShC2**, has only 7 in.

| **Unit**  | **Soil and position**                     | **Acres** | **Topsoil, in. (range)** | **What is under it**                                         |
|-----------|-------------------------------------------|-----------|--------------------------|--------------------------------------------------------------|
| **MkA**   | Macksburg, ridgetop                       | 97.0      | **16 (14 to 18)**        | Clayey subsoil, seasonally wet                               |
| **ShB**   | Sharpsburg, upper slopes                  | 70.1      | **15 (13 to 16)**        | Clayey subsoil                                               |
| **ShC2**  | Sharpsburg, moderately eroded side slopes | 91.2      | **7 (6 to 8)**           | Clayey subsoil                                               |
| **ShC3**  | Sharpsburg, severely eroded side slopes   | 11.8      | **0**                    | Subsoil is already at the surface                            |
| **OkC**   | Oska, bench                               | 41.8      | **13 (10 to 14)**        | Hard limestone at 26 to 37 in.                               |
| **SnOkD** | Snead and Oska, steep side slope          | 44.1      | **12 (10 to 14)**        | Soft shale at 25 to 32 in. or hard limestone at 26 to 33 in. |
| **GrC**   | Greenton, lower side slope                | 49.3      | **13 (12 to 15)**        | Clay; no rock to 60 in.                                      |
| **SaB**   | Sampsel, footslope                        | 44.7      | **15 (14 to 19)**        | Wet clay; water at 19 to 32 in. in June                      |
| **ZoA**   | Zook, flood plain                         | 73.0      | **28 (25 to 29)**        | Wet clay; water at 23 to 38 in. in June                      |
| **ZoAw**  | Zook under overwash, two fans             | 7.8       | **0**                    | 10 to 28 in. of pale wash, then old topsoil                  |
| **KeA**   | Kennebec, along the creek                 | 65.3      | **43 (41 to 45)**        | Silt loam                                                    |
| **UdC**   | Backfilled coal test pit                  | 4.1       | **0**                    | Mixed shale, limestone blocks, coal bits, voids              |

Depths are medians of the dark surface layer measured in 2026. For ZoA and KeA they are what is there, not what you must take. In ZoA the soil below the plow layer (7 to 9 in.) is about 40 percent clay, sticky, and hard to place. If you strip that deep, stockpile it apart.

##### How the calls that affect you were made

- **Eroded side slopes.** A never-plowed fencerow beside the cemetery has 16 in. of topsoil. On ShC2 the plow layer is all that is left, 6 to 8 in. On ShC3 the plow layer is subsoil. ShC3 was drawn from the light areas on the April image and checked with 7 borings.

- **1981 borings.** I used them for soil type and depth to rock, not for topsoil. Borings on what is now ShC2 and ShC3 had 10 to 13 in. in 1981. Using those depths today would put subsoil in your stockpiles. Their coordinates were on the old datum and have been moved about 690 ft to fit.

- **Snead and Oska together (SnOkD).** A 120 ft trench crossed limestone and shale in bands 21 to 41 ft wide, with nothing at the surface to tell them apart. That is too narrow to map under the 100 ft rule. Topsoil is about the same on both, so one stripping depth works. Excavation will not be the same on both.

- **West half textures.** The west-half field clay estimates ran about 6 points low against the lab. I went by the lab, so units carry across both halves with no line between them.

- **Overwash (ZoAw).** The surface is pale silt loam washed out of the draws, very low in organic matter where tested. I set topsoil at 0. If you must cut there, set the wash aside first; the old topsoil below it is 16 to 20 in. thick.

- **Test pit (UdC).** A 1984 memo says the pit was filled with shale, limestone and soil and no topsoil was kept. Elevation, EM readings and three borings confirm the outline.

##### Where not to lean on the map

- **Rock in SnOkD.** The map cannot tell you limestone or shale at a given pile, trench or cut. West of 377,000 E, 6 of 9 borings hit limestone; east of it, 1 of 10 did. Get rock borings before you fix cuts or foundations in SnOkD or OkC.

- **Ground in UdC.** Expect uneven fill with voids. One boring caved at 51 in. Nobody has tested how deep the fill goes or whether it will carry load.

- **The exact line.** My estimate is within about 25 ft on crop ground and 50 ft in grass; it has not been tested. In the field, stop stripping when the soil turns from dark to brown, olive or reddish clay, even if the sheet says deeper.

- **Small areas inside a unit.** Two severely eroded spots in ShC2 (FF-07, FF-08), each about 100 ft across, have no topsoil. Wet spots, ledges, the gully, the small pond and an old foundation with a capped cistern are also spot symbols. Flag them on the grading sheets.

- **The south edge of ShC3 on the east side.** Boring 26-136 there still has 9 in. of topsoil. Look before you waste it.

- **Below 60 in., and water.** Borings stop at 60 in. Water levels are from June only. The map is not a floodplain, wetland or geotechnical study.

- **The gas line.** Soil over the trench is disturbed and was not mapped separately. Clear any stripping there with the operator.

The workbook has the basis for every boring and pit. For Adam: the GeoJSON is in meters, NAD83 UTM Zone 15N (EPSG:26915). Soil polygons have layer = "soil" and spot symbols have layer = "spot".

## Dolan\_Creek\_Soil\_Map.geojson

[Open the file](output/Dolan_Creek_Soil_Map.geojson) · map data, 75 KB

```
{"type":"FeatureCollection","name":"dolan_creek_soil_map","crs":{"type":"name","properties":{"name":"urn:ogc:def:crs:EPSG::26915"}},"features":[{"type":"Feature","properties":{"layer":"soil","delin_id":"MkA-1","mu_sym":"MkA","mu_name":"Macksburg silty clay loam, 0 to 2 percent slopes","acres":94.83,"topsoil_in":16},"geometry":{"type":"Polygon","coordinates":[[[377392.672,4264592.828],[377400.504,4264599.996],[377407.649,4264607.99],[377406.0,4264608.0],[377404.2,4265007.3],[376196.9,4265010.4],[376197.831,4264526.802],[376200.54,4264527.46],[376214.87,4264533.13],[376228.239,4264539.761],[376238.657,4264546.843],[376247.968,4264555.032],[376257.751,4264565.248],[376265.319,4264575.16],[376269.722,4264583.135],[376272.893,4264591.971],[376274.327,4264599.572],[376274.667,4264609.508],[376272.968,4264623.759],[376265.887,4264656.384],[376263.254,4264671.185],[376261.599,4264686.488],[376261.496,4264699.785],[376262.733,4264712.906],[376264.976,4264725.537],[376268.034,4264737.466],[376271.923,4264748.577],[376278.469,4264762.031],[376287.373,4264775.627],[376297.583,4264787.917],[376307.974,4264797.526],[376320.888,4264807.112],[376335.103,4264815.397],[376350.891,4264822.109],[376366.414,4264826.585],[376383.615,4264829.338],[376404.719,4264830.0],[376427.712,4264828.209],[376451.162,4264824.162],[376475.056,4264818.056],[376540.141,4264798.141],[376561.893,4264789.893],[376578.666,4264781.666],[376594.211,4264772.211],[376608.704,4264761.704],[376627.736,4264745.736],[376640.311,4264733.311],[376651.67,4264719.67],[376663.032,4264703.532],[376673.38,4264686.38],[376691.328,4264654.329],[376698.298,4264643.837],[376702.874,4264638.56],[376708.051,4264634.246],[376713.817,4264631.377],[376718.388,4264630.457],[376722.967,4264630.737],[376727.34,4264632.237],[376731.321,4264634.868],[376735.852,4264639.834],[376741.152,4264649.364],[376751.366,4264674.134],[376757.971,4264687.529],[376767.461,4264703.039],[376779.194,4264718.806],[376786.308,4264726.692],[376795.462,4264735.038],[376806.791,4264743.709],[376818.96,4264751.54],[376833.901,4264759.099],[376850.253,4264765.245],[376866.17,4264769.284],[376881.17,4264771.36],[376894.488,4264771.669],[376909.893,4264770.292],[376926.665,4264767.162],[376944.19,4264762.19],[376965.516,4264753.516],[376975.366,4264748.366],[376984.606,4264742.606],[376993.182,4264736.182],[376999.722,4264730.222],[377005.632,4264723.632],[377010.964,4264716.464],[377016.742,4264707.242],[377021.051,4264699.051],[377028.174,4264681.174],[377033.102,4264663.602],[377039.184,4264632.184],[377042.457,4264620.457],[377047.477,4264610.486],[377050.795,4264606.327],[377054.681,4264602.781],[377062.389,4264598.37],[377071.441,4264595.991],[377081.471,4264595.495],[377107.936,4264597.173],[377121.681,4264596.91],[377136.812,4264594.791],[377154.229,4264589.729],[377171.553,4264582.053],[377185.514,4264573.514],[377196.6,4264564.6],[377219.711,4264542.721],[377228.307,4264536.428],[377233.117,4264533.961],[377238.306,4264532.146],[377243.804,4264531.103],[377249.472,4264530.891],[377258.853,4264532.296],[377267.692,4264535.432],[377277.446,4264540.563],[377300.641,4264554.859],[377313.81,4264561.69],[377331.727,4264568.773],[377362.402,4264578.098],[377373.501,4264581.999],[377383.676,4264586.824],[377392.672,4264592.828]]]}},{"type":"Feature","properties":{"layer":"soil","delin_id":"MkA-2","mu_sym":"MkA","mu_name":"Macksburg silty clay loam, 0 to 2 percent slopes","acres":2.16,"topsoil_in":16},"geometry":{"type":"Polygon","coordinates":[[[377770.197,4264540.303],[377806.919,4264553.581],[377809.572,4264554.206],[377809.5,4264605.5],[377675.873,4264606.328],[377683.485,4264581.485],[377690.286,4264550.786],[377692.599,4264543.101],[377695.653,4264536.168],[377698.637,4264531.693],[377701.026,4264529.148],[377706.835,4264525.304],[377710.218,4264524.056],[377715.74,4264523.032],[377725.479,4264523.373],[377731.257,4264524.562],[377738.645,4264526.924],[377770.197,4264540.303]]]}},{"type":"Feature","properties":{"layer":"soil","delin_id":"ShB-1","mu_sym":"ShB","mu_name":"Sharpsburg silty clay loam, 2 to 5 percent slopes","acres":70.08,"topsoil_in":15},"geometry":{"type":"Polygon","coordinates":[[[377738.645,4264526.924],[377731.257,4264524.562],[377725.479,4264523.373],[377715.74,4264523.032],[377710.218,4264524.056],[377706.835,4264525.304],[377701.026,4264529.148],[377698.637,4264531.693],[377695.653,4264536.168],[377692.599,4264543.101],[377690.286,4264550.786],[377683.485,4264581.485],[377675.873,4264606.328],[377407.649,4264607.99],[377400.504,4264599.996],[377392.672,4264592.828],[377383.676,4264586.824],[377373.501,4264581.999],[377362.402,4264578.098],[377331.727,4264568.773],[377313.81,4264561.69],[377300.641,4264554.859],[377277.446,4264540.563],[377267.692,4264535.432],[377258.853,4264532.296],[377249.472,4264530.891],[377243.804,4264531.103],[377238.306,4264532.146],[377233.117,4264533.961],[377228.307,4264536.428],[377219.711,4264542.721],[377196.6,4264564.6],[377185.514,4264573.514],[377171.553,4264582.053],[377154.229,4264589.729],[377136.812,4264594.791],[377121.681,4264596.91],[377107.936,4264597.173],[377081.471,4264595.495],[377071.441,4264595.991],[377062.389,4264598.37],[377054.681,4264602.781],[377050.795,4264606.327],[377047.477,4264610.486],[377042.457,4264620.457],[377039.184,4264632.184],[377033.102,4264663.602],[377028.174,4264681.174],[377021.051,4264699.051],[377016.742,4264707.242],[377010.964,4264716.464],[377005.632,4264723.632],[376999.722,4264730.222],[376993.182,4264736.182],[376984.606,4264742.606],[376975.366,4264748.366],[376965.516,4264753.516],[376944.19,4264762.19],[376926.665,4264767.162],[376909.893,4264770.292],[376894.488,4264771.669],[376881.17,4264771.36],[376866.17,4264769.284],[376850.253,4264765.245],[376833.901,4264759.099],[376818.96,4264751.54],[376806.791,4264743.709],[376795.462,4264735.038],[376786.308,4264726.692],[376779.194,4264718.806],[376767.461,4264703.039],[376757.971,4264687.529],[376751.366,4264674.134],[376741.152,4264649.364],[376735.852,4264639.834],[376731.321,4264634.868],[376727.34,4264632.237],[376722.967,4264630.737],[376718.388,4264630.457],[376713.817,4264631.377],[376708.051,4264634.246],[376702.874,4264638.56],[376698.298,4264643.837],[376691.328,4264654.329],[376673.38,4264686.38],[376663.032,4264703.532],[376651.67,4264719.67],[376640.311,4264733.311],[376627.736,4264745.736],[376608.704,4264761.704],[376594.211,4264772.211],[376578.666,4264781.666],[376561.893,4264789.893],[376540.141,4264798.141],[376475.056,4264818.056],[376451.162,4264824.162],[376427.712,4264828.209],[376404.719,4264830.0],[376383.615,4264829.338],[376366.414,4264826.585],[376350.891,4264822.109],[376335.103,4264815.397],[376320.888,4264807.112],[376307.974,4264797.526],[376297.583,4264787.917],[376287.373,4264775.627],[376278.469,4264762.031],[376271.923,4264748.577],[376268.034,4264737.466],[376264.976,4264725.537],[376262.733,4264712.906],[376261.496,4264699.785],[376261.599,4264686.488],[376263.254,4264671.185],[376265.887,4264656.384],[376272.968,4264623.759],[376274.667,4264609.508],[376274.327,4264599.572],[376272.893,4264591.971],[376269.722,4264583.135],[376265.319,4264575.16],[376257.751,4264565.248],[376247.968,4264555.032],[376238.657,4264546.843],[376228.239,4264539.761],[376214.87,4264533.13],[376200.54,4264527.46],[376197.831,4264526.802],[376198.214,4264327.965],[376198.375,4264244.397],[376212.138,4264241.267],[376223.881,4264240.648],[376229.844,4264241.315],[376237.657,4264243.012],[376263.372,4264251.862],[376272.791,4264254.21],[376284.606,4264255.26],[376295.622,4264254.421],[376298.25,4264277.025],[376321.745,4264275.145],[376322.253,4264296.631],[376324.64,4264335.862],[376324.95,4264375.452],[376324.259,4264399.756],[376321.334,4264435.953],[376321.75,4264465.632],[376321.354,4264477.105],[376319.881,4264490.412],[376315.429,4264518.316],[376314.176,4264531.408],[376314.464,4264544.317],[376316.895,4264556.244],[376319.699,4264563.332],[376324.272,4264571.231],[376354.387,4264608.613],[376362.456,4264620.544],[376380.272,4264650.228],[376386.625,4264658.875],[376392.565,4264665.435],[376399.213,4264671.287],[376406.533,4264676.467],[376432.296,4264690.703],[376446.604,4264696.351],[376454.619,4264698.196],[376463.186,4264699.253],[376483.182,4264699.6],[376506.835,4264698.755],[376512.74,4264697.679],[376518.12,4264695.869],[376525.679,4264691.133],[376531.69,4264684.685],[376547.426,4264662.926],[376570.277,4264638.277],[376579.097,4264627.097],[376600.475,4264593.475],[376616.941,4264562.441],[376624.811,4264550.311],[376630.808,4264543.817],[376636.365,4264539.421],[376642.586,4264535.834],[376649.366,4264533.209],[376654.704,4264532.013],[376660.14,4264531.587],[376669.119,4264532.656],[376677.709,4264535.604],[376695.825,4264544.611],[376706.526,4264548.538],[376716.194,4264550.507],[376736.329,4264552.75],[376745.878,4264554.955],[376751.189,4264556.945],[376757.728,4264560.302],[376777.092,4264573.015],[376783.567,4264575.665],[376788.699,4264576.686],[376793.959,4264576.762],[376799.226,4264575.941],[376820.015,4264568.604],[376829.228,4264566.519],[376839.076,4264565.882],[376866.852,4264566.441],[376903.003,4264563.926],[376914.755,4264562.047],[376923.438,4264558.753],[376930.825,4264553.795],[376938.07,4264546.068],[376944.751,4264535.251],[376950.94,4264521.44],[376957.687,4264503.187],[376962.926,4264485.926],[376965.526,4264473.526],[376969.145,4264447.145],[376970.673,4264441.174],[376972.847,4264435.848],[376975.769,4264431.274],[376980.872,4264426.403],[376985.559,4264423.658],[376992.794,4264421.147],[377000.874,4264419.854],[377011.628,4264419.67],[377053.768,4264424.226],[377075.078,4264425.224],[377096.554,4264424.54],[377116.71,4264422.21],[377151.475,4264416.975],[377167.814,4264413.314],[377177.137,4264410.137],[377185.741,4264406.241],[377209.18,4264392.204],[377219.146,4264387.397],[377226.29,4264385.156],[377231.813,4264384.197],[377237.334,4264383.994],[377242.7,4264384.633],[377249.358,4264386.84],[377256.561,4264391.59],[377261.421,4264396.612],[377272.519,4264410.481],[377277.901,4264415.099],[377282.653,4264417.847],[377288.053,4264419.947],[377294.024,4264421.476],[377317.782,4264425.218],[377329.859,4264428.141],[377342.443,4264433.057],[377355.065,4264440.435],[377363.376,4264447.124],[377370.693,4264454.807],[377393.004,4264484.996],[377402.056,4264495.943],[377408.458,4264502.029],[377415.963,4264506.933],[377422.99,4264509.632],[377430.836,4264511.098],[377457.469,4264511.27],[377466.954,4264512.375],[377475.928,4264514.95],[377496.819,4264523.426],[377504.401,4264525.211],[377512.311,4264525.764],[377518.232,4264525.279],[377523.948,4264524.06],[377536.106,4264519.079],[377574.348,4264497.348],[377581.593,4264492.093],[377587.971,4264485.971],[377592.398,4264480.398],[377596.272,4264474.272],[377599.64,4264467.64],[377603.182,4264458.682],[377606.96,4264444.96],[377611.576,4264419.577],[377614.545,4264410.055],[377617.186,4264405.222],[377619.387,4264402.468],[377623.396,4264399.13],[377626.529,4264397.465],[377633.722,4264395.484],[377643.778,4264395.203],[377681.877,4264401.122],[377702.783,4264402.65],[377719.752,4264402.687],[377752.679,4264401.388],[377780.079,4264401.779],[377792.896,4264400.562],[377809.793,4264396.663],[377809.626,4264515.968],[377809.572,4264554.206],[377806.919,4264553.581],[377770.197,4264540.303],[377738.645,4264526.924]]]}},{"type":"Feature","properties":{"layer":"soil","delin_id":"ShC2-1","mu_sym":"ShC2","mu_name":"Sharpsburg silty clay loam, 5 to 9 percent slopes, moderately eroded","acres":88.6,"topsoil_in":7},"geometry":{"type":"Polygon","coordinates":[[[376198.685,4264083.0],[376200.0,4264083.0],[376210.924,4264078.93],[376221.249,4264076.8],[376235.034,4264075.949],[376249.07,4264076.481],[376260.112,4264077.892],[376270.332,4264080.168],[376305.793,4264092.096],[376316.108,4264093.835],[376324.775,4264094.181],[376335.565,4264093.318],[376345.801,4264091.264],[376375.768,4264081.309],[376387.48,4264078.377],

… (the rest is in the original file)
```

## Dolan\_Creek\_Soil\_Map.pdf

[Open the file](output/Dolan_Creek_Soil_Map.pdf) · PDF, 706 KB

```
SOIL MAP
Dolan Creek Solar Station, Cass County, Missouri
Section 22, T. 43 N., R. 32 W.   Order 1 soil survey   Scale 1:6,000 (1 in. = 500 ft)
0
500
1,000
1,500
2,000
feet
0
200
400
600
meters
N
Grid north, NAD83 UTM Zone 15N, meters.
True north is 0.9° east of grid north.
Grid ticks every 200 m. Contour interval 5 ft,
index 25 ft, NAVD88.
Section A-A', north to south at 377,075 E. Where the soils lie on the slope. Horizontal scale 1:6,000; vertical exaggeration 13 times. Rock is not drawn.
MAP UNIT LEGEND
Symbol
Map unit name
Acres
% of
site
Components, percent
Drainage class
Root-restricting layer
Topsoil to salvage, in.
Value (range)
How to know it, and what to watch
MkA
Macksburg silty clay loam, 0 to 2 percent
slopes
97.0
16.1
Macksburg 85
Sharpsburg 15
Somewhat poorly
None within 60 in.
16 (14 to 18)
Broad ridgetop in loess. Black surface, gray mottled
clayey subsoil.
ShB
Sharpsburg silty clay loam, 2 to 5 percent
slopes
70.1
11.6
Sharpsburg 90
Macksburg 10
Moderately well
None within 60 in.
15 (13 to 16)
Ridge shoulders and upper sides. Brown subsoil. Less
than a quarter of the original topsoil lost.
ShC2
Sharpsburg silty clay loam, 5 to 9 percent
slopes, moderately eroded
91.2
15.2
Sharpsburg, moderately eroded 90
Sharpsburg, severely eroded 5
Greenton 5
Moderately well
None within 60 in.
7 (6 to 8)
Side slopes in crop. Plow layer is what is left of
the topsoil, with subsoil clods mixed in. About half
the original 16 in. is gone. Two severely eroded
spots.
ShC3
Sharpsburg silty clay loam, 5 to 9 percent
slopes, severely eroded
11.8
2.0
Sharpsburg, severely eroded 90
Sharpsburg, moderately eroded 10
Moderately well
None within 60 in.
0
Light-toned areas on the April image. Plow layer is
subsoil. No topsoil left.
OkC
Oska silty clay loam, 5 to 9 percent slopes
41.8
6.9
Oska 85
Snead 10
Sharpsburg 5
Well
Hard limestone (lithic) at 26 to 37
in.
13 (10 to 14)
Bench above the limestone, in grass. Ledges crop
out.
SnOkD
Snead-Oska complex, 9 to 14 percent slopes
44.1
7.3
Snead 55
Oska 35
Greenton 10
Snead moderately well
Oska well
Snead: soft clay shale in place
(paralithic) at 25 to 32 in.
Oska: hard limestone (lithic) at 26
to 33 in.
12 (10 to 14)
Steep side slope in grass. Limestone and shale bands
20 to 40 ft wide, too narrow to map apart.
GrC
Greenton silty clay loam, 5 to 9 percent slopes
49.3
8.2
Greenton 85
Sampsel 15
Somewhat poorly
None within 60 in.
13 (12 to 15)
Lower side slope. Clay weathered from shale; digs
easily, no rock in place.
SaB
Sampsel silty clay loam, 2 to 5 percent slopes
44.7
7.4
Sampsel 90
Greenton 10
Poorly
None within 60 in.
15 (14 to 19)
Footslope in grass. Wet: water at 19 to 32 in. in
June 2026.
ZoA
Zook silty clay loam, 0 to 2 percent slopes
73.0
12.1
Zook 95
Kennebec 5
Poorly
None within 60 in.
28 (25 to 29)
Flood plain away from the creek. 28 in. is the full
dark layer; below the plow layer it is silty clay.
Water at 23 to 38 in. in June 2026.
ZoAw
Zook silt loam, 0 to 2 percent slopes, overwash
7.8
1.3
Zook, overwash 75
Nodaway-like soil, overwash over 20 in.
thick 25
Poorly
None within 60 in.
0
Fans at the mouths of two draws. 10 to 28 in. of
pale silt loam wash on top of the black Zook soil.
Topsoil value is 0 at the surface; the old topsoil
is buried.
KeA
Kennebec silt loam, 0 to 2 percent slopes
65.3
10.9
Kennebec 90
Zook, overwash 10
Moderately well
None within 60 in.
43 (41 to 45)
Higher ground along Dolan Creek. Easily worked. 43
in. is the full dark layer; lab carbon was run only
to 29 in.
UdC
Udorthents silty clay loam, 5 to 9 percent
slopes
4.1
0.7
Udorthents (mine spoil) 100
Varies
No bedrock to 60 in. Loose limestone
blocks and voids in the fill.
0
Backfilled 1983-84 coal test pit. Mixed shale,
limestone, coal bits. No topsoil was saved.
W
Water
1.5
0.3
Water 100
n/a
n/a
n/a
Stock pond, pool edge at spillway elevation.
Total
601.7
100.0
Symbols: first two letters, soil; capital letter, slope class (A 0-2, B 2-5, C 5-9, D 9-14 percent); number, erosion class when 2 or more (2, moderately eroded, 25 to 75 percent of the original topsoil lost; 3, severely eroded, more than 75
percent); small w, overwash. In SnOkD the first soil, Snead, is dominant. Component percentages come from boring and pit counts and are rounded to 5. Topsoil value is the median dark surface layer (A or Ap) of the named soils in 2026 borings and
pits; other soils in the unit can fall outside the range.
Topsoil to salvage by unit, inches
Scale 1:12,000. Value from the legend.
Spot symbols
Wet spot (seep)
FF-01, 110 by 85 ft; FF-02, 120 by 90 ft
Rock outcrop (limestone ledge)
FF-03, 210 by 12 ft; FF-04, 160 by 10 ft;
FF-11, 130 by 10 ft
Severely eroded spot
FF-07, 115 by 100 ft; FF-08, 100 by 95 ft. No
topsoil
Gully
FF-06, 390 ft long, 11 ft wide, 3 to 4 ft deep
Perennial water (small dug pond)
FF-05, 95 by 75 ft
Other: old brick foundation
FF-09, 70 by 45 ft, capped cistern
Spots are too small to outline; drawn at fixed size.
Sizes were taped or paced. Other = added for this map.
Other map symbols
Soil boundary (delineation line)
Site boundary
2026 auger boring
2026 backhoe pit
1981 boring, moved to NAD83
Section corner
Contour, 5 ft and 25 ft
Perennial stream
Intermittent draw
12-in. steel gas line
Road
Limits of use
1. No delineation or neck of one is less than 100 ft wide. Smaller areas of other soils are included and not shown.
2. SnOkD holds both hard limestone and soft shale. The map cannot say which is under a given point. West of 377,000 E, 6
of 9 borings in the unit hit limestone; east of it, 1 of 10 did.
3. Lines on crop ground follow a 2.5 m image and are the firmest. Lines in grass follow elevation, the EM survey and
borings and are less exact.
4. Auger borings stop at 60 in. The map says nothing about rock or water below that.
5. This is not a wetland, floodplain or geotechnical determination. The published county survey lists the Zook and
Kennebec soils here as occasionally flooded.
6. EM readings within 100 ft of the gas line were not used. Soil over the pipe trench is disturbed and is not mapped
separately.
Sources
Field: 150 hand auger borings, June 8 to 23, 2026; 6 backhoe pits, June 22 to 24, 2026; crew list of field features.
Laboratory: Tri-Rivers Soil Testing report 26-0713, July 8, 2026 (47 auger samples), and pit results in report 26-0714.
1981: 22 borings, Bittern Creek Coal Reserve, file 81-BC-114, and the 1984 pit closure memo. Coordinates moved from
NAD27 to NAD83 by the four section corners (16.75 m west, 210.02 m north). One boring (81-13) not used; the test pit
later removed that ground.
Other: EM survey, May 2026; 5 m elevation grid, NAVD88 ft; bare soil image, red band, April 22, 2026; project base
layers; published Cass County soil survey, 1:24,000.
Method: Soil Survey Manual (Handbook 18); Keys to Soil Taxonomy, 13th ed.; company standard ES-417, Rev. 4.
OSAGE PLAINS ENERGY
Land and Soil Resources, Kansas City, Missouri
DOLAN CREEK SOLAR STATION
Soil Map
Section 22, T. 43 N., R. 32 W., Cass County, Missouri   601.7 acres
Date
July 17, 2026
Scale
1:6,000 (1 in. = 500 ft), ANSI D
Coordinates
NAD83 UTM Zone 15N, meters (EPSG:26915)
Elevation
NAVD88, feet
Standard
ES-417, Rev. 4
Prepared by
Checked by
Approved by
Revision
0
Sheet
1 of 1
Not part of site
A
A'
376,200 E
376,200 E
376,400 E
376,400 E
376,600 E
376,600 E
376,800 E
376,800 E
377,000 E
377,000 E
377,200 E
377,200 E
377,400 E
377,400 E
377,600 E
377,600 E
377,800 E
377,800 E
4,263,400 N
4,263,400 N
4,263,600 N
4,263,600 N
4,263,800 N
4,263,800 N
4,264,000 N
4,264,000 N
4,264,200 N
4,264,200 N
4,264,400 N
4,264,400 N
4,264,600 N
4,264,600 N
4,264,800 N
4,264,800 N
4,265,000 N
4,265,000 N
0
1,000
2,000
3,000
4,000
5,000 ft
840
860
880
900
920
940
960
980
1000
Elevation, ft (NAVD88)
ZoA
KeA
ZoA
SaB
GrC
SnOkD
OkC
ShC3
ShC2
ShB
MkA
Dolan Creek
A
A'
```

## Dolan\_Creek\_Soil\_Workbook.xlsx

[Open the file](output/Dolan_Creek_Soil_Workbook.xlsx) · Excel workbook, 40 KB

**Sheet: Map unit legend**

| Map unit legend, Dolan Creek Solar Station |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Topsoil to salvage is the thickness of the dark surface layer (A or Ap) of the named soils in 2026 borings and pits: median and range. 1981 thicknesses are not used; the side slopes have lost topsoil since then. |   |   |   |   |   |   |   |   |   |   |   |
| Symbol | Map unit name | Acres | Percent of site | Components, percent of unit | Drainage class | Depth and kind of root-restricting layer | Topsoil to salvage, in. | Range low, in. | Range high, in. | Borings and pits behind the value | Note on the topsoil value |
| MkA | Macksburg silty clay loam, 0 to 2 percent slopes | 96.991 | 0.1612 | Macksburg 85<br>Sharpsburg 15 | Somewhat poorly | None within 60 in. | 16 | 14 | 18 | 15 | Full black surface layer. |
| ShB | Sharpsburg silty clay loam, 2 to 5 percent slopes | 70.077 | 0.1165 | Sharpsburg 90<br>Macksburg 10 | Moderately well | None within 60 in. | 15 | 13 | 16 | 13 | Full dark surface layer. Erosion class 1. |
| ShC2 | Sharpsburg silty clay loam, 5 to 9 percent slopes, moderately eroded | 91.2097 | 0.1516 | Sharpsburg, moderately eroded 90<br>Sharpsburg, severely eroded 5<br>Greenton 5 | Moderately well | None within 60 in. | 7 | 6 | 8 | 18 | What is left is the plow layer, with some subsoil mixed in. Below it is clayey subsoil. |
| ShC3 | Sharpsburg silty clay loam, 5 to 9 percent slopes, severely eroded | 11.7902 | 0.0196 | Sharpsburg, severely eroded 90<br>Sharpsburg, moderately eroded 10 | Moderately well | None within 60 in. | 0 | 0 | 0 | 7 | Plow layer is subsoil (lab organic carbon 0.74 percent at 26-135, against 1.86 to 2.07 in ShC2). One boring at the south edge, 26-136, has 9 in. left. |
| OkC | Oska silty clay loam, 5 to 9 percent slopes | 41.8006 | 0.0695 | Oska 85<br>Snead 10<br>Sharpsburg 5 | Well | Hard limestone (lithic) at 26 to 37 in. | 13 | 10 | 14 | 11 | Stop above the clayey red-brown subsoil. |
| SnOkD | Snead-Oska complex, 9 to 14 percent slopes | 44.0538 | 0.0732 | Snead 55<br>Oska 35<br>Greenton 10 | Snead moderately well<br>Oska well | Snead: soft clay shale in place (paralithic) at 25 to 32 in.<br>Oska: hard limestone (lithic) at 26 to 33 in. | 12 | 10 | 14 | 19 | Both soils have about the same thickness (Snead 10 to 13, Oska 11 to 14), so one depth works. |
| GrC | Greenton silty clay loam, 5 to 9 percent slopes | 49.3229 | 0.082 | Greenton 85<br>Sampsel 15 | Somewhat poorly | None within 60 in. | 13 | 12 | 15 | 12 | Two included Sampsel borings have 18 in. |
| SaB | Sampsel silty clay loam, 2 to 5 percent slopes | 44.6826 | 0.0743 | Sampsel 90<br>Greenton 10 | Poorly | None within 60 in. | 15 | 14 | 19 | 11 | Wet in June; plan for soft footing. |
| ZoA | Zook silty clay loam, 0 to 2 percent slopes | 72.9944 | 0.1213 | Zook 95<br>Kennebec 5 | Poorly | None within 60 in. | 28 | 25 | 29 | 13 | Full dark layer. Below 7 to 9 in. it is silty clay near 40 percent, sticky and hard to place. A shallower strip is a design choice. |
| ZoAw | Zook silt loam, 0 to 2 percent slopes, overwash | 7.8056 | 0.013 | Zook, overwash 75<br>Nodaway-like soil, overwash over 20 in. thick 25 | Poorly | None within 60 in. | 0 | 0 | 0 | 8 | 10 to 28 in. (median 14) of pale silt loam wash lies on top; lab organic carbon 0.34 to 0.37 percent below the plow layer. It is not topsoil. The old black topsoil under it is 16 to 20 in. thick. |
| KeA | Kennebec silt loam, 0 to 2 percent slopes | 65.3484 | 0.1086 | Kennebec 90<br>Zook, overwash 10 | Moderately well | None within 60 in. | 43 | 41 | 45 | 8 | Full dark layer. Lab organic carbon 1.5 to 1.7 percent to 29 in.; not tested below that. A shallower strip is a design choice. |
| UdC | Udorthents silty clay loam, 5 to 9 percent slopes | 4.0856 | 0.0068 | Udorthents (mine spoil) 100 | Varies | No bedrock to 60 in. Loose limestone blocks and voids in the fill. | 0 | 0 | 0 | 3 | 4 to 5 in. of thin sod over mixed spoil. The 1984 closure memo says no separate topsoil was kept. Keep it out of the stockpiles. |
| W | Water | 1.5043 | 0.0025 | Water 100 | n/a | n/a | n/a | n/a | n/a | 0 |   |
| Total |   | 601.666 | 1 |   |   |   |   |   |   |   |   |

**Sheet: Correlation**

| Correlation of borings and pits |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Coordinates are NAD83 UTM Zone 15N, meters, as plotted. 1981 coordinates were NAD27; they were moved 16.75 m west and 210.02 m north, and the recorded values are in the last two columns. Corrected clay adds 6 points to K. Rios feel estimates, 4 in silt loams (see Clay check). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Boring or pit | Source | Described by | Easting, m | Northing, m | Elevation as recorded, ft | Series or taxon assigned | Map unit | Fit to unit | Topsoil, in. | Depth to restricting layer, in. | Kind of restricting layer | Basis for the call | 1981 easting as recorded | 1981 northing as recorded |
| 26-001 | 2026 auger | K. Rios | 376216 | 4,264,970.90 | 990.2 | Macksburg | MkA | Named soil | 18 |   | None to 60 in. | Dark surface 18 in.; 10YR 3/2 upper B with depletions from 18 in., gray 2.5Y 5/2 below 23 in.; clay films; clay 39.9 percent (lab); silty to 60 in. (loess). |   |   |
| 26-002 | 2026 auger | K. Rios | 376374 | 4,264,898.40 | 986.8 | Macksburg | MkA | Named soil | 17 |   | None to 60 in. | Dark surface 17 in.; 10YR 3/2 upper B with depletions from 17 in., gray 2.5Y 4/2 below 23 in.; clay films; clay 37 percent by feel, about 43 after correction; silty to 60 in. (loess). |   |   |
| 26-003 | 2026 auger | K. Rios | 376533 | 4264964 | 988.7 | Sharpsburg | MkA | Included soil | 15 |   | None to 60 in. | Brown B (10YR 4/3, 10YR 4/4) with clay films, no depletions above 36 in.; clay 33 percent by feel, about 39 after correction; silty to 60 in. (loess). Dark surface 15 in. of an original 16 (pit P2): erosion class 1. |   |   |
| 26-004 | 2026 auger | K. Rios | 376690 | 4,264,835.30 | 988.3 | Macksburg | MkA | Named soil | 18 |   | None to 60 in. | Dark surface 18 in.; 10YR 3/2 upper B with depletions from 18 in., gray 2.5Y 4/2 below 22 in.; clay films; clay 34 percent by feel, about 40 after correction; silty to 60 in. (loess). |   |   |
| 26-005 | 2026 auger | K. Rios | 376845 | 4,264,961.40 | 989.8 | Macksburg | MkA | Named soil | 18 |   | None to 60 in. | Dark surface 18 in.; 10YR 3/2 upper B with depletions from 18 in., gray 2.5Y 4/2 below 22 in.; clay films; clay 35 percent by feel, about 41 after correction; silty to 60 in. (loess). |   |   |
| 26-006 | 2026 auger | K. Rios | 376962 | 4,264,753.60 | 982.2 | Sharpsburg | ShB | Named soil | 15 |   | None to 60 in. | Brown B (10YR 3/3, 10YR 4/4) with clay films, no depletions above 35 in.; clay 40.3 percent (lab); silty to 60 in. (loess). Dark surface 15 in. of an original 16 (pit P2): erosion class 1. |   |   |
| 26-007 | 2026 auger | K. Rios | 376849 | 4,264,743.60 | 981.9 | Sharpsburg | ShB | Named soil | 15 |   | None to 60 in. | Brown B (10YR 4/3, 10YR 4/4) with clay films, no depletions above 35 in.; clay 34 percent by feel, about 40 after correction; silty to 60 in. (loess). Dark surface 15 in. of an original 16 (pit P2): erosion class 1. |   |   |
| 26-008 | 2026 auger | K. Rios | 376813 | 4,264,779.10 | 985.2 | Macksburg | MkA | Named soil | 15 |   | None to 60 in. | Dark surface 15 in.; 10YR 3/2 upper B with depletions from 15 in., gray 2.5Y 4/2 below 23 in.; clay films; clay 42.6 percent (lab); silty to 60 in. (loess). |   |   |
| 26-009 | 2026 auger | K. Rios | 376721 | 4,264,676.70 | 984.4 | Macksburg | MkA | Named soil | 14 |   | None to 60 in. | Dark surface 14 in.; 10YR 4/2 upper B with depletions from 14 in., gray 2.5Y 5/2 below 24 in.; clay films; clay 34 percent by feel, about 40 after correction; silty to 60 in. (loess). |   |   |
| 26-010 | 2026 auger | K. Rios | 376576 | 4,264,659.90 | 972.3 | Sharpsburg | ShB | Named soil | 14 |   | None to 60 in. | Brown B (10YR 3/3, 10YR 4/3) with clay films, no depletions above 33 in.; clay 34 percent by feel, about 40 after correction; silty to 60 in. (loess). Dark surface 14 in. of an original 16 (pit P2): erosion class 1. |   |   |
| 26-011 | 2026 auger | K. Rios | 376530 | 4,264,759.90 | 980.4 | Sharpsburg | ShB | Named soil | 13 |   | None to 60 in. | Brown B (10YR 4/3, 10YR 4/4) with clay films, no depletions above 35 in.; clay 40.7 percent (lab); silty to 60 in. (loess). Dark surface 13 in. of an original 16 (pit P2): erosion class 1. |   |   |
| 26-012 | 2026 auger | K. Rios | 376456 | 4264669 | 960.5 | Sharpsburg, severely eroded (taxadjunct) | ShC2 | On a spot symbol | 0 |   | None to 60 in. | Brown B (10YR 4/4, 10YR 4/4) with clay films, no depletions above 37 in.; clay 33 percent by feel, about 39 after correction; silty to 60 in. (loess). Plow layer is 10YR 4/4, the color of the subsoil. No original topsoil left: erosion class 3. No mollic epipedon, so a taxadjunct. |   |   |
| 26-013 | 2026 auger | K. Rios | 376383 | 4,264,816.70 | 983 | Sharpsburg | ShB | Named soil | 14 |   | None to 60 in. | Brown B (10YR 3/3, 10YR 4/4) with clay films, no depletions above 34 in.; clay 33 percent by feel, about 39 after correction; silty to 60 in. (loess). Dark surface 14 in. of an original 16 (pit P2): erosion class 1. |   |   |
| 26-014 | 2026 auger | K. Rios | 376324 | 4,264,670.40 | 978.2 | Sharpsburg | ShB | Named soil | 15 |   | None to 60 in. | Brown B (10YR 3/3, 10YR 4/4) with clay films, no depletions above 33 in.; clay 34 percent by feel, about 40 after correction; silty to 60 in. (loess). Dark surface 15 in. of an original 16 (pit P2): erosion class 1. |   |   |
| 26-015 | 2026 auger | K. Rios | 376234 | 4,264,799.40 | 987.5 | Macksburg | MkA | Named soil | 15 |   | None to 60 in. | Dark surface 15 in.; 10YR 4/2 upper B with depletions from 15 in., gray 2.5Y 4/2 below 22 in.; clay films; clay 34 percent by feel, about 40 after correction; silty to 60 in. (loess). |   |   |
| 26-016 | 2026 auger | K. Rios | 376224 | 4,264,555.60 | 987.9 | Macksburg | MkA | Named soil | 18 |   | None to 60 in. | Dark surface 18 in.; 10YR 4/2 upper B with depletions from 18 in., gray 2.5Y 5/2 below 22 in.; clay films; clay 33 percent by feel, about 39 after correction; silty to 60 in. (loess). |   |   |
| 26-017 | 2026 auger | K. Rios | 376383 | 4,264,509.20 | 959 | Sharpsburg, moderately eroded | ShC2 | Named soil | 7 |   | None to 60 in. | Brown B (10YR 4/3, 10YR 4/3) with clay films, no depletions above 37 in.; clay 41.8 percent (lab); silty to 60 in. (loess). Only the 10YR 3/3 plow layer, 7 in., is left of an original 16: erosion class 2. |   |   |
| 26-018 | 2026 auger | K. Rios | 376550 | 4,264,564.20 | 956.5 | Sharpsburg, moderately eroded | ShC2 | Named soil | 6 |   | None to 60 in. | Brown B (10YR 4/3, 10YR 4/3) with clay films, no depletions above 36 in.; clay 35 percent by feel, about 41 after correction; silty to 60 in. (loess). Only the 10YR 3/2 plow layer, 6 in., is left of an original 16: erosion class 2. |   |   |
| 26-019 | 2026 auger | K. Rios | 376704 | 4,264,623.20 | 982.5 | Sharpsburg | ShB | Named soil | 13 |   | None to 60 in. | Brown B (10YR 3/3, 10YR 4/3) with clay films, no depletions above 35 in.; clay 33 percent by feel, about 39 after correction; silty to 60 in. (loess). Dark surface 13 in. of an original 16 (pit P2): erosion class 1. |   |   |
| 26-020 | 2026 auger | K. Rios | 376793 | 4264505 | 959.3 | Sharpsburg, moderately eroded | ShC2 | Named soil | 8 |   | None to 60 in. | Brown B (10YR 3/3, 10YR 4/4) with clay films, no depletions above 37 in.; clay 34 percent by feel, about 40 after correction; silty to 60 in. (loess). Only the 10YR 3/2 plow layer, 8 in., is left of an original 16: erosion class 2. |   |   |
| 26-021 | 2026 auger | K. Rios | 376915 | 4264607 | 967.5 | Sharpsburg | ShB | Named soil | 15 |   | None to 60 in. | Brown B (10YR 4/3, 10YR 4/3) with clay films, no depletions above 35 in.; clay 34 percent by feel, about 40 after correction; silty to 60 in. (loess). Dark surface 15 in. of an original 16 (pit P2): erosion class 1. |   |   |
| 26-022 | 2026 auger | K. Rios | 376981 | 4,264,273.80 | 939.8 | Sharpsburg, severely eroded (taxadjunct) | ShC3 | Named soil | 0 |   | None to 60 in. | Brown B (10YR 4/4, 10YR 4/4) with clay films, no depletions above 36 in.; clay 35 percent by feel, about 41 after correction; silty to 60 in. (loess). Plow layer is 10YR 4/4, the color of the subsoil. No original topsoil left: erosion class 3. No mollic epipedon, so a taxadjunct. |   |   |
| 26-023 | 2026 auger | K. Rios | 376921 | 4,264,406.40 | 958.1 | Sharpsburg, moderately eroded | ShC2 | Named soil | 8 |   | None to 60 in. | Brown B (10YR 4/3, 10YR 4/4) with clay films, no depletions above 33 in.; clay 33 percent by feel, about 39 after correction; silty to 60 in. (loess). Only the 10YR 3/3 plow layer, 8 in., is left of an original 16: erosion class 2. |   |   |
| 26-024 | 2026 auger | K. Rios | 376905 | 4,264,286.30 | 950.1 | Sharpsburg, severely eroded (taxadjunct) | ShC3 | Named soil | 0 |   | None to 60 in. | Brown B (10YR 4/4, 10YR 4/3) with clay films, no depletions above 34 in.; clay 34 percent by feel, about 40 after correction; silty to 60 in. (loess). Plow layer is 10YR 4/4, the color of the subsoil. No original topsoil left: erosion class 3. No mollic epipedon, so a taxadjunct. |   |   |
| 26-025 | 2026 auger | K. Rios | 376746 | 4,264,306.90 | 921.6 | Oska | OkC | Named soil | 14 | 26 | Hard limestone (lithic) | Reddish B (7.5YR 4/4) with clay films; clay 36 percent by feel, about 42 after correction; auger refusal on hard limestone at 26 in. |   |   |
| 26-026 | 2026 auger | K. Rios | 376621 | 4,264,293.50 | 913.2 | Oska | SnOkD | Named soil | 12 | 26 | Hard limestone (lithic) | Reddish B (7.5YR 4/4) with clay films; clay 38 percent by feel, about 44 after correction; auger refusal on hard limestone at 26 in. |   |   |
| 26-027 | 2026 auger | K. Rios | 376583 | 4,264,414.20 | 936.9 | Sharpsburg, moderately eroded | ShC2 | Named soil | 6 |   | None to 60 in. | Brown B (10YR 4/3, 10YR 4/4) with clay films, no depletions above 35 in.; clay 33 percent by feel, about 39 after correction; silty to 60 in. (loess). Only the 10YR 3/2 plow layer, 6 in., is left of an original 16: erosion class 2. |   |   |
| 26-028 | 2026 auger | K. Rios | 376536 | 4264390 | 926 | Sharpsburg, moderately eroded | OkC | Included soil | 9 |   | None to 60 in. | Brown B (10YR 3/3, 10YR 4/4) with clay films, no depletions above 34 in.; clay 33 percent by feel, about 39 after correction; silty to 60 in. (loess). Only the 10YR 3/2 plow layer, 9 in., is left of an original 16: erosion class 2. |   |   |
| 26-029 | 2026 auger | K. Rios | 376386 | 4,264,374.40 | 952.2 | Sharpsburg, moderately eroded | ShC2 | Named soil | 6 |   | None to 60 in. | Brown B (10YR 4/3, 10YR 4/4) with clay films, no depletions above 34 in.; clay 35 percent by feel, about 41 after correction; silty to 60 in. (loess). Only the 10YR 3/2 plow layer, 6 in., is left of an original 16: erosion class 2. |   |   |
| 26-030 | 2026 auger | K. Rios | 376314 | 4,264,256.40 | 964.8 | Udorthents | UdC | Named soil | 0 |   | None to 51 in., hole caved | Thin sod over mixed chunks of subsoil and shale, plates on edge, coal crumbs, voids, limestone block. Inside the 1983-84 test pit. |   |   |
| 26-031 | 2026 auger | K. Rios | 376221 | 4264424 | 981.7 | Macksburg | ShB | Included soil | 14 |   | None to 60 in. | Dark surface 14 in.; 10YR 4/2 upper B with depletions from 14 in., gray 2.5Y 5/2 below 24 in.; clay films; clay 32 percent by feel, about 38 after correction; silty to 60 in. (loess). |   |   |
| 26-032 | 2026 auger | K. Rios | 376219 | 4,264,275.60 | 971.3 | Sharpsburg | ShB | Named soil | 16 |   | None to 60 in. | Brown B (10YR 3/3, 10YR 4/4) with clay films, no depletions above 34 in.; clay 33 percent by feel, about 39 after correction; silty to 60 in. (loess). Dark surface 16 in. of an original 16 (pit P2): erosion class 1. |   |   |
| 26-033 | 2026 auger | K. Rios | 376240 | 4,264,131.90 | 944 | Sharpsburg, moderately eroded | ShC2 | Named soil | 6 |   | None to 60 in. | Brown B (10YR 4/3, 10YR 4/3) with clay films, no depletions above 35 in.; clay 34 percent by feel, about 40 after correction; silty to 60 in. (loess). Only the 10YR 3/2 plow layer, 6 in., is left of an original 16: erosion class 2. |   |   |
| 26-034 | 2026 auger | K. Rios | 376313 | 4,264,091.50 | 929.5 | Oska | OkC | Named soil | 14 | 34 | Hard limestone (lithic) | Reddish B (5YR 4/4) with clay films; clay 38 percent by feel, about 44 after correction; auger refusal on hard limestone at 34 in. |   |   |
| 26-035 | 2026 auger | K. Rios | 376324 | 4,264,165.50 | 946 | Udorthents | UdC | Named soil | 0 |   | None to 60 in. | Thin sod over mixed chunks of subsoil and shale, plates on edge, coal crumbs, voids, limestone block. Inside the 1983-84 test pit. |   |   |
| 26-036 | 2026 auger | K. Rios | 376384 | 4,264,206.30 | 955 | Udorthents | UdC | Named soil | 0 |   | None to 60 in. | Thin sod over mixed chunks of subsoil and shale, plates on edge, coal crumbs, voids, limestone block. Inside the 1983-84 test pit. |   |   |
| 26-037 | 2026 auger | K. Rios | 376406 | 4264113 | 939.3 | Sharpsburg, moderately eroded | ShC2 | Named soil | 7 |   | None to 60 in. | Brown B (10YR 4/3, 10YR 4/3) with clay films, no depletions above 34 in.; clay 33 percent by feel, about 39 after correction; silty to 60 in. (loess). Only the 10YR 3/2 plow layer, 7 in., is left of an original 16: erosion class 2. |   |   |
| 26-038 | 2026 auger | K. Rios | 376476 | 4,264,246.50 | 936.5 | Sharpsburg, severely eroded (taxadjunct) | ShC2 | On a spot symbol | 0 |   | None to 60 in. | Brown B (10YR 4/4, 10YR 4/4) with clay films, no depletions above 38 in.; clay 34 percent by feel, about 40 after correction; silty to 60 in. (loess). Plow layer is 10YR 4/4, the color of the subsoil. No original topsoil left: erosion class 3. No mollic epipedon, so a taxadjunct. |   |   |
| 26-039 | 2026 auger | K. Rios | 376539 | 4,264,164.60 | 926.5 | Oska | OkC | Named soil | 13 | 37 | Hard limestone (lithic) | Reddish B (7.5YR 4/4) with clay films; clay 39 percent by feel, about 45 after correction; auger refusal on hard limestone at 37 in. |   |   |
| 26-040 | 2026 auger | K. Rios | 376547 | 4,264,074.90 | 908.3 | Oska | SnOkD | Named soil | 13 | 28 | Hard limestone (lithic) | Reddish B (5YR 4/4) with clay films; clay 37 percent by feel, about 43 after correction; auger refusal on hard limestone at 28 in. |   |   |
| 26-041 | 2026 auger | K. Rios | 376610 | 4,264,201.40 | 898.2 | Snead | SnOkD | Named soil | 10 | 31 | Clay shale (paralithic) | Olive-brown B (2.5Y 4/3), pressure faces, no clay films; clay 43.3 percent (lab); bedded shale in place from 31 in. Auger went through it, but it stops roots (Cr). |   |   |
| 26-042 | 2026 auger | K. Rios | 376658 | 4,264,183.70 | 882.6 | Greenton | GrC | Named soil | 15 |   | None to 60 in. | Films and depletions from 15 in.; clay 39 percent by feel, about 45 after correction; loose shale bits turned every way, no bedding, so clay residuum and not rock in place to 60 in. |   |   |
| 26-043 | 2026 auger | K. Rios | 376732 | 4,264,180.40 | 903.9 | Greenton | SnOkD | Included soil | 12 |   | None to 60 in. | Films and depletions from 12 in.; clay 38 percent by feel, about 44 after correction; loose shale bits turned every way, no bedding, so clay residuum and not rock in place to 60 in. |   |   |
| 26-044 | 2026 auger | K. Rios | 376820 | 4,264,125.30 | 921.6 | Oska | OkC | Named soil | 11 | 29 | Hard limestone (lithic) | Reddish B (7.5YR 4/4) with clay films; clay 39 percent by feel, about 45 after correction; auger refusal on hard limestone at 29 in. |   |   |
| 26-045 | 2026 auger | K. Rios | 376852 | 4,264,246.60 | 942.9 | Sharpsburg, moderately eroded | ShC2 | Named soil | 7 |   | None to 60 in. | Brown B (10YR 3/3, 10YR 4/3) with clay films, no depletions above 34 in.; clay 33 percent by feel, about 39 after correction; silty to 60 in. (loess). Only the 10YR 3/2 plow layer, 7 in., is left of an original 16: erosion class 2. |   |   |
| 26-046 | 2026 auger | K. Rios | 376884 | 4,264,108.20 | 910.4 | Oska | SnOkD | Named soil | 12 | 27 | Hard limestone (lithic) | Reddish B (7.5YR 4/4) with clay films; clay 38 percent by feel, about 44 after correction; auger refusal on hard limestone at 27 in. |   |   |
| 26-047 | 2026 auger | K. Rios | 376931 | 4,264,199.90 | 927.5 | Oska | OkC | Named soil | 12 | 26 | Hard limestone (lithic) | Reddish B (7.5YR 4/4) with clay films; clay 43.5 percent (lab); auger refusal on hard limestone at 26 in. |   |   |
| 26-048 | 2026 auger | K. Rios | 376981 | 4,264,015.20 | 877.1 | Greenton | GrC | Named soil | 14 |   | None to 60 in. | Films and depletions from 14 in.; clay 39 percent by feel, about 45 after correction; loose shale bits turned every way, no bedding, so clay residuum and not rock in place to 60 in. |   |   |
| 26-049 | 2026 auger | K. Rios | 376840 | 4264005 | 879.9 | Greenton | GrC | Named soil | 13 |   | None to 60 in. | Films and depletions from 13 in.; clay 39 percent by feel, about 45 after correction; loose shale bits turned every way, no bedding, so clay residuum and not rock in place to 60 in. |   |   |
| 26-050 | 2026 auger | K. Rios | 376767 | 4,264,028.70 | 895.7 | Oska | SnOkD | Named soil | 11 | 29 | Hard limestone (lithic) | Reddish B (7.5YR 4/4) with clay films; clay 39 percent by feel, about 45 after correction; auger refusal on hard limestone at 29 in. |   |   |
| 26-051 | 2026 auger | K. Rios | 376666 | 4,263,900.90 | 860.5 | Sampsel | SaB | Named soil | 19 |   | None to 60 in. | 10YR 2/1 surface 19 in. over gray 10YR 3/1 B with clay films; clay 40 percent by feel, about 46 after correction; water at 24 in. |   |   |
| 26-052 | 2026 auger | K. Rios | 376629 | 4,263,999.30 | 868.8 | Greenton | GrC | Named soil | 13 |   | None to 60 in. | Films and depletions from 13 in.; clay 37 percent by feel, about 43 after correction; loose shale bits turned every way, no bedding, so clay residuum and not rock in place to 60 in. |   |   |
| 26-053 | 2026 auger | K. Rios | 376482 | 4,263,924.30 | 903.9 | Oska | SnOkD | Named soil | 13 | 33 | Hard limestone (lithic) | Reddish B (7.5YR 4/4) with clay films; clay 38 percent by feel, about 44 after correction; auger refusal on hard limestone at 33 in. |   |   |
| 26-054 | 2026 auger | K. Rios | 376451 | 4,264,048.90 | 926.5 | Oska | OkC | Named soil | 11 | 27 | Hard limestone (lithic) | Reddish B (7.5YR 4/4) with clay films; clay 38 percent by feel, about 44 after correction; auger refusal on hard limestone at 27 in. |   |   |
| 26-055 | 2026 auger | K. Rios | 376409 | 4,263,895.60 | 875.3 | Greenton | GrC | Named soil | 15 |   | None to 60 in. | Films and depletions from 15 in.; clay 38 percent by feel, about 44 after correction; loose shale bits turned every way, no bedding, so clay residuum and not rock in place to 60 in. |   |   |
| 26-056 | 2026 auger | K. Rios | 376328 | 4,264,001.90 | 906.5 | Oska | SnOkD | Named soil | 11 | 27 | Hard limestone (lithic) | Reddish B (5YR 4/4) with clay films; clay 39 percent by feel, about 45 after correction; auger refusal on hard limestone at 27 in. |   |   |
| 26-057 | 2026 auger | K. Rios | 376271 | 4,263,905.70 | 870.8 | Greenton | GrC | Named soil | 14 |   | None to 60 in. | Films and depletions from 14 in.; clay 37 percent by feel, about 43 after correction; loose shale bits turned every way, no bedding, so clay residuum and not rock in place to 60 in. |   |   |

… (122 more rows in the original file)

**Sheet: Delineations**

| Delineations |   |   |   |   |   |
|---|---|---|---|---|---|
| One row per polygon in the GeoJSON. The point lies inside the polygon. |   |   |   |   |   |
| Delineation | Symbol | Map unit name | Acres | Point easting, m | Point northing, m |
| MkA-1 | MkA | Macksburg silty clay loam, 0 to 2 percent slopes | 94.8321 | 377163 | 4,264,768.20 |
| MkA-2 | MkA | Macksburg silty clay loam, 0 to 2 percent slopes | 2.1589 | 377748 | 4,264,567.80 |
| ShB-1 | ShB | Sharpsburg silty clay loam, 2 to 5 percent slopes | 70.077 | 377482 | 4,264,535.30 |
| ShC2-1 | ShC2 | Sharpsburg silty clay loam, 5 to 9 percent slopes, moderately eroded | 88.6043 | 376903 | 4,264,387.70 |
| ShC2-2 | ShC2 | Sharpsburg silty clay loam, 5 to 9 percent slopes, moderately eroded | 2.6053 | 377676 | 4,264,090.70 |
| ShC3-1 | ShC3 | Sharpsburg silty clay loam, 5 to 9 percent slopes, severely eroded | 6.3342 | 377039 | 4,264,307.10 |
| ShC3-2 | ShC3 | Sharpsburg silty clay loam, 5 to 9 percent slopes, severely eroded | 5.456 | 377738 | 4,264,174.20 |
| OkC-1 | OkC | Oska silty clay loam, 5 to 9 percent slopes | 41.8006 | 377054 | 4264212 |
| SnOkD-1 | SnOkD | Snead-Oska complex, 9 to 14 percent slopes | 34.2973 | 377026 | 4,264,089.10 |
| SnOkD-2 | SnOkD | Snead-Oska complex, 9 to 14 percent slopes | 9.7565 | 377476 | 4,264,052.40 |
| GrC-1 | GrC | Greenton silty clay loam, 5 to 9 percent slopes | 49.3229 | 377003 | 4,263,983.80 |
| SaB-1 | SaB | Sampsel silty clay loam, 2 to 5 percent slopes | 44.6826 | 377438 | 4,263,821.10 |
| ZoA-1 | ZoA | Zook silty clay loam, 0 to 2 percent slopes | 26.5172 | 376627 | 4,263,477.30 |
| ZoA-2 | ZoA | Zook silty clay loam, 0 to 2 percent slopes | 14.6427 | 376990 | 4,263,739.20 |
| ZoA-3 | ZoA | Zook silty clay loam, 0 to 2 percent slopes | 12.5857 | 377586 | 4,263,461.20 |
| ZoA-4 | ZoA | Zook silty clay loam, 0 to 2 percent slopes | 10.6836 | 377590 | 4,263,693.50 |
| ZoA-5 | ZoA | Zook silty clay loam, 0 to 2 percent slopes | 8.5653 | 376438 | 4,263,699.40 |
| ZoAw-1 | ZoAw | Zook silt loam, 0 to 2 percent slopes, overwash | 5.164 | 377301 | 4263666 |
| ZoAw-2 | ZoAw | Zook silt loam, 0 to 2 percent slopes, overwash | 2.6416 | 376703 | 4263709 |
| KeA-1 | KeA | Kennebec silt loam, 0 to 2 percent slopes | 65.3484 | 377032 | 4,263,550.40 |
| UdC-1 | UdC | Udorthents silty clay loam, 5 to 9 percent slopes | 4.0856 | 376353 | 4,264,201.20 |
| W-1 | W | Water | 1.5043 | 377412 | 4264175 |

**Sheet: Spot symbols**

| Spot symbols |   |   |   |   |   |
|---|---|---|---|---|---|
| From the crew feature list. FF-10, the stock pond, is mapped as Water. FF-06 follows the draw in the base layers, moved 40 ft east to pass through the crew point. |   |   |   |   |   |
| Feature | Spot type | Description | Easting, m | Northing, m | In map unit |
| FF-01 | Wet spot | Wet spot, seep, 110 by 85 ft. Cattails and tractor ruts; water at 8 in. on June 11, 2026. | 376515 | 4264640 | ShC2 |
| FF-02 | Wet spot | Wet spot, seep, 120 by 90 ft. Sedges; always soft, per tenant. | 376885 | 4263995 | GrC |
| FF-03 | Rock outcrop | Rock outcrop, limestone ledge 210 ft long, 12 ft wide, 14 to 20 in. high, along the contour. | 376745 | 4264105 | SnOkD |
| FF-04 | Rock outcrop | Rock outcrop, limestone ledge 160 ft long, 10 ft wide, broken, some slabs moved. | 376750 | 4264130 | SnOkD |
| FF-05 | Perennial water | Small dug pond, 95 by 75 ft, holds water. | 377275 | 4264340 | ShC2 |
| FF-06 | Gully | Gully, 390 ft long, 11 ft wide, 3 to 4 ft deep, head still cutting; runs down the draw. | 376505 | 4264485 | ShC2 |
| FF-07 | Severely eroded spot | Severely eroded spot, 115 by 100 ft, light-colored knob. No topsoil (boring 26-012). | 376456 | 4264669 | ShC2 |
| FF-08 | Severely eroded spot | Severely eroded spot, 100 by 95 ft, light-colored knob, no stand. No topsoil (boring 26-038). | 376476 | 4,264,246.50 | ShC2 |
| FF-09 | Other: old foundation | Old brick foundation, 70 by 45 ft, capped cistern. | 376935 | 4264620 | ShB |
| FF-11 | Rock outcrop | Rock outcrop, limestone ledge 130 ft long, 10 ft wide, in fence line. | 377320 | 4264205 | OkC |

**Sheet: Clay check**

| Clay by feel against the laboratory |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Paired by boring and top depth; lab report 26-0713. K. Rios estimates on the west half run 4 to 9 points low, 6 on average. Taken as written they would make the west-half soils fine-silty (Sibley, Higginsville, Colo) and their surfaces silt loam. The lab puts them in the same soils as the east … |   |   |   |   |   |   |   |   |   |   |
| Boring | Described by | Horizon | Top, in. | Bottom, in. | Clay by feel, % | Clay, lab, % | Lab minus feel | Texture by feel | Texture, lab | Organic carbon, lab, % |
| 26-102 | D. Hernandez | Ap | 0 | 8 | 30 | 29.7 | -0.3 | sicl | silty clay loam | 2.22 |
| 26-102 | D. Hernandez | B | 22 | 35 | 43 | 42.7 | -0.3 | sic | silty clay | 0.44 |
| 26-107 | D. Hernandez | Ap | 0 | 7 | 30 | 29.1 | -0.9 | sicl | silty clay loam | 2.24 |
| 26-107 | D. Hernandez | B | 16 | 23 | 38 | 37.7 | -0.3 | sicl | silty clay loam | 0.66 |
| 26-107 | D. Hernandez | B | 23 | 36 | 40 | 41.6 | 1.6 | sic | silty clay | 0.64 |
| 26-113 | D. Hernandez | Ap | 0 | 7 | 32 | 31.7 | -0.3 | sicl | silty clay loam | 1.86 |
| 26-113 | D. Hernandez | B | 14 | 37 | 43 | 40.2 | -2.8 | sic | silty clay | 0.7 |
| 26-119 | D. Hernandez | A | 0 | 14 | 30 | 30.6 | 0.6 | sicl | silty clay loam | 1.98 |
| 26-119 | D. Hernandez | B | 21 | 28 | 47 | 46.5 | -0.5 | sic | silty clay | 0.53 |
| 26-132 | D. Hernandez | B | 12 | 21 | 43 | 42 | -1 | sic | silty clay | 0.49 |
| 26-132 | D. Hernandez | B | 21 | 36 | 45 | 45.1 | 0.1 | sic | silty clay | 0.51 |
| 26-135 | D. Hernandez | Ap | 0 | 6 | 40 | 38.9 | -1.1 | sic | silty clay loam | 0.74 |
| 26-135 | D. Hernandez | B | 6 | 15 | 40 | 39.7 | -0.3 | sic | silty clay loam | 0.32 |
| 26-135 | D. Hernandez | B | 15 | 37 | 39 | 40.9 | 1.9 | sicl | silty clay | 0.42 |
| 26-150 | D. Hernandez | A | 0 | 10 | 38 | 37.6 | -0.4 | sicl | silty clay loam | 2.03 |
| 26-150 | D. Hernandez | B | 20 | 31 | 42 | 42.8 | 0.8 | sic | silty clay | 0.67 |
| 26-155 | D. Hernandez | Ap | 0 | 9 | 24 | 23.7 | -0.3 | sil | silt loam | 1.52 |
| 26-155 | D. Hernandez | A | 9 | 28 | 25 | 23.3 | -1.7 | sil | silt loam | 1.63 |
| 26-159 | D. Hernandez | B | 14 | 22 | 44 | 44.7 | 0.7 | sic | silty clay | 0.59 |
| 26-165 | D. Hernandez | C | 6 | 10 | 22 | 22.4 | 0.4 | sil | silt loam | 0.37 |
| 26-168 | D. Hernandez | Ap | 0 | 9 | 37 | 39 | 2 | sicl | silty clay loam | 2.19 |
| 26-168 | D. Hernandez | A | 9 | 27 | 41 | 40.4 | -0.6 | sic | silty clay | 2.26 |
| 26-168 | D. Hernandez | B | 27 | 41 | 42 | 41 | -1 | sic | silty clay | 0.36 |
| 26-001 | K. Rios | Ap | 0 | 9 | 25 | 30.3 | 5.3 | sil | silty clay loam | 2.28 |
| 26-001 | K. Rios | B | 18 | 23 | 31 | 39.4 | 8.4 | sicl | silty clay loam | 0.38 |
| 26-001 | K. Rios | B | 23 | 34 | 34 | 39.9 | 5.9 | sicl | silty clay loam | 0.41 |
| 26-006 | K. Rios | B | 15 | 24 | 31 | 37.4 | 6.4 | sicl | silty clay loam | 0.41 |
| 26-006 | K. Rios | B | 24 | 35 | 34 | 40.3 | 6.3 | sicl | silty clay | 0.44 |
| 26-008 | K. Rios | B | 23 | 35 | 34 | 42.6 | 8.6 | sicl | silty clay | 0.43 |
| 26-011 | K. Rios | A | 7 | 13 | 25 | 29.7 | 4.7 | sil | silty clay loam | 1.79 |
| 26-011 | K. Rios | B | 20 | 35 | 34 | 40.7 | 6.7 | sicl | silty clay | 0.65 |
| 26-017 | K. Rios | Ap | 0 | 7 | 28 | 33.4 | 5.4 | sicl | silty clay loam | 2.07 |
| 26-017 | K. Rios | B | 7 | 14 | 33 | 38.8 | 5.8 | sicl | silty clay loam | 0.4 |
| 26-017 | K. Rios | B | 14 | 37 | 34 | 41.8 | 7.8 | sicl | silty clay | 0.45 |
| 26-041 | K. Rios | A | 0 | 10 | 32 | 37.7 | 5.7 | sicl | silty clay loam | 1.74 |
| 26-041 | K. Rios | B | 20 | 31 | 35 | 43.3 | 8.3 | sicl | silty clay | 0.42 |
| 26-047 | K. Rios | A | 0 | 12 | 24 | 29.9 | 5.9 | sil | silty clay loam | 2.21 |
| 26-047 | K. Rios | B | 12 | 20 | 37 | 43.5 | 6.5 | sicl | silty clay | 0.59 |
| 26-060 | K. Rios | A | 0 | 19 | 30 | 36 | 6 | sicl | silty clay loam | 1.88 |
| 26-060 | K. Rios | B | 19 | 29 | 37 | 43.8 | 6.8 | sicl | silty clay | 0.26 |
| 26-063 | K. Rios | B | 13 | 22 | 35 | 40.5 | 5.5 | sicl | silty clay | 0.26 |
| 26-063 | K. Rios | B | 22 | 35 | 38 | 46.9 | 8.9 | sicl | silty clay | 0.58 |
| 26-067 | K. Rios | C | 6 | 14 | 19 | 23.9 | 4.9 | sil | silt loam | 0.34 |
| 26-071 | K. Rios | A | 9 | 29 | 21 | 25.1 | 4.1 | sil | silt loam | 1.7 |
| 26-077 | K. Rios | Ap | 0 | 7 | 31 | 36.8 | 5.8 | sicl | silty clay loam | 1.81 |
| 26-077 | K. Rios | A | 7 | 29 | 34 | 41 | 7 | sicl | silty clay | 1.5 |
| 26-077 | K. Rios | B | 29 | 45 | 34 | 40.6 | 6.6 | sicl | silty clay | 0.53 |
| Mean | D. Hernandez | pairs: | 23 |   |   |   | -0.1609 |   |   |   |
| Mean | K. Rios | pairs: | 24 |   |   |   | 6.3875 |   |   |   |

**Sheet: Decisions**

| How the open calls were made |   |
|---|---|
| Subject | What was done and why |
| 1981 coordinates | Section corners in the 1981 report sit 16.1 to 17.1 m east and 209.4 to 210.4 m south of the same corners in the base layers: NAD27 against NAD83. Borings and test pit corners moved by the mean. After the move, recorded elevations match the grid within 0.5 ft on average (standard deviation 1.5 ft); … |
| 1981 topsoil | Not used. In 1981 the borings now in ShC2 and ShC3 had 10 to 13 in. of topsoil. The same ground now has 6 to 8 in., or none. |
| Clay by feel, west half | Corrected by the lab; see Clay check. |
| Erosion classes | Original topsoil set at 16 in. from pit P2, never plowed. Class 1, less than 25 percent lost; class 2, 25 to 75 percent; class 3, more than 75 percent. Applied to the cropped loess side slopes only. |
| Class 3 areas | Drawn from the light tones on the April 22, 2026 image and confirmed by 7 borings. Two more light knobs are too small to outline and are spot symbols. |
| Snead with Oska | Trench P3 shows bands 21 to 41 ft wide. ES-417 sets a 100 ft minimum, so the side slope is a complex. Snead is first: 10 of 17 borings on the two soils, and 76 of 120 ft of the trench. |
| Oska on the bench | Mapped apart from the complex. On the bench 11 of 13 borings in 2026 hit limestone, and EM readings there are low and even. |
| Complex slope class | The unit runs from 5 to 20 percent: about half is D, a quarter C and a quarter E. Named for the middle; splitting it would put the sheet over 12 units. |
| Zook, not Colo | Lab clay in the dark layers is 40.4 to 41.0 percent. Colo is fine-silty. |
| Overwash | Six of eight borings on the fans have under 20 in. of wash, which keeps Zook as the named soil with an overwash phase. |
| Test pit | Outline from the 1984 memo after the same coordinate shift. It matches breaks in the elevation grid within about 15 ft, a block of high EM readings, and three borings in mixed spoil. |
| Contacts in grass | Crop image cannot be used there. Lines follow elevation where borings and EM change together: about 931 ft (loess to limestone bench), 917 ft (bench to complex), 886 ft (complex to Greenton) and 863 ft (Greenton to Sampsel). |
| Contacts on crop ground | MkA to ShB at 2 percent slope; ShB to ShC2 where slope passes 5 percent and the image lightens; Zook, Kennebec and overwash from image tone, checked with borings and EM. |
| EM near the gas line | Readings within 100 ft of the steel pipe were dropped. They follow the pipe and not the soil. |
| Zook strip at the south boundary | Between the KeA bend and the boundary, near 377,280 E, the Zook strip is 75 to 100 ft wide. It is under the 100 ft minimum and is included in KeA. |
| Surface texture and flooding | Textures are from the lab. The county survey lists the flood plain soils as occasionally flooded; our crew made no flood observations, so it is not in the unit names. |
