# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-01-09\_Brown\_restoration\_approach.eml

[Open the file](inputs/2026-01-09_Brown_restoration_approach.eml) · email, 2 KB

```
From: Roger Brown <roger.brown@susquehannalinecon.com>
To: Mary Cooper <mary.cooper@pennatlanticrail.com>
Cc: Jeanette Fernandez <jeanette.fernandez@pennatlanticrail.com>, Steven Jordan <steven.jordan@pennatlanticrail.com>
Date: Fri, 09 Jan 2026 14:47:00 -0500
Subject: Line 7 restoration, how we would like to run it

Mary,

Following up on yesterday. This is how we'd like to run the cleanup. It's the same way we closed out the last three jobs and it goes quick. Tell me what you want different and we'll price it.

1. Topsoil. I added up the piles: 15,100 yd loose, call it 12,800 placed. Added up what got stripped off the units: about 12,800. So we're even. We'd blend it as we go and spread every unit back to its strip depth, working from the east end.

2. Seed. One mix for the whole line so nobody grabs the wrong bag:
   Kentucky 31 tall fescue, 60 lb/ac
   Perennial ryegrass, treated, 20 lb/ac
   Birdsfoot trefoil, 8 lb/ac
   Crownvetch, 10 lb/ac on anything over 15%
   10-20-20 at 800 lb/ac, pelletized lime at 2 ton/ac
   Hydromulch with the biosolids compost blend, 2,000 lb/ac
   Temporary rye holds in most places. Hungry Hill it won't take, so we'd go double fertilizer there and cap it with 6 inches of the good stuff.

3. Ripping. Two D6s with 22 inch shanks. All the farm ground and the horse pasture and the field next to the spring, end to end, as soon as the frost is out in March.

4. Bridge at X-3. The permit says April 30, so we'd hit the island first and have the bridge out by April 24.

5. Plantings. Per Table 3 of the permit, all crossings in the last week of April while the bridge is in. The little swampy piece by the spring too. We'd lay a few mats back down to fix those ruts with a mini excavator and some of that muck from SP-7, then plant the shrubs.

6. Spray. One broadcast pass, glyphosate plus triclopyr, whole ROW about two weeks ahead of seed. Then Steve's program takes it from there.

7. Old tower pads. Some of them are bald. Lab didn't flag much besides a few leads, so same seed, heavier fertilizer, and come back if they don't take.

I need a plan we can build from by the end of the month so I can hold the crews.

Roger Brown
General Superintendent
Susquehanna Line Constructors
```

## ET-VM-204\_rev6\_vegetation\_standard.pdf

[Open the file](inputs/ET-VM-204_rev6_vegetation_standard.pdf) · PDF, 4 KB

```
ET-VM-204 Rev 6 | Controlled copy when viewed on the Electric Traction document server
Page 1
ET-VM-204 Vegetation on Transmission Rights-of-Way
Electric Traction, Penn-Atlantic Rail Corporation. Revision 6, effective March 3, 2025. Owner: Steven Jordan,
Vegetation Management. Applies to all 138 kV, 25 Hz transmission lines off the railroad.
1. Purpose
This standard keeps vegetation clear of conductors, keeps structures reachable, and lets low-growing plant cover hold
the ground in between. It covers planted and volunteer vegetation.
2. Right-of-way
Standard width is 100 ft. Conductor blowout reaches to within 12 ft of the ROW edge at midspan, so the height limits in
section 3 apply across the full width.
3. Height limits
3.1 Vegetation that is planted or allowed to stay shall not, at mature height, come within 15 ft of the lowest conductor
under any rated operating condition, emergency rating included, over the service life of the conductor.
3.2 The height limit for a site is set by the tightest point in it. Round down to the whole foot.
3.3 Where references give a range for mature height, use the upper end of the typical range for the region, not record
trees.
3.4 Off the ROW there is no height limit, but any tree that could strike a conductor if it fell is assessed at each patrol and
removed if dead, dying or leaning.
4. Structures and access
4.1 No woody planting within 25 ft of a structure.
4.2 Keep a 12 ft wide path to each structure, graded or grassed, free of woody plants. The path does not need to cross
streams or wetlands where the structure is reached from the other side.
4.3 Anyone digging or ripping deeper than 12 in. on the ROW places a One Call ticket and checks the structure data for
buried company facilities first.
5. Maintenance program
5.1 Default program: patrol every spring and fall, selective treatment of tall-growing species on a four-year cycle by
low-volume foliar or basal herbicide, mowing only where treatment is not practical.
5.2 Broadcast herbicide needs written approval from the Vegetation Management owner.
5.3 A site plan approved by Environmental Planning overrides 5.1 for the units it names. The plan states the method,
the season and who decides on exceptions. Without a site plan, crews follow 5.1.
6. Seed and cover
6.1 The preferred cover is a stable community of native grasses, forbs and low shrubs that resists tree seedlings. Lawn
and farm units go back to the owner’s use.
6.2 Plants on the state noxious weed list or the state invasive plant list are not planted.
Rev
Date
Change
4
2016-05-10
Width of access path reduced from 16 ft
5
2021-02-18
Section 6 added
6
2025-03-03
3.1 reworded after Line 4 outage. Emergency rating now named.
```

## L7\_corridor\_base.geojson

[Open the file](inputs/L7_corridor_base.geojson) · map data, 26 KB

```
{
"type": "FeatureCollection",
"name": "Line7_restoration_base",
"crs": {
"type": "name",
"properties": {
"name": "urn:ogc:def:crs:EPSG::2272"
}
},
"features": [
{
"type": "Feature",
"properties": {
"layer": "centerline",
"name": "Line 7 138 kV"
},
"geometry": {
"type": "LineString",
"coordinates": [
[
2478300.0,
246900.0
],
[
2482486.5,
247789.9
],
[
2486335.3,
247385.3
],
[
2491109.0,
247887.1
],
[
2495761.9,
246982.6
],
[
2498470.2,
247077.2
]
]
}
},
{
"type": "Feature",
"properties": {
"layer": "restoration_unit",
"id": "RU-01",
"from_sta": 0,
"to_sta": 700,
"parcel": "P-01"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
2478310.4,
246851.1
],
[
2478995.1,
246996.6
],
[
2478974.3,
247094.4
],
[
2478289.6,
246948.9
],
[
2478310.4,
246851.1
]
]
]
}
},
{
"type": "Feature",
"properties": {
"layer": "restoration_unit",
"id": "RU-02",
"from_sta": 700,
"to_sta": 1900,
"parcel": "P-02"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
2478995.1,
246996.6
],
[
2480168.9,
247246.1
],
[
2480148.1,
247343.9
],
[
2478974.3,
247094.4
],
[
2478995.1,
246996.6
]
]
]
}
},
{
"type": "Feature",
"properties": {
"layer": "restoration_unit",
"id": "RU-03",
"from_sta": 1900,
"to_sta": 2700,
"parcel": "P-02"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
2480168.9,
247246.1
],
[
2480951.4,
247412.5
],
[
2480930.6,
247510.3
],
[
2480148.1,
247343.9
],
[
2480168.9,
247246.1
]
]
]
}
},
{
"type": "Feature",
"properties": {
"layer": "restoration_unit",
"id": "RU-04",
"from_sta": 2700,
"to_sta": 3150,
"parcel": "P-03"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
2480951.4,
247412.5
],
[
2481391.6,
247506.0
],
[
2481370.8,
247603.8
],
[
2480930.6,
247510.3
],
[
2480951.4,
247412.5
]
]
]
}
},
{
"type": "Feature",
"properties": {
"layer": "restoration_unit",
"id": "RU-05",
"from_sta": 3150,
"to_sta": 3600,
"parcel": "P-03"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
2481391.6,
247506.0
],
[
2481831.7,
247599.6
],
[
2481810.9,
247697.4
],
[
2481370.8,
247603.8
],
[
2481391.6,
247506.0
]
]
]
}
},
{
"type": "Feature",
"properties": {
"layer": "restoration_unit",
"id": "RU-06",
"from_sta": 3600,
"to_sta": 4900,
"parcel": "P-03"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
2481831.7,
247599.6
],
[
2482489.1,
247739.3
],
[
2483097.8,
247675.3
],
[
2483108.3,
247774.8
],
[
2482483.8,
247840.4
],
[
2481810.9,
247697.4
],
[
2481831.7,
247599.6
]
]
]
}
},
{
"type": "Feature",
"properties": {
"layer": "restoration_unit",
"id": "RU-07",
"from_sta": 4900,
"to_sta": 6300,
"parcel": "P-04"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
2483097.8,
247675.3
],
[
2484490.2,
247529.0
],
[
2484500.6,
247628.4
],
[
2483108.3,
247774.8
],
[
2483097.8,
247675.3
]
]
]
}
},
{
"type": "Feature",
"properties": {
"layer": "restoration_unit",
"id": "RU-08",
"from_sta": 6300,
"to_sta": 7000,
"parcel": "P-05"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
2484490.2,
247529.0
],
[
2485186.3,
247455.8
],
[
2485196.8,
247555.3
],
[
2484500.6,
247628.4
],
[
2484490.2,
247529.0
]
]
]
}
},
{
"type": "Feature",
"properties": {
"layer": "restoration_unit",
"id": "RU-09",
"from_sta": 7000,
"to_sta": 7900,
"parcel": "P-06"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
2485186.3,
247455.8
],
[
2486081.4,
247361.7
],
[
2486091.9,
247461.2
],
[
2485196.8,
247555.3
],
[
2485186.3,
247455.8
]
]
]
}
},
{
"type": "Feature",
"properties": {
"layer": "restoration_unit",
"id": "RU-10",
"from_sta": 7900,
"to_sta": 8500,
"parcel": "P-06"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
2486081.4,
247361.7
],
[
2486335.3,
247335.1
],
[
2486688.6,
247372.2
],
[
2486678.1,
247471.6
],
[
2486335.3,
247435.6
],
[
2486091.9,
247461.2
],
[
2486081.4,
247361.7
]
]
]
}
},
{
"type": "Feature",
"properties": {
"layer": "restoration_unit",
"id": "RU-11",
"from_sta": 8500,
"to_sta": 9000,
"parcel": "P-07"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
2486688.6,
247372.2
],
[
2487185.8,
247424.5
],
[
2487175.4,
247523.9
],
[
2486678.1,
247471.6
],
[
2486688.6,
247372.2
]
]
]
}
},
{
"type": "Feature",
"properties": {
"layer": "restoration_unit",
"id": "RU-12",
"from_sta": 9000,
"to_sta": 9600,
"parcel": "P-07"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
2487185.8,
247424.5
],
[
2487782.6,
247487.2
],
[
2487772.1,
247586.6
],
[
2487175.4,
247523.9
],
[
2487185.8,
247424.5
]
]
]
}
},
{
"type": "Feature",
"properties": {
"layer": "restoration_unit",
"id": "RU-13",
"from_sta": 9600,
"to_sta": 10900,
"parcel": "P-08"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
2487782.6,
247487.2
],
[
2489075.4,
247623.1
],
[
2489065.0,
247722.5
],
[
2487772.1,
247586.6
],
[
2487782.6,
247487.2
]
]
]
}
},
{
"type": "Feature",
"properties": {
"layer": "restoration_unit",
"id": "RU-14",
"from_sta": 10900,
"to_sta": 12300,
"parcel": "P-08"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
2489075.4,
247623.1
],
[
2490467.8,
247769.4
],
[
2490457.3,
247868.9
],
[
2489065.0,
247722.5
],
[
2489075.4,
247623.1
]
]
]
}
},
{
"type": "Feature",
"properties": {
"layer": "restoration_unit",
"id": "RU-15",
"from_sta": 12300,
"to_sta": 12900,
"parcel": "P-08"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
2490467.8,
247769.4
],
[
2491064.5,
247832.1
],
[
2491054.0,
247931.6
],
[
2490457.3,
247868.9
],
[
2490467.8,
247769.4
]
]
]
}
},
{
"type": "Feature",
"properties": {
"layer": "restoration_unit",
"id": "RU-16",
"from_sta": 12900,
"to_sta": 13300,
"parcel": "P-09"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
2491064.5,
247832.1
],
[
2491106.8,
247836.6
],
[
2491443.0,
247771.2
],
[
2491462.1,
247869.4
],
[
2491111.2,
247937.6
],
[
2491054.0,
247931.6
],
[
2491064.5,
247832.1
]
]
]
}
},
{
"type": "Feature",
"properties": {
"layer": "restoration_unit",
"id": "RU-17",
"from_sta": 13300,
"to_sta": 13700,
"parcel": "P-10"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
2491443.0,
247771.2
],
[
2491835.7,
247694.9
],
[
2491854.7,
247793.0
],
[
2491462.1,
247869.4
],
[
2491443.0,
247771.2
]
]
]
}
},
{
"type": "Feature",
"properties": {
"layer": "restoration_unit",
"id": "RU-18",
"from_sta": 13700,
"to_sta": 15000,
"parcel": "P-10"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
2491835.7,
247694.9
],
[
2493111.8,
247446.8
],
[
2493130.9,
247545.0
],
[
2491854.7,
247793.0
],
[
2491835.7,
247694.9
]
]
]
}
},
{
"type": "Feature",
"properties": {
"layer": "restoration_unit",
"id": "RU-19",
"from_sta": 15000,
"to_sta": 16400,
"parcel": "P-11"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
2493111.8,
247446.8
],
[
2494486.0,
247179.7
],
[
2494505.1,
247277.9
],
[
2493130.9,
247545.0
],
[
2493111.8,
247446.8
]
]
]
}
},
{
"type": "Feature",
"properties": {
"layer": "restoration_unit",
"id": "RU-20",
"from_sta": 16400,
"to_sta": 17000,
"parcel": "P-11"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
2494486.0,
247179.7
],
[
2495075.0,
247065.2
],
[
2495094.1,
247163.4
],
[
2494505.1,
247277.9
],
[
2494486.0,
247179.7
]
]
]
}
},
{
"type": "Feature",
"properties": {
"layer": "restoration_unit",
"id": "RU-21",
"from_sta": 17000,
"to_sta": 17350,
"parcel": "P-13"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
2495075.0,
247065.2
],
[
2495418.6,
246998.4
],
[
2495437.7,
247096.6
],
[
2495094.1,
247163.4
],
[
2495075.0,
247065.2
]
]
]
}
},
{
"type": "Feature",
"properties": {
"layer": "restoration_unit",
"id": "RU-22",
"from_sta": 17350,
"to_sta": 17750,
"parcel": "P-13"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
2495418.6,
246998.4
],
[
2495757.9,
246932.5
],
[
2495823.6,
246934.8
],
[
2495820.1,
247034.7
],
[
2495765.8,
247032.8
],
[
2495437.7,
247096.6
],
[
2495418.6,
246998.4
]
]
]
}
},
{
"type": "Feature",
"properties": {
"layer": "restoration_unit",
"id": "RU-23",
"from_sta": 17750,
"to_sta": 18800,
"parcel": "P-12"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
2495823.6,
246934.8
],
[
2496873.0,
246971.4
],
[
2496869.5,
247071.3
],
[
2495820.1,
247034.7
],
[
2495823.6,
246934.8
]
]
]
}
},
{
"type": "Feature",
"properties": {
"layer": "restoration_unit",
"id": "RU-24",
"from_sta": 18800,
"to_sta": 19700,
"parcel": "P-13"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
2496873.0,
246971.4
],
[
2497772.4,
247002.8
],
[
2497768.9,
247102.8
],
[
2496869.5,
247071.3
],
[
2496873.0,
246971.4
]
]
]
}
},
{
"type": "Feature",
"properties": {
"layer": "restoration_unit",
"id": "RU-25",
"from_sta": 19700,
"to_sta": 20100,
"parcel": "P-13"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
2497772.4,
247002.8
],
[
2498172.2,
247016.8
],
[
2498168.7,
247116.7
],
[
2497768.9,
247102.8
],
[
2497772.4,
247002.8
]
]
]
}
},
{
"type": "Feature",
"properties": {
"layer": "restoration_unit",
"id": "RU-26",
"from_sta": 20100,
"to_sta": 20400,
"parcel": "P-01"
},
"geometry": {
"type": "Polygon",
"coordinates": [
[
[
2498172.2,
247016.8
],
[
2498472.0,
247027.2
],
[
2498468.5,
247127.2
],
[
2498168.7,
247116.7
],
[
2498172.2,
247016.8
]
]
]
}
},
{
"type": "Feature",
"properties": {
"layer": "structure",
"id": 101,
"sta": 0
},
"geometry": {
"type": "Point",
"coordinates": [
2478300.0,
246900.0
]
}
},
{
"type": "Feature",
"properties": {
"layer": "structure",
"id": 102,
"sta": 720
},
"geometry": {
"type": "Point",
"coordinates": [
2479004.3,
247049.7
]
}
},
{
"type": "Feature",
"properties": {
"layer": "structure",
"id": 103,
"sta": 1400
},
"geometry": {
"type": "Point",
"coordinates": [
2479669.4,
247191.1
]
}
},
{
"type": "Feature",
"properties": {
"layer": "structure",
"id": 104,
"sta": 2060
},
"geometry": {
"type": "Point",
"coordinates": [
2480315.0,
247328.3
]
}
},
{
"type": "Feature",
"properties": {
"layer": "structure",
"id": 105,
"sta": 2700
},
"geometry": {
"type": "Point",
"coordinates": [
2480941.0,
247461.4
]
}
},
{
"type": "Feature",
"properties": {
"layer": "structure",
"id": 106,
"sta": 3600
},
"geometry": {
"type": "Point",
"coordinates": [
2481821.3,
247648.5
]
}
},
{
"type": "Feature",
"properties": {
"layer": "structure",
"id": 107,
"sta": 4280
},
"geometry": {
"type": "Point",
"coordinates": [
2482486.5,
247789.9
]
}
},
{
"type": "Feature",
"properties": {
"layer": "structure",
"id": 108,
"sta": 4920
},
"geometry": {
"type": "Point",
"coordinates": [
2483123.0,
247723.0
]
}
},
{
"type": "Feature",
"properties": {
"layer": "structure",
"id": 109,
"sta": 5620
},
"geometry": {
"type": "Point",
"coordinates": [
2483819.1,
247649.8
]
}
},
{
"type": "Feature",
"properties": {
"layer": "structure",
"id": 110,
"sta": 6300
},
"geometry": {
"type": "Point",
"coordinates": [
2484495.4,
247578.7
]
}
},
{
"type": "Feature",
"properties": {
"layer": "structure",
"id": 111,
"sta": 6980
},
"geometry": {
"type": "Point",
"coordinates": [
2485171.7,
247507.6
]
}
},
{
"type": "Feature",
"properties": {
"layer": "structure",
"id": 112,
"sta": 7640
},
"geometry": {
"type": "Point",
"coordinates": [
2485828.1,
247438.6
]
}
},
{
"type": "Feature",
"properties": {
"layer": "structure",
"id": 113,
"sta": 8150
},
"geometry": {
"type": "Point",
"coordinates": [
2486335.3,
247385.3
]
}
},
{
"type": "Feature",
"properties": {
"layer": "structure",
"id": 114,
"sta": 9010
},
"geometry": {
"type": "Point",
"coordinates": [
2487190.6,
247475.2
]
}
},
{
"type": "Feature",
"properties": {
"layer": "structure",
"id": 115,
"sta": 9690
},
"geometry": {
"type": "Point",
"coordinates": [
2487866.8,
247546.3
]
}
},
{
"type": "Feature",
"properties": {
"layer": "structure",
"id": 116,
"sta": 10360
},
"geometry": {
"type": "Point",
"coordinates": [
2488533.2,
247616.3
]
}
},
{
"type": "Feature",
"properties": {
"layer": "structure",
"id": 117,
"sta": 11050
},
"geometry": {
"type": "Point",
"coordinates": [
2489219.4,
247688.5
]
}
},
{
"type": "Feature",
"properties": {
"layer": "structure",
"id": 118,
"sta": 11740
},
"geometry": {
"type": "Point",
"coordinates": [
2489905.6,
247760.6
]
}
},
{
"type": "Feature",
"properties": {
"layer": "structure",
"id": 119,
"sta": 12380
},
"geometry": {
"type": "Point",

… (the rest is in the original file)
```

## L7\_field\_report\_2025-12-18.docx

[Open the file](inputs/L7_field_report_2025-12-18.docx) · Word document, 39 KB

#### Line 7 post-construction field report: wetlands, streams and vegetation

Amber Spencer, Field Biology. December 18, 2025.

Field days: June 10 to 13, 2025 (W-3 delineation and growing-season vegetation plots) and December 8 to 11, 2025 (post-construction walkdown). Delineation sheets for W-1, W-2, W-4 and W-5 go back to the 2023 report and were spot-checked. I recorded what was on the ground. I was not asked for recommendations and have not made any.

##### 1. Wetlands

###### W-1, RU-03, sta 22+40 to 23+30

| Type          | PEM, roadside swale                        |
|---------------|--------------------------------------------|
| Vegetation    | Soft rush, fox sedge, reed canarygrass 30% |
| Soil          | Silt loam, depleted matrix at 6 in., firm  |
| Hydrology     | Surface runoff, dry by July                |
| December 2025 | Fence intact. No disturbance.              |

###### W-2, RU-10, sta 80+00 to 84+88

| Type          | PEM on floodplain, west side of the UNT                                 |
|---------------|-------------------------------------------------------------------------|
| Vegetation    | Reed canarygrass 85%, some rice cutgrass, jewelweed                     |
| Soil          | Silt loam over gravel, firm underfoot. Probe stops at 3 to 4 in.        |
| Hydrology     | Overbank flooding and a high spring water table. Dry surface in August. |
| Canopy        | None                                                                    |
| December 2025 | Grass coming back through the mat prints. Banks stable.                 |

###### W-3, RU-11, sta 85+12 to 89+60 and beyond the ROW both sides

| Type             | PEM, 448 ft along the ROW. New in 2025: Rev B spanned it, then Rev C put a mat road across it.                                                                                                                                             |
|------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Vegetation, June | Tussock sedge 45% in hummocks 12 to 18 in. tall, skunk cabbage, sensitive fern, rice cutgrass, spike-rush, grass-of-Parnassus, shrubby cinquefoil (a few). Red maple saplings and multiflora rose moving in from the north edge, about 8%. |
| Soil             | Mucky silt. Probe goes 10 to 18 in. under its own weight in the low spots, firm below.                                                                                                                                                     |
| Hydrology        | Springs at the toe of the RU-12 slope. Clear water in small rivulets between the tussocks, running in June, in August and on December 9 with ice on the pasture. Field pH 7.3.                                                             |
| Canopy           | Under 10%. Full sun.                                                                                                                                                                                                                       |
| December 2025    | Mats are out. Two ruts 3 to 6 in. deep for about 260 ft on the south side. Water is following the ruts for 40 ft or so, then rejoins the rivulets. Tussocks outside the mat line look untouched. Roots in the flattened strip are alive.   |

###### W-4, RU-20, sta 166+80 to 167+60

| Type          | PEM, hillside depression                  |
|---------------|-------------------------------------------|
| Vegetation    | Woolgrass, soft rush, arrowleaf tearthumb |
| Soil          | Silt loam, redox at 8 in., firm           |
| Hydrology     | Perched, seasonal                         |
| December 2025 | Fence intact. No disturbance.             |

###### W-5, RU-16, sta 130+00 to 132+88

| Type          | PFO before clearing, floodplain of Stony Lick Run                                                            |
|---------------|--------------------------------------------------------------------------------------------------------------|
| Vegetation    | Was red maple, green ash (dead from borer), spicebush. Now stumps, sprouts to 2 ft, jewelweed, stiltgrass 5% |
| Soil          | Silt loam with a 12 in. dark surface. Firm, probe stops at 3 in.                                             |
| Hydrology     | Overbank and groundwater, saturated to surface into May                                                      |
| December 2025 | Stripped 0.30 ac at Str 120 is rough and bare, SP-7 alongside. Rest has stumps in place.                     |

##### 2. Streams and banks

- **Gristmill Run, sta 31+50.** 14 ft wide, cobble and boulder. Steep wooded ravine. Banks stable. Stumps sprouting. Garlic mustard on the east rim.

- **UNT Stony Lick Run, sta 85+00.** 6 ft wide, gravel and sand, cold. Most of the base flow here comes from W-3. Banks stable where X-2 was.

- **Stony Lick Run, sta 133+00.** 28 ft wide, riffles, cobble. X-3 on three pipe bents in the channel. Debris on the upstream bent after the November storm, cleared. Flat shelf about 160 ft wide on the east bank, then the hill.

- **Black Sow Creek, sta 173+50.** 22 ft wide, silty, low banks. Japanese knotweed (Reynoutria japonica) on both banks from the water back about 60 ft, 0.12 ac inside the ROW and more upstream. Cut in August for the line work, regrown to 3 ft by the first frost.

##### 3. Upland vegetation plots, June 2025, ahead of clearing or stripping

| Unit  | Cover (live, %)     | Main species                                                                                                                         | Notes                                                                                                                                                                          |
|-------|---------------------|--------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| RU-03 | 95                  | Goldenrod, orchardgrass, multiflora rose, autumn olive                                                                               | Typical old field                                                                                                                                                              |
| RU-06 | 80 ground and shrub | Chestnut oak, black oak, mountain laurel, lowbush blueberry, hay-scented fern                                                        | Good native seed bank, few invasives                                                                                                                                           |
| RU-09 | 95                  | Goldenrod, blackberry, little bluestem in patches                                                                                    | Deer trails                                                                                                                                                                    |
| RU-12 | 100                 | Orchardgrass, white clover, rushes near the toe                                                                                      | Seep line about 40 ft above the W-3 edge                                                                                                                                       |
| RU-15 | 85                  | Black cherry, tulip poplar, spicebush, stiltgrass                                                                                    | Edge, weedy                                                                                                                                                                    |
| RU-18 | 75 ground and shrub | Red oak, beech, hay-scented fern, huckleberry                                                                                        | Heavy deer browse                                                                                                                                                              |
| RU-20 | 90                  | Broomsedge, goldenrod, eastern redcedar                                                                                              | Dry, open                                                                                                                                                                      |
| RU-23 | 45                  | Little bluestem, poverty oatgrass, moss phlox, round-leaved greenbrier, scattered blackjack oak, post oak and pitch pine under 20 ft | Thin, stony, dark greenish rock at the surface. Bare patches are old, with lichen on the stones. No invasives in the plots. The old tower pads here look the same as the rest. |
| RU-25 | 95                  | Orchardgrass, goldenrod, Canada thistle                                                                                              | Thistle about 3%                                                                                                                                                               |

##### 4. Old tower footprints

Bare or nearly bare circles under the removed towers at OT-03, OT-06, OT-09, OT-10, OT-13, OT-15, OT-18, OT-19, OT-22 and OT-25. They were bare in June as well, while the towers were still up. The rest had normal cover right up to the legs.

##### 5. Other notes

- Deer pressure is heavy everywhere except RU-08.

- Mile-a-minute weed along AR-4 at the Fallow Ridge Road end, a few plants, pulled.

- Stiltgrass on AR-3 shoulders. Machines that come down AR-3 carry it.

- Dead green ash along both ROW edges at RU-16 and RU-17, about 20 trees, 45 to 60 ft tall. Not marked.

## L7\_landowner\_line\_list.xlsx

[Open the file](inputs/L7_landowner_line_list.xlsx) · Excel workbook, 7 KB

**Sheet: Line list**

| Line 7 landowner line list and commitments, rev Jan 7, 2026 |   |   |   |   |
|---|---|---|---|---|
| Kept by Y. Simmons, Real Estate. Contact owners through Real Estate only. |   |   |   |   |
| Parcel | Owner | Units | Use and notes | What we agreed in the easement / construction agreement |
| P-01 | Penn-Atlantic Rail Corporation | RU-01, RU-26, LY-1 | Substation, former freight yard | None |
| P-02 | Mercer Grain Farms LLC | RU-02, RU-03 | Corn/soybean, conventional | Cropland back to original topsoil depth. Crop loss paid through the 2027 season. |
| P-03 | Gristmill Run Conservancy | RU-04, RU-05, RU-06 | Woodland preserve, hikers | Native species only. Tell them before any spraying. |
| P-04 | Dunmore Farms Inc. | RU-07 | Corn/soybean, conventional. Owner says it was always the wet field. | Cropland back to original topsoil depth. Crop loss paid through the 2027 season. |
| P-05 | Ridings at Fallow Hill HOA | RU-08 | Lawn, walking path, play area at east end | Lawn back like it was, original topsoil depth, by Memorial Day 2026. |
| P-06 | Welsh Tract Holdings LP | RU-09, RU-10 | Idle | None beyond erosion control |
| P-07 | Sycamore Spring Farm LLC | RU-11, RU-12 | Dry cow pasture until 2019, idle since. Spring never goes dry. Maples coming in along the north edge. | Fence repaired. Owner would be happy to see cows back or not, no preference. |
| P-08 | Long Lane Farm LP | RU-13, RU-14, RU-15 | Dairy forage and cash grain. PCO cert. since 2013 on the open fields (RU-13, RU-14), next inspection June 2026. Woodlot not included. | Its own topsoil back at original depth. Nothing brought onto the fields without owner’s written OK ahead of time. Farm lane: pickups and ATVs only, 10 mph, no trucks or equipment. Hay reseeded and grain field in cover by Oct 1, 2026. Crop loss paid through the 2027 season. |
| P-09 | Gristmill Run Conservancy | RU-16 | Floodplain woods | Native species only. Tell them before any spraying. |
| P-10 | Tullis family trust | RU-17, RU-18 | Woods, deer lease | Deer lease closed to crews first two weeks of rifle season |
| P-11 | Kirkland Grain LP | RU-19, RU-20 | Corn/soybean, conventional | Cropland back to original topsoil depth. Crop loss paid through the 2027 season. |
| P-12 | Westbrook Township | RU-23 | Township open space, "Hungry Hill". Never farmed, never worth timbering. | Township engineer wants it "green and stable" for sign-off. Open to our recommendation. |
| P-13 | Fallow Ridge Equine LLC | RU-21, RU-22, RU-24, RU-25 | Broodmare farm, about 14 mares. Foals Feb to May. Back pasture is RU-24. | Pasture back to original topsoil depth. Grazed again as soon as it will hold a horse. |
| R-1 | Penn-Atlantic Rail Corporation | off ROW, 1.60 ac | Remnant tract, west bank UNT Stony Lick Run, 260 ft south of ROW. Cinder fill from coal trestle, 1908-51. Open, sparse. | Ours outright |
| R-2 | Penn-Atlantic Rail Corporation | off ROW, 0.85 ac | Remnant tract, east bank Stony Lick Run, 200 ft north of ROW. Idle hayfield, all within 150 ft of the run. Reached from AR-3. | Ours outright |
| R-3 | Penn-Atlantic Rail Corporation | off ROW, 2.30 ac | Remnant tract, west bank Black Sow Creek, 300 ft south of ROW. Idle field, about 1.1 ac within 150 ft of creek. | Ours outright |

## L7\_lidar\_profile\_2025-12-09.csv

[Open the file](inputs/L7_lidar_profile_2025-12-09.csv) · CSV table, 12 KB

| station\_ft | span | ground\_elev\_ft | lowest\_conductor\_elev\_ft | line\_temp\_F |
|---|---|---|---|---|
| 0 | 101-102 | 520.3 | 574.0 | 46 |
| 50 | 101-102 | 520.1 | 570.6 | 46 |
| 100 | 101-102 | 520.1 | 567.6 | 46 |
| 150 | 101-102 | 519.7 | 565.2 | 46 |
| 200 | 101-102 | 519.9 | 563.3 | 46 |
| 250 | 101-102 | 519.6 | 561.7 | 46 |
| 300 | 101-102 | 519.3 | 560.7 | 46 |
| 350 | 101-102 | 519.0 | 560.2 | 46 |
| 400 | 101-102 | 518.9 | 560.3 | 46 |
| 450 | 101-102 | 518.8 | 560.8 | 46 |
| 500 | 101-102 | 518.7 | 561.7 | 46 |
| 550 | 101-102 | 518.5 | 563.1 | 46 |
| 600 | 101-102 | 518.9 | 565.0 | 46 |
| 650 | 101-102 | 518.5 | 567.6 | 46 |
| 700 | 101-102 | 518.1 | 570.5 | 46 |
| 750 | 102-103 | 517.5 | 569.5 | 46 |
| 800 | 102-103 | 517.0 | 566.3 | 46 |
| 850 | 102-103 | 516.4 | 563.3 | 46 |
| 900 | 102-103 | 515.9 | 561.0 | 46 |
| 950 | 102-103 | 515.5 | 559.3 | 46 |
| 1000 | 102-103 | 515.0 | 557.8 | 46 |
| 1050 | 102-103 | 514.3 | 557.0 | 46 |
| 1100 | 102-103 | 513.8 | 556.6 | 46 |
| 1150 | 102-103 | 513.5 | 556.5 | 46 |
| 1200 | 102-103 | 512.7 | 557.2 | 46 |
| 1250 | 102-103 | 512.1 | 558.2 | 46 |
| 1300 | 102-103 | 511.6 | 559.9 | 46 |
| 1350 | 102-103 | 511.0 | 561.9 | 46 |
| 1400 | 103-104 | 510.5 | 564.4 | 46 |
| 1450 | 103-104 | 509.9 | 560.9 | 46 |
| 1500 | 103-104 | 509.6 | 557.9 | 46 |
| 1550 | 103-104 | 509.4 | 555.4 | 46 |
| 1600 | 103-104 | 508.4 | 553.4 | 46 |
| 1650 | 103-104 | 508.0 | 551.9 | 46 |
| 1700 | 103-104 | 507.4 | 550.7 | 46 |
| 1750 | 103-104 | 507.0 | 550.2 | 46 |
| 1800 | 103-104 | 506.5 | 550.2 | 46 |
| 1850 | 103-104 | 505.6 | 550.5 | 46 |
| 1900 | 103-104 | 505.3 | 551.4 | 46 |
| 1950 | 103-104 | 504.8 | 552.8 | 46 |
| 2000 | 103-104 | 504.4 | 554.8 | 46 |
| 2050 | 103-104 | 503.7 | 557.0 | 46 |
| 2100 | 104-105 | 503.6 | 555.2 | 46 |
| 2150 | 104-105 | 503.1 | 552.5 | 46 |
| 2200 | 104-105 | 502.5 | 550.5 | 46 |
| 2250 | 104-105 | 501.9 | 548.8 | 46 |
| 2300 | 104-105 | 502.1 | 547.6 | 46 |
| 2350 | 104-105 | 501.1 | 547.0 | 46 |
| 2400 | 104-105 | 500.9 | 546.8 | 46 |
| 2450 | 104-105 | 500.4 | 547.0 | 46 |
| 2500 | 104-105 | 499.9 | 547.9 | 46 |
| 2550 | 104-105 | 499.5 | 549.2 | 46 |
| 2600 | 104-105 | 499.4 | 551.0 | 46 |
| 2650 | 104-105 | 498.6 | 553.2 | 46 |
| 2700 | 105-106 | 498.3 | 556.0 | 46 |
| 2750 | 105-106 | 493.2 | 552.0 | 46 |
| 2800 | 105-106 | 481.6 | 548.4 | 46 |
| 2850 | 105-106 | 468.1 | 545.4 | 46 |
| 2900 | 105-106 | 454.7 | 542.6 | 46 |

… (350 more rows in the original file)

## L7\_penetrometer\_nov2025.csv

[Open the file](inputs/L7_penetrometer_nov2025.csv) · CSV table, 5 KB

| unit | point | station\_ft | location | psi\_6in | psi\_12in | psi\_18in | soil\_moisture | date |
|---|---|---|---|---|---|---|---|---|
| RU-02 | P1 | 1085 | work area | 275 | 400 | 320 | near field capacity | 2025-11-18 |
| RU-02 | P2 | 1255 | work area | 280 | 385 | 340 | near field capacity | 2025-11-18 |
| RU-02 | P3 | 1425 | work area | 270 | 375 | 360 | near field capacity | 2025-11-18 |
| RU-02 | P4 | 1595 | work area | 245 | 375 | 335 | near field capacity | 2025-11-18 |
| RU-02 | P5 | 1765 | work area | 270 | 380 | 325 | near field capacity | 2025-11-18 |
| RU-02 | P6 | 1141 | off ROW, undisturbed | 130 | 175 | 220 | near field capacity | 2025-11-18 |
| RU-02 | P7 | 1425 | off ROW, undisturbed | 135 | 215 | 225 | near field capacity | 2025-11-18 |
| RU-02 | P8 | 1708 | off ROW, undisturbed | 155 | 205 | 230 | near field capacity | 2025-11-18 |
| RU-07 | P1 | 5120 | work area | 160 | 210 | 375 | near field capacity | 2025-11-18 |
| RU-07 | P2 | 5360 | work area | 190 | 200 | 405 | near field capacity | 2025-11-18 |
| RU-07 | P3 | 5600 | work area | 185 | 230 | 370 | near field capacity | 2025-11-18 |
| RU-07 | P4 | 5840 | work area | 165 | 220 | 385 | near field capacity | 2025-11-18 |
| RU-07 | P5 | 6080 | work area | 175 | 225 | 390 | near field capacity | 2025-11-18 |
| RU-07 | P6 | 5200 | off ROW, undisturbed | 135 | 220 | 385 | near field capacity | 2025-11-18 |
| RU-07 | P7 | 5600 | off ROW, undisturbed | 175 | 190 | 375 | near field capacity | 2025-11-18 |
| RU-07 | P8 | 6000 | off ROW, undisturbed | 170 | 185 | 360 | near field capacity | 2025-11-18 |
| RU-08 | P1 | 6410 | work area | 250 | 240 | 210 | near field capacity | 2025-11-18 |
| RU-08 | P2 | 6530 | work area | 270 | 225 | 215 | near field capacity | 2025-11-18 |
| RU-08 | P3 | 6650 | work area | 255 | 250 | 240 | near field capacity | 2025-11-18 |
| RU-08 | P4 | 6770 | work area | 270 | 220 | 205 | near field capacity | 2025-11-18 |
| RU-08 | P5 | 6890 | work area | 270 | 240 | 235 | near field capacity | 2025-11-18 |
| RU-08 | P6 | 6450 | off ROW, undisturbed | 140 | 170 | 215 | near field capacity | 2025-11-18 |
| RU-08 | P7 | 6650 | off ROW, undisturbed | 155 | 185 | 235 | near field capacity | 2025-11-18 |
| RU-08 | P8 | 6850 | off ROW, undisturbed | 145 | 190 | 205 | near field capacity | 2025-11-18 |
| RU-12 | P1 | 9100 | work area | 230 | 340 | 275 | near field capacity | 2025-11-19 |
| RU-12 | P2 | 9200 | work area | 230 | 310 | 275 | near field capacity | 2025-11-19 |
| RU-12 | P3 | 9300 | work area | 230 | 335 | 295 | near field capacity | 2025-11-19 |
| RU-12 | P4 | 9400 | work area | 240 | 310 | 305 | near field capacity | 2025-11-19 |
| RU-12 | P5 | 9500 | work area | 255 | 315 | 270 | near field capacity | 2025-11-19 |
| RU-12 | P6 | 9133 | off ROW, undisturbed | 135 | 175 | 250 | near field capacity | 2025-11-19 |
| RU-12 | P7 | 9300 | off ROW, undisturbed | 145 | 190 | 225 | near field capacity | 2025-11-19 |
| RU-12 | P8 | 9466 | off ROW, undisturbed | 145 | 210 | 225 | near field capacity | 2025-11-19 |
| RU-13 | P1 | 9810 | work area | 280 | 345 | 320 | near field capacity | 2025-11-19 |
| RU-13 | P2 | 10030 | work area | 290 | 380 | 310 | near field capacity | 2025-11-19 |
| RU-13 | P3 | 10250 | work area | 285 | 380 | 330 | near field capacity | 2025-11-19 |
| RU-13 | P4 | 10470 | work area | 265 | 385 | 350 | near field capacity | 2025-11-19 |
| RU-13 | P5 | 10690 | work area | 280 | 360 | 315 | near field capacity | 2025-11-19 |
| RU-13 | P6 | 9883 | off ROW, undisturbed | 160 | 170 | 230 | near field capacity | 2025-11-19 |
| RU-13 | P7 | 10250 | off ROW, undisturbed | 150 | 170 | 215 | near field capacity | 2025-11-19 |
| RU-13 | P8 | 10616 | off ROW, undisturbed | 150 | 165 | 235 | near field capacity | 2025-11-19 |
| RU-14 | P1 | 11120 | work area | 330 | 430 | 380 | near field capacity | 2025-11-19 |
| RU-14 | P2 | 11360 | work area | 310 | 440 | 360 | near field capacity | 2025-11-19 |
| RU-14 | P3 | 11600 | work area | 305 | 425 | 380 | near field capacity | 2025-11-19 |
| RU-14 | P4 | 11840 | work area | 290 | 405 | 385 | near field capacity | 2025-11-19 |
| RU-14 | P5 | 12080 | work area | 325 | 425 | 395 | near field capacity | 2025-11-19 |
| RU-14 | P6 | 11200 | off ROW, undisturbed | 145 | 180 | 245 | near field capacity | 2025-11-19 |
| RU-14 | P7 | 11600 | off ROW, undisturbed | 130 | 175 | 215 | near field capacity | 2025-11-19 |
| RU-14 | P8 | 12000 | off ROW, undisturbed | 145 | 175 | 245 | near field capacity | 2025-11-19 |
| RU-19 | P1 | 15175 | work area | 305 | 400 | 340 | near field capacity | 2025-11-20 |
| RU-19 | P2 | 15425 | work area | 300 | 385 | 365 | near field capacity | 2025-11-20 |
| RU-19 | P3 | 15675 | work area | 275 | 425 | 370 | near field capacity | 2025-11-20 |
| RU-19 | P4 | 15925 | work area | 310 | 410 | 370 | near field capacity | 2025-11-20 |
| RU-19 | P5 | 16175 | work area | 285 | 420 | 345 | near field capacity | 2025-11-20 |
| RU-19 | P6 | 15258 | off ROW, undisturbed | 140 | 195 | 245 | near field capacity | 2025-11-20 |
| RU-19 | P7 | 15675 | off ROW, undisturbed | 155 | 215 | 255 | near field capacity | 2025-11-20 |
| RU-19 | P8 | 16091 | off ROW, undisturbed | 150 | 195 | 235 | near field capacity | 2025-11-20 |
| RU-24 | P1 | 18930 | work area | 180 | 225 | 250 | near field capacity | 2025-11-20 |
| RU-24 | P2 | 19090 | work area | 195 | 235 | 235 | near field capacity | 2025-11-20 |
| RU-24 | P3 | 19250 | work area | 170 | 220 | 230 | near field capacity | 2025-11-20 |

… (5 more rows in the original file)

## L7\_permit\_conditions\_restoration.pdf

[Open the file](inputs/L7_permit_conditions_restoration.pdf) · PDF, 8 KB

```
--- page 1 of 2 ---
Penn-Atlantic Rail Corporation | Environmental Permitting | Compliance matrix rev 12/22/2025
Page 1
Line 7 Transmission Rebuild: compiled permit conditions that affect
restoration
Compiled by Nancy Hernandez, Environmental Permitting, Penn-Atlantic Rail Corporation. Revised December 22,
2025. Wording is taken from the joint water obstruction and encroachment / stream and wetland authorization
JA-15-0714 (Rev C, issued June 27, 2025) and the individual construction stormwater permit SW-15-2208. Conditions
that only governed line construction are left out. Condition numbers follow our compliance matrix.
A. General
A-1. Tables 1, 2 and 3 are part of the authorization. A change to a table, to a planting location or to the limit of
disturbance is made by written amendment before the change is carried out. Allow 45 days for review.
A-2. The permittee hands over responsibility for long-term operation to no one else without written transfer.
A-3. Records of seeding, planting, soil placement and herbicide use are kept for five years and produced on request.
B. Soil and stabilization
B-1. Where earth disturbance stops for more than four days, stabilize the area at once. An area is permanently
stabilized when it has uniform perennial vegetative cover of at least 70 percent, or another permanent non-vegetative
cover or practice accepted in writing, enough to resist accelerated erosion.
B-2. Salvaged topsoil is reused as topsoil on the project. Imported soil must meet clean fill requirements and be
documented.
B-3. Erosion control blanket on disturbed slopes of 3:1 and steeper and within 100 ft of a stream in the Stony Lick Run
watershed.
B-4. SW-15-2208 stays open, with weekly inspections, until every unit is permanently stabilized and the notice of
termination is accepted.
C. Streams and crossings
C-1. No in-stream work during the closed periods in Table 1. Placing or removing a crossing, including pipes, bents and
bank or bed repair, is in-stream work.
Stream
Station
Chapter 93 use
Trout listing
Closed to in-stream work
Gristmill Run
31+50
HQ-CWF, MF
Natural reproduction
Oct 1 to Apr 1
UNT Stony Lick Run
85+00
HQ-CWF, MF
Natural reproduction
Oct 1 to Apr 1
Stony Lick Run
133+00
HQ-CWF, MF
Natural reproduction, and
stocked
Oct 1 to Apr 1, and Feb 15 to Jun
15
Black Sow Creek
173+50
TSF, MF
Stocked
Feb 15 to Jun 15
Table 1. Streams. Closed periods are inclusive.
C-2. Temporary crossing X-3 is authorized through April 30, 2026. It is removed, and the bed and banks restored,
before the authorization ends. A request for more time is made in writing at least 60 days before that date and explains
why the time is needed and how the crossing will be kept safe in high water.
C-3. Temporary crossing X-2 was removed September 22, 2025. It may not be put back without an amendment.
D. Wetlands
Wetland
Unit
Type before
Type on restoration
Temporary impact on
ROW
First shown in
W-1
RU-03
PEM
No impact, fenced
0
Rev B
W-2
RU-10
PEM
PEM, with shrubs in the 150 ft planting zone
0.22 ac, mats
Rev B
W-3
RU-11
PEM
PSS in the 150 ft planting zone, PEM
elsewhere
0.11 ac, mats
Rev C
W-4
RU-20
PEM
No impact, fenced
0
Rev B

--- page 2 of 2 ---
Penn-Atlantic Rail Corporation | Environmental Permitting | Compliance matrix rev 12/22/2025
Page 2
Wetland
Unit
Type before
Type on restoration
Temporary impact on
ROW
First shown in
W-5
RU-16
PFO
PFO, replanted per Table 3
0.30 ac, stripped
Rev B
Table 2. Wetlands.
D-1. Wetland topsoil goes back to the wetland it came from. No lime or fertilizer in wetlands.
D-2. Restored wetlands are monitored for five growing seasons. Target by the third: 80 percent cover by native
hydrophytes, no more than 5 percent invasive species, saturation or inundation as before construction.
D-3. Herbicide in wetlands and within 50 ft of a stream or wetland: products labeled for aquatic sites only, spot or
cut-stump treatment only, applied by a certified applicator.
E. Riparian woody replanting
E-1. The project disturbed the streamside zone across the full ROW width, 150 ft on each side of four streams. The
permittee plants 2.75 acres of native woody vegetation there. Distance is measured along the line from the stream
centerline. Each planting area in Table 3 is 0.344 acre.
Planting area
Stream and bank
Stations
Planting type as approved
Stems
A-W
Gristmill Run, west
30+00 to 31+50
Canopy
138
A-E
Gristmill Run, east
31+50 to 33+00
Canopy
138
B-W
UNT Stony Lick Run, west (in W-2)
83+50 to 85+00
Shrub
138
B-E
UNT Stony Lick Run, east (in W-3)
85+00 to 86+50
Shrub
138
C-W
Stony Lick Run, west (in W-5)
131+50 to 133+00
Canopy
138
C-E
Stony Lick Run, east
133+00 to 134+50
Canopy
138
D-W
Black Sow Creek, west
172+00 to 173+50
Shrub
138
D-E
Black Sow Creek, east
173+50 to 175+00
Shrub
138
Table 3. Planting schedule as approved with Rev C.
E-2. At least 1.38 of the 2.75 acres is canopy planting. An area counts as canopy planting when at least half its stems
are from this list: red maple, river birch, gray birch, American hornbeam, black gum, hop-hornbeam, sycamore, swamp
white oak, pin oak, tulip poplar.
E-3. Plant 400 stems per acre, container stock, native to southeastern Pennsylvania. At least five species in each
planting area. No species is more than 25 percent of the stems in a planting area.
E-4. Plant nothing that the permittee would have to top or remove to meet its own line clearance standard. Stems later
topped or removed for clearance lose their credit.
E-5. Acreage, of either kind, that cannot be planted on the ROW is made up off the ROW: land the permittee owns, in
the same HUC-12 watershed as the shortfall, within 150 ft of a stream, on soil fit to grow trees. The replacement site is
approved under A-1.
E-6. Planting is finished by November 30, 2027. At least 80 percent of stems are alive at the end of the third growing
season. Dead stems beyond that are replaced.
F. Species
F-1. Threatened and endangered species coordination was completed March 11, 2024 on the Rev B limit of
disturbance, with field reviews of W-1, W-2, W-4 and W-5. No conflict was found. The clearance applies to the limit of
disturbance that was reviewed.
F-2. Trees 5 inches in diameter and larger are cut only from November 15 through March 31.
F-3. Crews are briefed on stop-work and reporting if a protected species is found.
```

## L7\_restoration\_units\_asbuilt.xlsx

[Open the file](inputs/L7_restoration_units_asbuilt.xlsx) · Excel workbook, 13 KB

**Sheet: Units**

| Line 7 rebuild: as-built restoration units |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| ROW 100 ft wide, 50 ft each side of centerline. Stations in feet from Harrow Junction. Walkdown Dec 8-11, 2025, R. Brown / A. Spencer. Strip area is where topsoil was salvaged and is owed back. Scraping around old towers and bench cuts are not in it. |   |   |   |   |   |   |   |   |   |   |
| Unit | From sta | To sta | ROW area (ac) | Parcel | Cover before construction | Soil map unit | Slope (%) | Topsoil stripped (ac) | Strip depth (in.) | Condition at Dec 2025 walkdown |
| RU-01 | 0+00 | 7+00 | 1.61 | P-01 | Railroad embankment / old field | Urban land-Glenelg | 0-3 |   |   | Gravel work pad at Str 101 left in place (permanent). Rest rough graded, winter rye nurse, about 40% cover. |
| RU-02 | 7+00 | 19+00 | 2.75 | P-02 | Cropland, corn/soybean | Glenelg silt loam | 3-8 | 1.1 | 10 | Subsoil exposed. Work pads at Str 102, 103. Ponding in wheel lanes after Nov rain. |
| RU-03 | 19+00 | 27+00 | 1.84 | P-02 | Old field, hedgerow | Glenelg silt loam | 3-8 | 0.6 | 4 | Rough graded. W-1 fenced off, not disturbed. |
| RU-04 | 27+00 | 31+50 | 1.03 | P-03 | Riparian forest, cleared | Manor loam | 25-32 |   |   | Hand cleared, stumps in place, no grading below rim. Coir logs at toe. |
| RU-05 | 31+50 | 36+00 | 1.03 | P-03 | Riparian forest, cleared | Manor loam | 25-32 |   |   | Hand cleared, stumps in place, no grading below rim. |
| RU-06 | 36+00 | 49+00 | 2.98 | P-03 | Upland oak forest, cleared | Manor channery loam | 8-15 | 1.3 | 4 | Pads at Str 106, 107. Switchback access graded out. Rills 1-2 in. on lower third. |
| RU-07 | 49+00 | 63+00 | 3.21 | P-04 | Cropland, corn/soybean | Glenville silt loam | 0-3 | 1 | 9 | Pads at Str 108, 109. Subsoil graded to contour. |
| RU-08 | 63+00 | 70+00 | 1.61 | P-05 | Mown lawn, HOA common area and walking path | Glenelg silt loam | 3-8 | 0.35 | 6 | Pads at Str 110, 111. Path reopened Dec 5 with temp stone. |
| RU-09 | 70+00 | 79+00 | 2.07 | P-06 | Old field, goldenrod and briar | Glenelg silt loam | 8-15 | 0.8 | 4 | Pad at Str 112. Rough graded. |
| RU-10 | 79+00 | 85+00 | 1.38 | P-06 | Wet meadow (W-2), reed canarygrass | Hatboro silt loam | 0-3 |   |   | Matted, mats out Sep 2025. Minor matting marks. Includes west bank of UNT Stony Lick Run. |
| RU-11 | 85+00 | 90+00 | 1.15 | P-07 | Wetland W-3, sedge meadow | Hatboro silt loam | 0-3 |   |   | Mat road 0.11 ac (added Rev C). Mats lifted Nov 21. Ruts 3-6 in. where mats sank. No topsoil stripped. Includes east bank of UNT Stony Lick Run. |
| RU-12 | 90+00 | 96+00 | 1.38 | P-07 | Pasture, hillside seeps at toe | Glenville silt loam | 3-8 |   |   | Pad at Str 114 built on mats. Wheel ruts 4 in. on haul lane. No topsoil stripped. |
| RU-13 | 96+00 | 109+00 | 2.98 | P-08 | Hay (orchardgrass/alfalfa) | Glenelg silt loam | 3-8 | 1.3 | 9 | Pads at Str 115, 116. Subsoil exposed, rye cover did not take. |
| RU-14 | 109+00 | 123+00 | 3.21 | P-08 | Cropland, corn-bean-small grain rotation | Glenelg silt loam | 3-8 | 1.4 | 10 | Pads at Str 117, 118. Main haul lane for island. Subsoil exposed. |
| RU-15 | 123+00 | 129+00 | 1.38 | P-08 | Woodlot edge, cleared | Manor loam | 8-15 | 0.5 | 4 | Pad at Str 119. Rough graded, slash windrowed on downhill side. |
| RU-16 | 129+00 | 133+00 | 0.92 | P-09 | Floodplain forest (W-5), cleared | Hatboro silt loam | 0-3 | 0.3 | 12 | Pad at Str 120 partly in W-5. Wetland topsoil segregated. Includes west bank of Stony Lick Run. |
| RU-17 | 133+00 | 137+00 | 0.92 | P-10 | Riparian forest, cleared | Codorus silt loam / Manor | 0-3, then 20-28 |   |   | Hand cleared, stumps in place. X-3 approach on this side. |
| RU-18 | 137+00 | 150+00 | 2.98 | P-10 | Upland forest, cleared | Manor channery loam | 3-8 | 1.2 | 4 | Pads at Str 121, 122. Rough graded. |
| RU-19 | 150+00 | 164+00 | 3.21 | P-11 | Cropland, corn/soybean | Glenelg silt loam | 3-8 | 1.2 | 10 | Pads at Str 123, 124. Subsoil exposed, ponding. |
| RU-20 | 164+00 | 170+00 | 1.38 | P-11 | Old field | Glenelg silt loam | 8-15 | 0.6 | 4 | Pad at Str 125. Rough graded. W-4 fenced, not disturbed. |
| RU-21 | 170+00 | 173+50 | 0.8 | P-13 | Streamside thicket, cleared | Codorus silt loam | 0-3 | 0.25 | 6 | Pad at Str 126 upper end. Includes west bank of Black Sow Creek. |
| RU-22 | 173+50 | 177+50 | 0.92 | P-13 | Streamside thicket, cleared | Codorus silt loam | 0-3 | 0.25 | 6 | Pad at Str 127. Includes east bank of Black Sow Creek. |
| RU-23 | 177+50 | 188+00 | 2.41 | P-12 | Scrub and thin grass, scattered low oak and pine, bare stony patches | Chrome silt loam | 8-15 | 0.8 | 3 | Pad at Str 128. Subsoil stony. Temp rye seeding failed (under 5% cover). |
| RU-24 | 188+00 | 197+00 | 2.07 | P-13 | Horse pasture | Glenelg silt loam | 3-8 | 0.7 | 6 | Pads at Str 129 and part of 130. Fence reinstated. |
| RU-25 | 197+00 | 201+00 | 0.92 | P-13 | Old field | Glenelg silt loam | 3-8 | 0.6 | 4 | Rough graded. |
| RU-26 | 201+00 | 204+00 | 0.69 | P-01 | Substation apron, gravel | Urban land | 0-3 |   |   | Permanent gravel at Str 131. No restoration needed beyond edge seeding. |

**Sheet: Stockpiles**

| Soil stockpiles, surveyed volume |   |   |   |   |
|---|---|---|---|---|
| Drone survey Dec 10, 2025. Volumes are loose. Use 0.85 cy placed and settled per 1 cy loose. Lab numbers are under the same pile IDs. |   |   |   |   |
| Pile | Where it came from | Where it sits | Loose volume (cy) | Field note (foreman) |
| SP-1 | RU-02, RU-07, RU-08 | RU-02 north edge, sta 12+50 | 2900 | Good dark loam. Seeded rye, up nicely. |
| SP-2 | RU-13, RU-14 | RU-14 at farm lane, sta 109+50 | 3700 | Kept separate at landowner's request. Silt fence ok. |
| SP-3 | Scrapings from the dismantling pads around OT-05, OT-06, OT-10, OT-11 (each 100 x 125 ft, 8 in. deep) | RU-09, sta 72+00 | 1450 | Reddish, some paint chips and old bolts. Rye patchy. |
| SP-4 | RU-23 | RU-23, sta 182+00 | 380 | Thin greenish stony stuff, nothing much growing on it. Hardly worth keeping separate, but it was stripped separate so it stayed separate. |
| SP-5 | RU-01 and laydown yard LY-1 scrapings | LY-1, west end | 1150 | Cindery, black. Drains well. |
| SP-6 | RU-21, RU-22: topsoil plus bench cuts for the pads at Str 126 and 127 | RU-21, sta 171+50 | 1300 | Best looking dirt on the job, dark and crumbly. Dead hollow canes all through it like bamboo, orange roots, some pink shoots coming up in Oct. |
| SP-7 | RU-16 (W-5) | RU-16 edge, sta 129+20 | 570 | Wetland muck, kept separate and wet per spec. |
| SP-8 | RU-19, RU-20, RU-24, RU-25, upland units | RU-20, sta 165+00 | 3650 | Mixed upland topsoil, a few rocks. Good stuff. |

**Sheet: Access**

| Access roads, crossings and yards |   |   |   |   |
|---|---|---|---|---|
| ID | What | Where | Status | Notes |
| AR-1 | Stone access road | Reaches RU-01 to RU-04 from Mercer Road | In place | Serves everything west of Gristmill Run. Legal for lowboys. |
| AR-5 | Stone access road | Reaches RU-05 to RU-10 from Quarry Road | In place | Serves everything between Gristmill Run and UNT Stony Lick Run. |
| AR-2 | Former mat road | RU-10 across X-2 and W-3 into RU-12 | Removed | Mats lifted Nov 21, 2025. Not to be reopened without a permit change. |
| AR-3 | Stone access road | Reaches RU-17 to RU-21 from Kirkland Lane, then X-3 west | In place | Only way in for equipment to RU-11 through RU-16. |
| AR-4 | Stone access road | Reaches RU-22 to RU-26 from Fallow Ridge Road | In place | Ends at the east bank of Black Sow Creek. |
| X-2 | Temporary timber bridge | UNT Stony Lick Run, sta 85+00 | Removed Sep 22, 2025 | Bank coir in good shape. |
| X-3 | Temporary steel bridge on three in-stream pipe bents | Stony Lick Run, sta 133+00 | In place | HS-20. All heavy equipment, stone and soil for RU-11 to RU-16 goes over it. Removal takes 3 working days plus 2 for banks and bed. |
| Farm lane | Long Lane Farm private lane | From Long Lane through the barnyard to RU-13 / RU-14 | Open by agreement | See line list for what can use it. |
| LY-1 | Laydown yard, 2.1 ac, company owned | North side of RU-01 | In use | Old freight yard. Stays industrial. Closes out with the project. |

**Sheet: Old towers**

| Lattice towers removed (built 1934-35, galvanized, painted below 12 ft) |   |   |   |   |
|---|---|---|---|---|
| Footprint about 28 x 28 ft each. Composite sample 0-6 in. taken inside each footprint after removal, lab IDs match. |   |   |   |   |
| Tower | Station | Unit | Removed | Footing treatment |
| OT-01 | 2+40 | RU-01 | 2025-07-14 | Footings cut 3 ft below grade, hole backfilled with site soil, surface not scraped |
| OT-02 | 9+80 | RU-02 | 2025-07-18 | Footings cut 3 ft below grade, hole backfilled with site soil, surface not scraped |
| OT-03 | 17+40 | RU-02 | 2025-07-22 | Footings cut 3 ft below grade, hole backfilled with site soil, surface not scraped |
| OT-04 | 24+20 | RU-03 | 2025-07-26 | Footings cut 3 ft below grade, hole backfilled with site soil, surface not scraped |
| OT-05 | 35+60 | RU-05 | 2025-07-30 | Dismantling pad 100 x 125 ft scraped 8 in. to SP-3, footings cut 3 ft below grade |
| OT-06 | 43+50 | RU-06 | 2025-08-03 | Dismantling pad 100 x 125 ft scraped 8 in. to SP-3, footings cut 3 ft below grade |
| OT-07 | 50+80 | RU-07 | 2025-08-07 | Footings cut 3 ft below grade, hole backfilled with site soil, surface not scraped |
| OT-08 | 58+30 | RU-07 | 2025-08-11 | Footings cut 3 ft below grade, hole backfilled with site soil, surface not scraped |
| OT-09 | 65+60 | RU-08 | 2025-08-15 | Footings cut 3 ft below grade, hole backfilled with site soil, surface not scraped |
| OT-10 | 73+10 | RU-09 | 2025-08-19 | Dismantling pad 100 x 125 ft scraped 8 in. to SP-3, footings cut 3 ft below grade |
| OT-11 | 77+60 | RU-09 | 2025-08-23 | Dismantling pad 100 x 125 ft scraped 8 in. to SP-3, footings cut 3 ft below grade |
| OT-12 | 91+20 | RU-12 | 2025-08-27 | Footings cut 3 ft below grade, hole backfilled with site soil, surface not scraped |
| OT-13 | 98+80 | RU-13 | 2025-08-31 | Footings cut 3 ft below grade, hole backfilled with site soil, surface not scraped |
| OT-14 | 106+20 | RU-13 | 2025-09-04 | Footings cut 3 ft below grade, hole backfilled with site soil, surface not scraped |
| OT-15 | 113+80 | RU-14 | 2025-09-08 | Footings cut 3 ft below grade, hole backfilled with site soil, surface not scraped |
| OT-16 | 121+20 | RU-14 | 2025-09-12 | Footings cut 3 ft below grade, hole backfilled with site soil, surface not scraped |
| OT-17 | 127+60 | RU-15 | 2025-09-16 | Footings cut 3 ft below grade, hole backfilled with site soil, surface not scraped |
| OT-18 | 138+20 | RU-18 | 2025-09-20 | Footings cut 3 ft below grade, hole backfilled with site soil, surface not scraped |
| OT-19 | 145+60 | RU-18 | 2025-09-24 | Footings cut 3 ft below grade, hole backfilled with site soil, surface not scraped |
| OT-20 | 153+00 | RU-19 | 2025-09-28 | Footings cut 3 ft below grade, hole backfilled with site soil, surface not scraped |
| OT-21 | 160+40 | RU-19 | 2025-10-02 | Footings cut 3 ft below grade, hole backfilled with site soil, surface not scraped |
| OT-22 | 168+00 | RU-20 | 2025-10-06 | Footings cut 3 ft below grade, hole backfilled with site soil, surface not scraped |
| OT-23 | 178+80 | RU-23 | 2025-10-10 | Footings cut 3 ft below grade, hole backfilled with site soil, surface not scraped |
| OT-24 | 185+60 | RU-23 | 2025-10-14 | Footings cut 3 ft below grade, hole backfilled with site soil, surface not scraped |
| OT-25 | 192+40 | RU-24 | 2025-10-18 | Footings cut 3 ft below grade, hole backfilled with site soil, surface not scraped |
| OT-26 | 199+80 | RU-25 | 2025-10-22 | Footings cut 3 ft below grade, hole backfilled with site soil, surface not scraped |

## L7\_structures\_and\_sag.xlsx

[Open the file](inputs/L7_structures_and_sag.xlsx) · Excel workbook, 9 KB

**Sheet: Structures**

| Line 7, 138 kV 25 Hz: new structures |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 795 kcmil ACSR, single conductor per phase. Resistance is before supplemental grounding. Target 15 ohm. |   |   |   |   |   |   |
| Str | Station | Ground elev (ft) | Lowest conductor attachment above ground (ft) | Type | Footing resistance as built (ohm) | Supplemental grounding |
| 101 | 0+00 | 520 | 54 | Dead end | 13 | Ground rods at base |
| 102 | 7+20 | 517.8 | 54 | Tangent | 10 | Ground rods at base |
| 103 | 14+00 | 510.4 | 54 | Tangent | 13 | Ground rods at base |
| 104 | 20+60 | 503.6 | 54 | Tangent | 13 | Ground rods at base |
| 105 | 27+00 | 498 | 58 | Tangent | 12 | Ground rods at base |
| 106 | 36+00 | 500 | 58 | Tangent | 12 | Ground rods at base |
| 107 | 42+80 | 590 | 54 | Tangent | 42 | 2 x 100 ft #2 Cu-clad counterpoise, along CL both ways, 20 in. deep |
| 108 | 49+20 | 622.2 | 54 | Dead end | 14 | Ground rods at base |
| 109 | 56+20 | 628 | 54 | Tangent | 12 | Ground rods at base |
| 110 | 63+00 | 622 | 54 | Tangent | 9 | Ground rods at base |
| 111 | 69+80 | 604.5 | 54 | Tangent | 12 | Ground rods at base |
| 112 | 76+40 | 569.9 | 54 | Tangent | 7 | Ground rods at base |
| 113 | 81+50 | 541 | 54 | Tangent | 11 | Ground rods at base |
| 114 | 90+10 | 530.7 | 53 | Tangent | 14 | Ground rods at base |
| 115 | 96+90 | 553.8 | 54 | Tangent | 7 | Ground rods at base |
| 116 | 103+60 | 567.2 | 54 | Tangent | 14 | Ground rods at base |
| 117 | 110+50 | 574.8 | 54 | Tangent | 45 | 2 x 125 ft #2 Cu-clad counterpoise, along CL both ways, 20 in. deep |
| 118 | 117+40 | 560 | 54 | Tangent | 12 | Ground rods at base |
| 119 | 123+80 | 537.9 | 54 | Tangent | 14 | Ground rods at base |
| 120 | 129+50 | 468 | 50 | Dead end | 11 | Ground rods at base |
| 121 | 137+60 | 528 | 52 | Tangent | 14 | Ground rods at base |
| 122 | 144+20 | 568.5 | 54 | Tangent | 8 | Ground rods at base |
| 123 | 150+80 | 602.1 | 54 | Tangent | 52 | 2 x 150 ft #2 Cu-clad counterpoise, along CL both ways, 20 in. deep |
| 124 | 157+80 | 585.1 | 54 | Tangent | 29 | 2 x 150 ft #2 Cu-clad counterpoise, along CL both ways, 20 in. deep |
| 125 | 164+60 | 563.6 | 54 | Tangent | 9 | Ground rods at base |
| 126 | 170+20 | 505.6 | 44 | Tangent | 10 | Ground rods at base |
| 127 | 176+90 | 503.2 | 43 | Tangent | 13 | Ground rods at base |
| 128 | 183+70 | 554.8 | 54 | Tangent | 28 | 4 x 100 ft radial #2 Cu-clad counterpoise, laid on rock, 6-10 in. deep |
| 129 | 190+40 | 595.9 | 54 | Tangent | 11 | Ground rods at base |
| 130 | 197+20 | 612.1 | 54 | Tangent | 14 | Ground rods at base |
| 131 | 204+00 | 616 | 54 | Dead end | 6 | Ground rods at base |

**Sheet: Sag**

| Midspan sag by span (ft) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Initial = as strung. Final = after long-term creep. Sag measured vertically from the chord at midspan. D. Simpson, Transmission Engineering, Dec 17, 2025. |   |   |   |   |   |   |   |
| Span | Ruling section | Length (ft) | Survey day: 46 F, initial | 212 F emergency, initial | 120 F normal, final | 212 F emergency, final | 32 F, 1/2 in. ice, final |
| 101-102 | DE101-DE108 | 720 | 12.7 | 20.4 | 17.8 | 23.2 | 15.6 |
| 102-103 | DE101-DE108 | 680 | 11.3 | 18.2 | 15.8 | 20.7 | 13.9 |
| 103-104 | DE101-DE108 | 660 | 10.6 | 17.1 | 14.9 | 19.5 | 13.1 |
| 104-105 | DE101-DE108 | 640 | 10 | 16.1 | 14 | 18.3 | 12.3 |
| 105-106 | DE101-DE108 | 900 | 19.8 | 31.8 | 27.8 | 36.2 | 24.3 |
| 106-107 | DE101-DE108 | 680 | 11.3 | 18.2 | 15.8 | 20.7 | 13.9 |
| 107-108 | DE101-DE108 | 640 | 10 | 16.1 | 14 | 18.3 | 12.3 |
| 108-109 | DE108-DE120 | 700 | 12.3 | 19.8 | 17.2 | 22.4 | 14.9 |
| 109-110 | DE108-DE120 | 680 | 11.6 | 18.7 | 16.2 | 21.1 | 14.1 |
| 110-111 | DE108-DE120 | 680 | 11.6 | 18.7 | 16.2 | 21.1 | 14.1 |
| 111-112 | DE108-DE120 | 660 | 10.9 | 17.6 | 15.3 | 19.9 | 13.3 |
| 112-113 | DE108-DE120 | 510 | 6.5 | 10.5 | 9.1 | 11.9 | 7.9 |
| 113-114 | DE108-DE120 | 860 | 18.6 | 29.8 | 25.9 | 33.8 | 22.5 |
| 114-115 | DE108-DE120 | 680 | 11.6 | 18.7 | 16.2 | 21.1 | 14.1 |
| 115-116 | DE108-DE120 | 670 | 11.3 | 18.1 | 15.7 | 20.5 | 13.7 |
| 116-117 | DE108-DE120 | 690 | 11.9 | 19.2 | 16.7 | 21.8 | 14.5 |
| 117-118 | DE108-DE120 | 690 | 11.9 | 19.2 | 16.7 | 21.8 | 14.5 |
| 118-119 | DE108-DE120 | 640 | 10.3 | 16.5 | 14.4 | 18.7 | 12.5 |
| 119-120 | DE108-DE120 | 570 | 8.2 | 13.1 | 11.4 | 14.9 | 9.9 |
| 120-121 | DE120-DE131 | 810 | 15.7 | 25.3 | 22 | 28.8 | 19.4 |
| 121-122 | DE120-DE131 | 660 | 10.4 | 16.8 | 14.6 | 19.1 | 12.9 |
| 122-123 | DE120-DE131 | 660 | 10.4 | 16.8 | 14.6 | 19.1 | 12.9 |
| 123-124 | DE120-DE131 | 700 | 11.7 | 18.9 | 16.4 | 21.5 | 14.5 |
| 124-125 | DE120-DE131 | 680 | 11.1 | 17.8 | 15.5 | 20.3 | 13.7 |
| 125-126 | DE120-DE131 | 560 | 7.5 | 12.1 | 10.5 | 13.7 | 9.3 |
| 126-127 | DE120-DE131 | 670 | 10.7 | 17.3 | 15 | 19.7 | 13.3 |
| 127-128 | DE120-DE131 | 680 | 11.1 | 17.8 | 15.5 | 20.3 | 13.7 |
| 128-129 | DE120-DE131 | 670 | 10.7 | 17.3 | 15 | 19.7 | 13.3 |
| 129-130 | DE120-DE131 | 680 | 11.1 | 17.8 | 15.5 | 20.3 | 13.7 |
| 130-131 | DE120-DE131 | 680 | 11.1 | 17.8 | 15.5 | 20.3 | 13.7 |

## lab\_report\_25-11873\_soils.pdf

[Open the file](inputs/lab_report_25-11873_soils.pdf) · PDF, 9 KB

```
--- page 1 of 2 ---
Brandywine Analytical Services | Report 25-11873 | Results relate only to the samples received
Page 1
Laboratory report 25-11873: soils, Line 7 rebuild
Brandywine Analytical Services, Exton, PA. Client: Penn-Atlantic Rail Corporation, Environmental Planning. Requested by Chidi Mensah. Samples collected
December 1 to 4, 2025, received December 5. Reported December 16, 2025.
Metals are totals by acid digestion and ICP, mg/kg dry weight. P, K, Ca and Mg are Mehlich-3 extractable, mg/kg. pH in water, 1:1. OM by loss on ignition. Old
tower samples are five-point composites, 0 to 6 in., inside the footprint. Stockpile samples are ten-point composites. Tract samples are five-point composites, 0 to
12 in.
Screening values supplied by the client are for residential direct contact: lead 500, zinc 66,000, arsenic 12, cadmium 110, nickel 4,400, chromium (III) 190,000.
The last column lists any metal above them.
Old tower footprints
Sample
Pb
Zn
As
Cd
Ni
Cr
pH
OM %
P
K
Ca
Mg
Above screening
OT-01
279
251
6.4
1.6
37
38
6.3
2.8
34
98
1,474
158
-
OT-02
131
240
9.1
0.8
27
28
6.3
2.5
35
97
1,439
135
-
OT-03
310
1,420
9.2
2.3
29
44
5.1
1.9
15
99
1,080
175
-
OT-04
67
236
5.9
1.2
33
37
6.5
2.9
22
135
959
153
-
OT-05
267
164
4.7
0.6
33
21
5.9
2.3
31
129
1,130
134
-
OT-06
285
1,880
8.2
3.5
31
29
4.7
2.2
35
138
1,049
160
-
OT-07
129
325
4.9
1.7
25
37
6.3
3.1
40
137
1,138
183
-
OT-08
127
320
3.3
1.2
25
48
6.1
2.1
16
148
1,084
170
-
OT-09
870
1,310
7.7
2.0
35
20
5.6
2.3
21
132
1,343
139
Pb
OT-10
340
1,650
4.8
2.6
37
42
4.8
2.3
12
124
859
141
-
OT-11
102
388
7.8
1.3
14
31
6.5
3.0
23
154
1,055
111
-
OT-12
255
121
4.9
1.4
22
26
6.2
3.4
44
120
1,146
191
-
OT-13
265
1,150
6.0
2.4
13
51
5.1
2.1
37
95
1,115
154
-
OT-14
214
215
9.1
1.2
23
22
6.4
2.5
31
100
1,264
169
-
OT-15
610
1,380
4.8
1.9
16
35
5.3
2.3
43
119
1,200
134
Pb
OT-16
129
324
7.9
0.8
29
44
6.0
3.6
23
98
1,387
209
-
OT-17
225
284
4.8
1.4
28
33
6.3
2.9
22
117
1,149
184
-
OT-18
1,130
1,760
6.5
2.6
32
28
4.8
2.8
28
166
1,260
106
Pb
OT-19
395
2,100
3.2
3.1
28
24
4.6
3.4
14
126
1,163
189
-
OT-20
76
338
8.8
1.1
22
25
5.8
3.4
25
153
1,176
195
-
OT-21
256
358
4.8
1.0
35
19
6.6
3.1
37
107
919
172
-
OT-22
220
1,240
8.3
2.0
36
51
5.0
2.9
27
159
949
154
-
OT-23
145
365
8.4
1.1
1,641
980
6.7
1.4
3
30
313
2,322
-
OT-24
158
268
8.1
1.6
1,632
1,130
6.7
1.4
3
36
354
1,911
-
OT-25
720
1,150
4.2
2.5
29
33
5.4
2.4
17
102
981
134
Pb
OT-26
62
192
7.7
1.2
31
44
6.4
2.0
29
153
875
122
-

--- page 2 of 2 ---
Brandywine Analytical Services | Report 25-11873 | Results relate only to the samples received
Page 2
Stockpiles and company tracts
Sample
Pb
Zn
As
Cd
Ni
Cr
pH
OM %
P
K
Ca
Mg
Above screening
SP-1
31
88
6.2
0.4
19
27
6.4
3.4
48
142
1,410
188
-
SP-2
26
79
5.8
0.3
17
24
6.6
4.1
52
160
1,620
214
-
SP-3
1,240
2,650
11.2
3.6
24
61
4.9
1.9
14
71
480
66
Pb
SP-4
18
71
3.0
0.4
1,480
1,120
6.7
1.4
3
36
330
2,140
-
SP-5
310
420
46.0
2.1
41
38
5.9
6.8
9
64
890
120
As
SP-6
29
94
5.5
0.4
18
26
6.5
5.2
44
155
1,580
205
-
SP-7
34
101
7.1
0.5
22
30
5.9
11.8
21
98
1,240
196
-
SP-8
37
97
6.8
0.4
20
29
6.2
3.1
39
131
1,290
172
-
R-1
265
380
52.0
1.9
36
34
5.7
5.9
7
58
810
104
As
R-2
24
82
5.1
0.3
18
25
6.1
3.7
27
118
1,190
181
-
R-3
28
77
6.0
0.3
19
23
6.3
3.5
31
125
1,230
176
-
Quality control
QC item
Result
Limit
Method blank
All metals below reporting limit
Below RL
Lab control sample recovery
91 to 106 percent
80 to 120
Matrix spike, OT-12
Pb 97, Zn 103, As 94 percent
75 to 125
Duplicate, SP-8
RPD 3 to 11 percent
20
Duplicate, SP-4
RPD 2 to 9 percent. Ni and Cr rerun at dilution and confirmed
20
Chain of custody CC-25-11873 is complete. All samples received at 3.1 C. The lab makes no statement on soil use or waste classification.
```

## nursery\_availability\_Q-26-0117.xlsx

[Open the file](inputs/nursery_availability_Q-26-0117.xlsx) · Excel workbook, 6 KB

**Sheet: Availability**

| Doe Run Valley Native Nursery: availability for Penn-Atlantic Line 7 |   |   |   |
|---|---|---|---|
| Quote Q-26-0117, Jan 9, 2026. Pennsylvania ecotype stock. Held until Mar 31, 2026, for delivery spring or fall 2026. We can contract-grow the same numbers again for fall 2027. |   |   |   |
| Botanical name | Common name | Container | Quantity on hand |
| Acer rubrum | red maple | #3 | 150 |
| Alnus serrulata | smooth alder | #2 | 100 |
| Amelanchier canadensis | shadblow serviceberry | #3 | 90 |
| Aronia melanocarpa | black chokeberry | #2 | 70 |
| Betula nigra | river birch | #3 | 110 |
| Betula populifolia | gray birch | #3 | 60 |
| Carpinus caroliniana | American hornbeam | #3 | 70 |
| Cephalanthus occidentalis | buttonbush | #2 | 80 |
| Cercis canadensis | eastern redbud | #3 | 60 |
| Cornus amomum | silky dogwood | #2 | 100 |
| Cornus florida | flowering dogwood | #3 | 40 |
| Hamamelis virginiana | witch-hazel | #3 | 50 |
| Ilex verticillata | winterberry | #2 | 100 |
| Lindera benzoin | spicebush | #2 | 120 |
| Liriodendron tulipifera | tulip poplar | #3 | 200 |
| Nyssa sylvatica | black gum | #3 | 70 |
| Ostrya virginiana | hop-hornbeam | #3 | 50 |
| Physocarpus opulifolius | ninebark | #2 | 80 |
| Platanus occidentalis | sycamore | #3 | 200 |
| Quercus bicolor | swamp white oak | #3 | 80 |
| Quercus palustris | pin oak | #3 | 60 |
| Rosa palustris | swamp rose | #2 | 70 |
| Viburnum dentatum | arrowwood | #2 | 120 |
| Viburnum lentago | nannyberry | #3 | 80 |
