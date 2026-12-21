# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FW\_receiver\_numbers\_for\_2027.eml

[Open the file](inputs/FW_receiver_numbers_for_2027.eml) · email, 1 KB

```
From: Ann Bennett <abennett@garnetrangeelectric.coop>
To: Zachary Sanders <zsanders@garnetrangeelectric.coop>
Cc: Nancy Abernathy <nabernathy@garnetrangeelectric.coop>
Date: Tue, 10 Nov 2026 16:12:00 -0700
Subject: Receiver numbers for 2027

Zach,

Crew counts for the receivers, one per crew, no spares for now:

  Underground (Timothy)               3
  Pole and equipment insp. (Billy)    5
  Vegetation (Luis)                   4

Nancy has $56,000 in the 2027 budget for this. That has to cover the
receivers, poles and brackets, shipping and the first year of any
subscription. Montana has no sales tax so nothing to add there.

Two things from my side. I don't want more than two models in the trucks.
We swap people between crews all summer and I'm not training everyone on
three. And if the trial says the cheap one is good enough for a crew, I'm
happy with the cheap one.

What I need is something I can read in ten minutes and take to the board on
December 8: did they pass, what are we buying for whom, what does it cost,
and what it'll cost us each year after. The crew leads will read it too, so
tell them what the trial means for how they work. Nancy will write the
purchase orders from it.

Ann

Ann Bennett
Operations Manager
Garnet Range Electric Cooperative, Inc.
Missoula, Montana
```

## GNSS\_trial\_plan.docx

[Open the file](inputs/GNSS_trial_plan.docx) · Word document, 38 KB

#### GNSS receiver trial plan

Garnet Range Electric Cooperative, GIS  
Zachary Sanders, October 12, 2026 (final, after comments from Timothy, Billy and Luis)

##### Why we are doing this

Crews map poles, buried line and hazard trees with the GPS built into their tablets. Underground has had two locates this year where our mapped line was off by more than a backhoe bucket. We have one loaner each of three external receivers through the end of October. We will run all three, plus the tablet's own GPS, over surveyed marks and see which are good enough for which crew.

##### What each crew needs

Agreed with the crew leads. Horizontal only. A receiver has to meet the figure in every sky condition listed for that work.

| **Work**                                        | **Lead**       | **Required horizontal accuracy, 95%** | **Sky conditions** |
|-------------------------------------------------|----------------|---------------------------------------|--------------------|
| Underground (primary, secondary, fiber, vaults) | Timothy Murphy | 1.0 ft                                | Open and Partial   |
| Pole and equipment inspection                   | Billy Johnston | 3.0 ft                                | Open and Partial   |
| Vegetation and hazard trees                     | Luis Jordan    | 15 ft                                 | Canopy             |

##### What we are testing

| **Code** | **Receiver**                                | **Corrections**                                                     |
|----------|---------------------------------------------|---------------------------------------------------------------------|
| S9       | Halden S9, multi-band, with tilt off        | RTN over the tablet's data plan; drops to SBAS when the RTN is lost |
| RX2      | Corvid RX2, multi-band                      | RTN over the tablet's data plan; drops to SBAS when the RTN is lost |
| LITE1    | Trevane Lite 1, L1 only                     | SBAS (WAAS)                                                         |
| INT      | Crew tablet, internal GPS (what we use now) | None we control                                                     |

The RTN is the Western Montana Real-Time Network. Logins are \$540 per year each, no volume break, and every S9 or RX2 in service needs its own. The LITE1 and the tablets do not need one. Crews keep their present tablets and data plans whichever way we go.

##### Test course

Twelve marks, GR-01 to GR-12, set and surveyed by Sapphire Line Surveying: four Open (HQ yard and Mullan substation), four Partial (Feeder 412, Target Range, houses and cottonwoods) and four Canopy (Feeder 407 right-of-way, Pattee Canyon). Their control sheet is the truth for the trial. The sky class for each mark is on it.

##### Field procedure

1.  Five visits on different days and at different start times. Two operators, Hannah Mensah and Billy Johnston.

2.  At each mark, one shot with each receiver on the same 2 m pole and bipod. Tablet held on the pole for INT. Rotate which receiver goes first.

3.  Each shot averages 30 positions in Field Maps.

4.  S9 and RX2: wait up to 3 minutes for a fixed solution. If it does not come, take the shot with whatever it has. That is what crews will do.

5.  Do not look at the control coordinates in the field. Write anything odd in the log.

##### How we will score it

NSSDA horizontal accuracy at 95%, in feet, for each receiver in each sky class. Four marks by five visits gives 20 shots per receiver per class. The marks are repeated, so it is not 20 independent check points, but it is enough to choose with.

Second question: can crews believe the accuracy number on the screen? It is all they have to go on, and Field Maps will block a shot that does not meet the required accuracy we set. Our maps have the 95% confidence option turned on, so that is the figure crews see and the one the required accuracy is checked against. Compare it with the real error.

##### Coordinates and export fields

The trial layer is in NAD83(2011) State Plane Montana, international feet (EPSG 6515), same as the control sheet. The S9 and RX2 location profiles are NAD83(2011), since that is what the RTN broadcasts. The LITE1 and INT profiles are WGS84 with the WGS_1984\_(ITRF08)\_To_NAD_1983_2011 transformation applied on the way into the layer.

| **Field**                           | **Meaning**                                                                                                                          |
|-------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| point_id, receiver, visit, operator | Picked from lists on the form                                                                                                        |
| POINT_X, POINT_Y                    | Averaged position in the layer's coordinate system, feet. Use these against the control sheet.                                       |
| ESRIGNSS_LATITUDE, \_LONGITUDE      | As output by the receiver, in the profile's own datum, before any transformation                                                     |
| ESRIGNSS_AVG_H_RMS                  | Receiver's estimated horizontal RMS for the averaged position, meters                                                                |
| ESRIGNSS_H_RMS, \_V_RMS             | Same estimate for the last single position, meters                                                                                   |
| ESRIGNSS_FIXTYPE                    | 1 GPS, 2 differential (SBAS), 4 RTK fixed, 5 RTK float. Blank for INT; the tablet does not report it, or satellites, DOP or station. |
| ESRIGNSS_FIXDATETIME                | UTC. The field log is in local time (MDT, UTC-6).                                                                                    |

## control\_sheet\_GR01-GR12.pdf

[Open the file](inputs/control_sheet_GR01-GR12.pdf) · PDF, 4 KB

```
SAPPHIRE LINE SURVEYING, PLLC
Missoula, Montana
Control sheet: GNSS test course, marks GR-01 to GR-12
Client: Garnet Range Electric Cooperative, Inc.    Job no. 26-184    Field dates: September 28 to October 1, 2026    Issued: October 6, 2026
Mark
Northing (ift)
Easting (ift)
Elev (ift)
Sky
Method
Monument
Location
GR-01
1,001,422.40
825,391.39
3,196.42
Open
Static GNSS
Mag nail & washer
HQ yard, NE corner of truck apron
GR-02
1,001,131.38
825,061.75
3,195.87
Open
Static GNSS
Mag nail & washer
HQ pole yard, 12 ft W of gate post
GR-03
1,004,675.80
819,207.39
3,183.15
Open
Static GNSS
5/8" rebar, plastic cap
Mullan substation, S of fence, gravel pad
GR-04
1,004,414.22
819,425.70
3,182.60
Open
Static GNSS
5/8" rebar, plastic cap
Mullan substation, approach at county road
GR-05
978,362.14
823,357.09
3,129.08
Partial
Static GNSS
PK nail in asphalt
Feeder 412, pole 412-037, road shoulder
GR-06
978,197.42
822,809.41
3,128.71
Partial
Static GNSS
5/8" rebar, plastic cap
Feeder 412, pole 412-041, under cottonwood edge
GR-07
977,831.23
822,353.44
3,127.94
Partial
TS traverse
5/8" rebar, plastic cap
Feeder 412, pole 412-046, N side of two-story house
GR-08
977,668.65
821,914.78
3,127.33
Partial
TS traverse
PK nail in asphalt
Feeder 412, padmount 412-P3, cottonwood row to S
GR-09
970,479.35
859,605.79
3,921.50
Canopy
TS traverse
5/8" rebar, plastic cap
Feeder 407 ROW, span 407-112/113, W edge,
ponderosa
GR-10
970,187.77
860,126.63
3,968.27
Canopy
TS traverse
5/8" rebar, plastic cap
Feeder 407 ROW, span 407-115/116, mixed conifer
GR-11
969,965.53
860,675.08
4,022.84
Canopy
TS traverse
5/8" rebar, plastic cap
Feeder 407 ROW, draw below pole 407-119, Doug-fir
GR-12
969,709.40
861,206.88
4,061.16
Canopy
TS traverse
5/8" rebar, plastic cap
Feeder 407 ROW, pole 407-123, Doug-fir, N aspect
Horizontal datum: NAD83(2011) epoch 2010.00, Montana State Plane (zone 2500), grid coordinates. Vertical datum: NAVD88, GEOID18. Units: international feet (1
ft = 0.3048 m exactly).
Method: Static GNSS, two sessions of 2 hours or longer per mark, processed through OPUS and adjusted with ties to two NGS marks. GR-07 to GR-12 by closed total
station traverse from static pairs set in open sky. Least squares adjustment, minimally constrained then fully constrained.
Accuracy: Largest horizontal uncertainty of any mark in the final adjustment is 0.05 ft at 95%.
Sky: Open = clear above 15 degrees. Partial = 25 to 60 percent of sky blocked by buildings or trees. Canopy = under or against conifer canopy, more than 60 percent
blocked.
George Evans, PLS
For Sapphire Line Surveying, PLLC
```

## field\_log.xlsx

[Open the file](inputs/field_log.xlsx) · Excel workbook, 7 KB

**Sheet: Visits**

| GNSS trial field log - visits (times local, MDT) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Visit | Date | Operator | Helper | First shot | Last shot | Order of marks | Weather / conditions |
| 1 | 2026-10-19 | H. Mensah | B. Johnston | 08:34 | 12:38 | 1-12 | Clear, 38F at start. Leaves about half down in Target Range. |
| 2 | 2026-10-21 | H. Mensah | B. Johnston | 08:52 | 13:03 | 9-12, 5-8, 3, 4, 1, 2 | High overcast. Canopy first. |
| 3 | 2026-10-23 | B. Johnston | H. Mensah | 08:21 | 12:26 | 1-4, 8-5, 9-12 | Light rain, trees wet in Pattee. |
| 4 | 2026-10-27 | B. Johnston | H. Mensah | 08:40 | 12:38 | 5-12, 3, 4, 2, 1 | Fog till about 10, then clear. 29F. |
| 5 | 2026-10-29 | H. Mensah | - | 08:27 | 12:40 | 3, 4, 1, 2, 5-8, 12-9 | Partly cloudy, gusty up the canyon. |

**Sheet: Notes**

| Notes by shot |   |   |   |   |
|---|---|---|---|---|
| Visit | Mark | Receiver | Who | Note |
| 1 | - | S9 | HM | First record is a test shot at the shop door to check the form. Point ID is TEST. Not on a mark. |
| 1 | GR-09 to 12 | RX2 | HM | Never went fixed in the trees. Waited the 3 min each time and took what it had. |
| 2 | GR-07, GR-08 | RX2 | HM | Picked the wrong mark on the form for these two. The RX2 shot saved as GR-08 was on 07, and the one saved as GR-07 was on 08. Only the RX2, the others are right. Can't edit from the tablet, please fix in the office. |
| 2 | GR-11, GR-12 | all | HM | One bar of cell service, comes and goes. RTN kept dropping. |
| 3 | GR-10 | LITE1 | BJ | Pole slipped off the mark partway through. Reshot straight after. Toss the first one (marked pole slipped). |
| 3 | GR-11 | RX2 | BJ | RX2 went fixed here, first time under trees. Took it. |
| 4 | GR-12 | RX2 | BJ | RX2 battery died in the cold before 12. No shot. Charged it at the truck on the drive back to Mullan. |
| 4 | GR-06 | S9, RX2 | BJ | Truck parked about 15 ft off, only spot. |
| 5 | - | all | HM | Solo, no problems. S9 and RX2 both fixed in under 30 seconds at HQ and Mullan every time. |

## gnss\_trial\_shots\_export.csv

[Open the file](inputs/gnss_trial_shots_export.csv) · CSV table, 51 KB

| OBJECTID | GlobalID | point\_id | receiver | visit | operator | shot\_note | ESRIGNSS\_RECEIVER | ESRIGNSS\_LATITUDE | ESRIGNSS\_LONGITUDE | ESRIGNSS\_ALTITUDE | ESRIGNSS\_H\_RMS | ESRIGNSS\_V\_RMS | ESRIGNSS\_FIXDATETIME | ESRIGNSS\_FIXTYPE | ESRIGNSS\_CORRECTIONAGE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1180 | {21636369-8B52-4B4A-97B7-50923CEB3FFD} | TEST | S9 | 1 | hmensah | office test | Halden S9 40217 | 46.905126919 | -114.078151104 | 974.256 | 0.015 | 0.038 | 10/19/2026 14:34:00 | 4 | 2.4 |
| 1181 | {795B929E-9A9A-40FD-AA7B-5BF55EB561A4} | GR-01 | RX2 | 1 | hmensah |   | Corvid RX2-03318 | 46.905223294 | -114.078405206 | 974.234 | 0.014 | 0.047 | 10/19/2026 14:44:43 | 4 | 2.3 |
| 1182 | {9B08923D-10C6-4FD9-94B2-B8FDA02F34A6} | GR-01 | LITE1 | 1 | hmensah |   | Trevane Lite 1 TL1-8846 | 46.905226602 | -114.078418387 | 975.032 | 0.495 | 1.165 | 10/19/2026 14:46:06 | 2 | 9.0 |
| 1183 | {781F9C58-D664-4FA9-A8A8-529F035EFA25} | GR-01 | INT | 1 | hmensah |   | Integrated (System) Location Provider | 46.905229844 | -114.078446801 | 979.061 | 5.368 | 10.175 | 10/19/2026 14:47:58 |   |   |
| 1184 | {31162427-3BFD-4D33-8D00-38EC42650644} | GR-01 | S9 | 1 | hmensah |   | Halden S9 40217 | 46.905223359 | -114.078405218 | 974.308 | 0.018 | 0.041 | 10/19/2026 14:49:24 | 4 | 1.6 |
| 1185 | {8A7D43B5-7863-4074-B797-0386FEE29476} | GR-02 | LITE1 | 1 | hmensah |   | Trevane Lite 1 TL1-8846 | 46.904374577 | -114.079670192 | 975.597 | 0.385 | 1.090 | 10/19/2026 14:55:47 | 2 | 8.0 |
| 1186 | {65AA9C82-79F2-48B0-8CB4-A0D7D6225675} | GR-02 | INT | 1 | hmensah |   | Integrated (System) Location Provider | 46.904375973 | -114.079672930 | 982.907 | 3.828 | 8.550 | 10/19/2026 14:57:15 |   |   |
| 1187 | {3B5F3D86-268E-4C45-9C6B-F1E1A399F82A} | GR-02 | S9 | 1 | hmensah |   | Halden S9 40217 | 46.904373664 | -114.079654234 | 974.089 | 0.021 | 0.044 | 10/19/2026 14:58:44 | 4 | 1.7 |
| 1188 | {ED038DB4-DE38-4784-A6D0-B944A2863A7F} | GR-02 | RX2 | 1 | hmensah |   | Corvid RX2-03318 | 46.904373360 | -114.079653989 | 974.087 | 0.015 | 0.049 | 10/19/2026 15:00:18 | 4 | 1.6 |
| 1189 | {03E0A813-BDC2-4E99-A3D2-E49085EF3430} | GR-03 | INT | 1 | hmensah |   | Integrated (System) Location Provider | 46.913169973 | -114.103914191 | 956.530 | 4.794 | 10.175 | 10/19/2026 15:30:11 |   |   |
| 1190 | {28CE6F24-1064-4D51-86F8-DA3EABE19F58} | GR-03 | S9 | 1 | hmensah |   | Halden S9 40217 | 46.913139674 | -114.103881571 | 970.231 | 0.015 | 0.039 | 10/19/2026 15:31:40 | 4 | 1.4 |
| 1191 | {0AF438D2-9752-4D6A-B51E-8722C21B6092} | GR-03 | RX2 | 1 | hmensah |   | Corvid RX2-03318 | 46.913139422 | -114.103881509 | 970.289 | 0.014 | 0.046 | 10/19/2026 15:32:50 | 4 | 2.0 |
| 1192 | {D2D58443-07F0-42CE-87B3-17D94D1FE09F} | GR-03 | LITE1 | 1 | hmensah |   | Trevane Lite 1 TL1-8846 | 46.913142982 | -114.103897548 | 970.507 | 0.455 | 1.205 | 10/19/2026 15:34:28 | 2 | 9.0 |
| 1193 | {98418117-7906-4596-84F9-794CDD933160} | GR-04 | S9 | 1 | hmensah |   | Halden S9 40217 | 46.912458511 | -114.102947351 | 970.057 | 0.018 | 0.041 | 10/19/2026 15:41:52 | 4 | 1.5 |
| 1194 | {633A50EE-E0F9-4038-AB8F-624FB804D820} | GR-04 | RX2 | 1 | hmensah |   | Corvid RX2-03318 | 46.912458449 | -114.102947466 | 970.061 | 0.017 | 0.051 | 10/19/2026 15:43:41 | 4 | 2.1 |
| 1195 | {6D4B9ADB-EBCD-4F5E-89C1-8070B6D13089} | GR-04 | LITE1 | 1 | hmensah |   | Trevane Lite 1 TL1-8846 | 46.912465914 | -114.102965091 | 969.374 | 0.519 | 1.222 | 10/19/2026 15:45:41 | 2 | 3.0 |
| 1196 | {93B05A04-CD08-4B71-BA66-76B3651C5253} | GR-04 | INT | 1 | hmensah |   | Integrated (System) Location Provider | 46.912468208 | -114.102935927 | 960.016 | 3.877 | 8.550 | 10/19/2026 15:46:55 |   |   |
| 1197 | {2257989F-EF82-4C88-B6CE-D90A71D2AF72} | GR-05 | RX2 | 1 | hmensah |   | Corvid RX2-03318 | 46.841735810 | -114.081139816 | 953.137 | 0.249 | 0.347 | 10/19/2026 16:19:33 | 5 | 2.4 |
| 1198 | {092FDDDF-18F2-441C-9D92-B243E0FD67DD} | GR-05 | LITE1 | 1 | hmensah |   | Trevane Lite 1 TL1-8846 | 46.841743137 | -114.081162291 | 954.811 | 0.826 | 1.598 | 10/19/2026 16:21:03 | 2 | 5.0 |
| 1199 | {420B0EBE-378C-44DC-BEB0-ADF422CEDAFB} | GR-05 | INT | 1 | hmensah |   | Integrated (System) Location Provider | 46.841725371 | -114.081174343 | 956.612 | 7.322 | 12.320 | 10/19/2026 16:22:41 |   |   |
| 1200 | {C76ABF43-6FA8-4DCA-AC0A-E4E2F729B4C8} | GR-05 | S9 | 1 | hmensah |   | Halden S9 40217 | 46.841740861 | -114.081139052 | 953.689 | 0.077 | 0.120 | 10/19/2026 16:24:09 | 4 | 2.3 |
| 1201 | {6BD0638B-4D10-4D8F-9AF0-105BA06C05A1} | GR-06 | LITE1 | 1 | hmensah |   | Trevane Lite 1 TL1-8846 | 46.841215793 | -114.083289329 | 954.883 | 0.980 | 1.861 | 10/19/2026 16:32:53 | 2 | 3.0 |
| 1202 | {92F3277B-62C8-4185-955E-C1A581DAAD10} | GR-06 | INT | 1 | hmensah |   | Integrated (System) Location Provider | 46.841230519 | -114.083316489 | 952.797 | 8.007 | 14.270 | 10/19/2026 16:34:50 |   |   |
| 1203 | {6856E45B-95C7-4AB4-88BA-FAD959D54505} | GR-06 | S9 | 1 | hmensah |   | Halden S9 40217 | 46.841202686 | -114.083285592 | 953.576 | 0.082 | 0.125 | 10/19/2026 16:36:48 | 4 | 2.4 |
| 1204 | {56363B4B-E779-4470-BB7D-AE0495918694} | GR-06 | RX2 | 1 | hmensah |   | Corvid RX2-03318 | 46.841201854 | -114.083286023 | 953.703 | 0.028 | 0.062 | 10/19/2026 16:38:30 | 4 | 1.4 |
| 1205 | {07564931-EDCF-4109-AA6D-5547AE966193} | GR-07 | INT | 1 | hmensah |   | Integrated (System) Location Provider | 46.840132862 | -114.085053706 | 938.177 | 5.211 | 10.110 | 10/19/2026 16:44:52 |   |   |
| 1206 | {9B16F809-FDB1-4F54-8799-7B6BDB3D1150} | GR-07 | S9 | 1 | hmensah |   | Halden S9 40217 | 46.840125746 | -114.085021074 | 953.492 | 0.071 | 0.108 | 10/19/2026 16:46:53 | 4 | 1.0 |
| 1207 | {B2D87D5E-29C0-4596-B210-9307ABD8952C} | GR-07 | RX2 | 1 | hmensah |   | Corvid RX2-03318 | 46.840130165 | -114.085022571 | 953.684 | 0.215 | 0.303 | 10/19/2026 16:50:55 | 5 | 2.1 |
| 1208 | {8AB12C32-F6F2-4F41-938E-504EDC52BDCA} | GR-07 | LITE1 | 1 | hmensah |   | Trevane Lite 1 TL1-8846 | 46.840133646 | -114.085039237 | 954.695 | 1.020 | 1.908 | 10/19/2026 16:52:46 | 2 | 10.0 |
| 1209 | {1AA4B640-91B1-478E-926B-AEAFE79A27E6} | GR-08 | S9 | 1 | hmensah |   | Halden S9 40217 | 46.839610641 | -114.086732322 | 953.143 | 0.074 | 0.116 | 10/19/2026 16:59:35 | 4 | 1.9 |
| 1210 | {A20AB57C-360C-4979-A7CF-94D7B6BCB64F} | GR-08 | RX2 | 1 | hmensah |   | Corvid RX2-03318 | 46.839612087 | -114.086733356 | 953.207 | 0.248 | 0.331 | 10/19/2026 17:03:55 | 5 | 1.7 |
| 1211 | {445FAD2A-92D3-443A-BCF2-49F3D4E441C3} | GR-08 | LITE1 | 1 | hmensah |   | Trevane Lite 1 TL1-8846 | 46.839614775 | -114.086740073 | 953.542 | 1.060 | 1.852 | 10/19/2026 17:05:40 | 2 | 10.0 |
| 1212 | {7B6471E2-103E-43C2-9FDA-F62548F2F8ED} | GR-08 | INT | 1 | hmensah |   | Integrated (System) Location Provider | 46.839603335 | -114.086720251 | 950.947 | 6.680 | 12.320 | 10/19/2026 17:07:02 |   |   |
| 1213 | {7BC73A83-FD63-4D5B-A385-AC4BDA9BF98C} | GR-09 | RX2 | 1 | hmensah |   | Corvid RX2-03318 | 46.825873968 | -113.934679044 | 1194.812 | 1.182 | 1.528 | 10/19/2026 17:39:14 | 2 | 8.0 |
| 1214 | {110D7C25-CCF3-40B3-9815-A3D516A91F39} | GR-09 | LITE1 | 1 | hmensah |   | Trevane Lite 1 TL1-8846 | 46.825874817 | -113.934685641 | 1193.103 | 2.009 | 3.026 | 10/19/2026 17:40:35 | 2 | 4.0 |
| 1215 | {0526EF70-2698-4F4F-A5A8-181B691406BE} | GR-09 | INT | 1 | hmensah |   | Integrated (System) Location Provider | 46.825870201 | -113.934691592 | 1199.678 | 10.337 | 16.480 | 10/19/2026 17:41:54 |   |   |
| 1216 | {6A4A5ED7-C4CF-4B96-AD59-298C4B3C74F7} | GR-09 | S9 | 1 | hmensah |   | Halden S9 40217 | 46.825867003 | -113.934634895 | 1196.439 | 1.222 | 1.490 | 10/19/2026 17:46:14 | 2 | 3.0 |
| 1217 | {9AE085BF-0B50-4A3F-9E71-5C0BDF6DA8E1} | GR-10 | LITE1 | 1 | hmensah |   | Trevane Lite 1 TL1-8846 | 46.825151430 | -113.932529234 | 1210.574 | 2.000 | 3.205 | 10/19/2026 17:54:06 | 2 | 10.0 |
| 1218 | {60B7D02B-0B81-4439-82FA-7B1F9D5200EF} | GR-10 | INT | 1 | hmensah |   | Integrated (System) Location Provider | 46.825176376 | -113.932506605 | 1209.127 | 10.652 | 16.480 | 10/19/2026 17:55:43 |   |   |
| 1219 | {8D04999D-54B9-493C-961C-ADBCB7EBB70C} | GR-10 | S9 | 1 | hmensah |   | Halden S9 40217 | 46.825157571 | -113.932515768 | 1209.080 | 0.790 | 0.923 | 10/19/2026 18:00:47 | 5 | 1.7 |
| 1220 | {47715C45-FB0A-41E3-AC00-7B1BE1830294} | GR-10 | RX2 | 1 | hmensah |   | Corvid RX2-03318 | 46.825137180 | -113.932526615 | 1210.252 | 0.880 | 1.104 | 10/19/2026 18:04:58 | 2 | 9.0 |
| 1221 | {0938233C-FF9E-4840-BC67-523F81633ACF} | GR-11 | INT | 1 | hmensah |   | Integrated (System) Location Provider | 46.824569692 | -113.930284060 | 1213.069 | 15.601 | 22.460 | 10/19/2026 18:14:10 |   |   |
| 1222 | {1BADB4F5-13B4-4A39-81DA-01354F468977} | GR-11 | S9 | 1 | hmensah |   | Halden S9 40217 | 46.824629821 | -113.930273903 | 1226.073 | 0.097 | 0.131 | 10/19/2026 18:16:14 | 4 | 2.3 |
| 1223 | {F2EAD0A8-0808-4F68-891B-A6AD998A0E31} | GR-11 | RX2 | 1 | hmensah |   | Corvid RX2-03318 | 46.824618481 | -113.930282534 | 1225.900 | 1.000 | 1.186 | 10/19/2026 18:20:31 | 2 | 9.0 |
| 1224 | {4AA71C38-686E-40A9-B8AF-8C793287D050} | GR-11 | LITE1 | 1 | hmensah |   | Trevane Lite 1 TL1-8846 | 46.824616942 | -113.930282734 | 1228.485 | 2.564 | 3.565 | 10/19/2026 18:21:45 | 2 | 4.0 |
| 1225 | {B09258CE-27FC-4832-836C-6D2A9C4792DA} | GR-12 | S9 | 1 | hmensah |   | Halden S9 40217 | 46.824017391 | -113.928102873 | 1237.455 | 0.968 | 1.135 | 10/19/2026 18:30:41 | 5 | 1.3 |
| 1226 | {56FE09F7-DE26-445B-BAD9-D3A90ADD12E3} | GR-12 | RX2 | 1 | hmensah |   | Corvid RX2-03318 | 46.824008995 | -113.928103275 | 1236.759 | 0.515 | 0.680 | 10/19/2026 18:35:01 | 5 | 1.3 |
| 1227 | {236955E7-F56A-444E-9C35-D7ED5057326C} | GR-12 | LITE1 | 1 | hmensah |   | Trevane Lite 1 TL1-8846 | 46.823992257 | -113.928101877 | 1239.123 | 1.895 | 2.883 | 10/19/2026 18:36:58 | 2 | 7.0 |
| 1228 | {6072C48F-60B6-4BB1-9C98-DA8AE58B7C6A} | GR-12 | INT | 1 | hmensah |   | Integrated (System) Location Provider | 46.824092694 | -113.927998906 | 1227.046 | 14.524 | 22.460 | 10/19/2026 18:38:52 |   |   |
| 1229 | {62DD8A70-8523-40C4-9EB1-35FA75DD67DE} | GR-09 | LITE1 | 2 | hmensah |   | Trevane Lite 1 TL1-8846 | 46.825854779 | -113.934671235 | 1198.646 | 2.630 | 3.585 | 10/21/2026 14:54:00 | 2 | 8.0 |
| 1230 | {AE541AD6-987C-48BB-9DE8-BCB9A4D5E415} | GR-09 | INT | 2 | hmensah |   | Integrated (System) Location Provider | 46.825855968 | -113.934657833 | 1187.888 | 8.273 | 14.270 | 10/21/2026 14:55:34 |   |   |
| 1231 | {F90EE1F2-9EC0-4609-9A42-36678F2BBBA3} | GR-09 | S9 | 2 | hmensah |   | Halden S9 40217 | 46.825875566 | -113.934653838 | 1194.387 | 0.921 | 1.068 | 10/21/2026 15:00:22 | 5 | 1.5 |
| 1232 | {4573F541-81CC-4265-8FBF-40B8F0CC8DE3} | GR-09 | RX2 | 2 | hmensah |   | Corvid RX2-03318 | 46.825869665 | -113.934668036 | 1194.815 | 0.543 | 0.671 | 10/21/2026 15:05:01 | 5 | 1.7 |
| 1233 | {B732F694-B866-417E-A260-DB3C6E6291D2} | GR-10 | INT | 2 | hmensah |   | Integrated (System) Location Provider | 46.825100550 | -113.932464425 | 1200.644 | 8.810 | 14.270 | 10/21/2026 15:12:23 |   |   |
| 1234 | {6FFC71E4-4D14-475D-AFBA-436B3CD5B001} | GR-10 | S9 | 2 | hmensah |   | Halden S9 40217 | 46.825156568 | -113.932524777 | 1208.130 | 0.807 | 1.094 | 10/21/2026 15:17:15 | 5 | 1.4 |
| 1235 | {4D90F551-8568-4935-821B-8CB9FA50ECD7} | GR-10 | RX2 | 2 | hmensah |   | Corvid RX2-03318 | 46.825139960 | -113.932498577 | 1209.051 | 0.768 | 0.913 | 10/21/2026 15:21:06 | 5 | 2.3 |
| 1236 | {C9D459C5-02EE-40AB-96C2-ADC08C65F067} | GR-10 | LITE1 | 2 | hmensah |   | Trevane Lite 1 TL1-8846 | 46.825133494 | -113.932533458 | 1205.274 | 2.296 | 3.396 | 10/21/2026 15:22:39 | 2 | 6.0 |
| 1237 | {509BBD4D-9478-49A4-BCC9-E97F6A4B3989} | GR-11 | S9 | 2 | hmensah |   | Halden S9 40217 | 46.824635001 | -113.930268492 | 1224.821 | 0.783 | 0.944 | 10/21/2026 15:35:24 | 5 | 1.6 |
| 1238 | {96D60464-9DA4-4F01-A063-63AB05222FB2} | GR-11 | RX2 | 2 | hmensah |   | Corvid RX2-03318 | 46.824632106 | -113.930273636 | 1226.965 | 0.624 | 0.864 | 10/21/2026 15:39:46 | 5 | 1.1 |

… (182 more rows and more columns in the original file)

## vendor\_quotes\_Nov2026.pdf

[Open the file](inputs/vendor_quotes_Nov2026.pdf) · PDF, 5 KB

```
--- page 1 of 3 ---
Palisade Positioning
Spokane, WA
QUOTATION PP-26-1177
Date: November 3, 2026
Prices good through: December 31, 2026
To: Garnet Range Electric Cooperative, Missoula, MT. Attn: Zachary Sanders
Item
Description
Unit price
HS9-STD
Halden S9 multi-band GNSS receiver. Includes 2 batteries, charger, hard
case, 3-year manufacturer warranty
$6,890.00
HS9-PK
Pole kit for S9: 2 m carbon pole, tablet bracket, bipod
$345.00
FRT
Ground freight, per order, any quantity
$45.00
Quantity pricing: 5 or more receivers on one order, 5% off the receiver price on all units. Pole kits are not discounted.
Delivery: 2 to 3 weeks from receipt of PO. Terms: Net 30.
The S9 needs a correction service for RTK. Correction service is not included in this quote.

--- page 2 of 3 ---
Rimrock Instrument Co.
Billings, Montana
Quote # 4482-B
11/04/2026
Expires 12/31/2026
For: Garnet Range Electric Co-op, Missoula
Contact: Zachary Sanders, GIS
Part
Description
Each
RX2-03
Corvid RX2 GNSS receiver, multi-band, 1-year warranty, USB charger, soft
case
$2,795.00
RX2-POLE
2 m pole, tablet mount and bipod
$210.00
RX2-W3
OPTIONAL: extend warranty from 1 year to 3 years, per receiver
$240.00
SHIP
Shipping and insurance, flat, per order
$65.00
8+ receivers: 8% off each receiver. Discount applies to RX2-03 only.
In stock, ships within 5 business days. Net 30.
Network RTK subscription by others.

--- page 3 of 3 ---
LODGEPOLE FIELD TECH
Bozeman, MT
Estimate 20261105-03  |  November 5, 2026  |  Valid to December 31, 2026
Garnet Range Electric Cooperative, Missoula. Requested by Z. Sanders
Description
Price each
Trevane Lite 1 Bluetooth GNSS receiver, L1, SBAS. 2-year warranty, charger included
$1,995.00
Lite 1 pole and tablet bracket set
$165.00
Shipping, one charge per order
$40.00
No quantity discount under 25 units. No subscription needed, the Lite 1 uses free WAAS corrections.
Lead time 10 business days. Payment net 30.
```
