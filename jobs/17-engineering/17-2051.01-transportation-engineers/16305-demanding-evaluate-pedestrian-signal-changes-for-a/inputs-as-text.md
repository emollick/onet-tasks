# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Crash\_Extract\_Field\_Guide.pdf

[Open the file](inputs/Crash_Extract_Field_Guide.pdf) · PDF, 4 KB

```
Crash extract field guide, September 2026
Page 1
Crash extract: field guide
For the file Crash_Extract_LPI_Sites_2017-2026.csv. Deepa Wright, September 2026.
Where it comes from
All crashes within 250 feet of the 16 Round 1 signals, January 1, 2017 to the pull date of September 8, 2026, from the
state crash system. Police departments send their reports to the state electronically. A record shows up here after the
department has sent it and the state has processed it. One row is one report.
2026 records are preliminary and more will arrive. The state closed 2025 in August 2026.
Narratives are in a separate file, Crash_Narratives_NonMotorist.xlsx, matched on CRASH_ID. I requested them for
every record with NM_COUNT of 1 or more.
Fields
Field
Meaning
CRASH_ID
State crash number. First four digits are the year.
AGENCY / AGENCY_RPT
Reporting police department and its own report number.
SITE_ID
Signal the crash was assigned to, LPI-01 to LPI-16. Assigned by location code.
CRASH_DATE, CRASH_TIME,
DAY
When it happened, as reported. 24-hour clock.
ON_STREET, AT_STREET
Street Unit 1 was on and the cross street given by the officer.
DIST_FT
Feet from the intersection, as entered by the officer. 0 = at the intersection or not
entered.
COLL_TYPE
Type of first crash: the first harmful event. Later events in the same crash are not
coded here.
SEVERITY
Worst injury. K = killed, A = suspected serious, B = suspected minor, C = possible, 0 =
none.
INJ_TOTAL
Number of people injured or killed.
NM_COUNT
Number of non-motorists listed in the report: people on foot, on bicycles, or using other
devices.
WEATHER, LIGHT, SURFACE
Conditions.
U1_TYPE, U1_DIR, U1_MANV
Unit 1 vehicle type, direction before the crash, and maneuver. Unit 1 is usually the unit
the officer found at fault.
U2_TYPE, U2_DIR, U2_MANV
Same for the second motor vehicle, if any. Third and later vehicles are not in the
extract.
CAUSE1
Primary contributory cause.
REC_STATUS
FINAL or PRELIM. Every record from a closed year is FINAL.
Record counts
Year
2017
2018
2019
2020
2021
2022
2023
2024
2025
2026
Records
294
237
290
170
209
238
237
216
190
56
With a non-motorist
54
37
69
24
30
35
34
28
22
12
```

## Crash\_Extract\_LPI\_Sites\_2017-2026.csv

[Open the file](inputs/Crash_Extract_LPI_Sites_2017-2026.csv) · CSV table, 449 KB

| CRASH\_ID | AGENCY | AGENCY\_RPT | SITE\_ID | CRASH\_DATE | CRASH\_TIME | DAY | ON\_STREET | AT\_STREET | DIST\_FT | COLL\_TYPE | SEVERITY | INJ\_TOTAL | NM\_COUNT | WEATHER | LIGHT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 20170103813 | CALDER PARK PD | CP17-00701 | LPI-01 | 02/02/2017 | 17:07 | THU | 26TH ST | HARLOW AVE | 0 | REAR END | 0 | 0 | 0 | CLEAR | DAYLIGHT |
| 20170104132 | CALDER PARK PD | CP17-00671 | LPI-01 | 02/04/2017 | 17:07 | SAT | HARLOW AVE | 26TH ST | 0 | PEDESTRIAN | C | 1 | 1 | CLEAR | DAYLIGHT |
| 20170105539 | CALDER PARK PD | CP17-01013 | LPI-01 | 02/19/2017 | 07:35 | SUN | HARLOW AVE | 26TH ST | 90 | REAR END | 0 | 0 | 0 | CLEAR | DAYLIGHT |
| 20170105989 | CALDER PARK PD | CP17-01131 | LPI-01 | 02/25/2017 | 17:42 | SAT | HARLOW AVE | 26TH ST | 0 | REAR END | 0 | 0 | 0 | CLEAR | DAWN/DUSK |
| 20170106307 | CALDER PARK PD | CP17-01150 | LPI-01 | 02/26/2017 | 10:56 | SUN | 26TH ST | HARLOW AVE | 0 | PEDESTRIAN | C | 2 | 1 | CLOUDY/OVERCAST | DAYLIGHT |
| 20170115924 | CALDER PARK PD | CP17-02511 | LPI-01 | 05/12/2017 | 14:18 | FRI | HARLOW AVE | 26TH ST | 0 | PEDESTRIAN | C | 1 | 1 | CLEAR | DAYLIGHT |
| 20170126058 | CALDER PARK PD | CP17-04674 | LPI-01 | 08/10/2017 | 15:02 | THU | HARLOW AVE | 26TH ST | 40 | PARKED MOTOR VEHICLE | 0 | 0 | 0 | CLEAR | DAYLIGHT |
| 20170127184 | CALDER PARK PD | CP17-04396 | LPI-01 | 08/19/2017 | 12:44 | SAT | HARLOW AVE | 26TH ST | 0 | PEDESTRIAN | B | 1 | 1 | CLEAR | DAYLIGHT |
| 20170128880 | CALDER PARK PD | CP17-05490 | LPI-01 | 09/18/2017 | 10:10 | MON | HARLOW AVE | 26TH ST | 20 | PEDESTRIAN | C | 1 | 1 | RAIN | DAYLIGHT |
| 20170129534 | CALDER PARK PD | CP17-05573 | LPI-01 | 09/22/2017 | 23:23 | FRI | HARLOW AVE | 26TH ST | 60 | TURNING | C | 1 | 0 | CLEAR | DARKNESS, LIGHTED ROAD |
| 20170133080 | CALDER PARK PD | CP17-05572 | LPI-01 | 10/20/2017 | 10:05 | FRI | HARLOW AVE | 26TH ST | 0 | REAR END | C | 3 | 0 | CLEAR | DAYLIGHT |
| 20170137071 | CALDER PARK PD | CP17-06473 | LPI-01 | 11/19/2017 | 12:18 | SUN | 26TH ST | HARLOW AVE | 90 | TURNING | 0 | 0 | 0 | CLOUDY/OVERCAST | DAYLIGHT |
| 20170139041 | CALDER PARK PD | CP17-06635 | LPI-01 | 11/27/2017 | 18:15 | MON | 26TH ST | HARLOW AVE | 25 | ANGLE | C | 2 | 0 | CLEAR | DARKNESS, LIGHTED ROAD |
| 20170139281 | CALDER PARK PD | CP17-06343 | LPI-01 | 11/29/2017 | 16:11 | WED | 26TH ST | HARLOW AVE | 0 | TURNING | C | 1 | 0 | CLEAR | DAYLIGHT |
| 20180102093 | CALDER PARK PD | CP18-00346 | LPI-01 | 01/17/2018 | 09:52 | WED | HARLOW AVE | 26TH ST | 130 | TURNING | 0 | 0 | 0 | CLEAR | DAYLIGHT |
| 20180105313 | CALDER PARK PD | CP18-00952 | LPI-01 | 02/16/2018 | 15:07 | FRI | HARLOW AVE | 26TH ST | 40 | ANGLE | 0 | 0 | 0 | CLEAR | DAYLIGHT |
| 20180107567 | CALDER PARK PD | CP18-01504 | LPI-01 | 03/12/2018 | 17:22 | MON | HARLOW AVE | 26TH ST | 25 | TURNING | 0 | 0 | 0 | CLEAR | DAYLIGHT |
| 20180112293 | CALDER PARK PD | CP18-02635 | LPI-01 | 05/11/2018 | 08:03 | FRI | HARLOW AVE | 26TH ST | 25 | REAR END | 0 | 0 | 0 | CLOUDY/OVERCAST | DAYLIGHT |
| 20180112730 | CALDER PARK PD | CP18-02585 | LPI-01 | 05/16/2018 | 14:56 | WED | HARLOW AVE | 26TH ST | 0 | PEDESTRIAN | B | 1 | 1 | CLEAR | DAYLIGHT |
| 20180115056 | CALDER PARK PD | CP18-03268 | LPI-01 | 06/04/2018 | 18:43 | MON | HARLOW AVE | 26TH ST | 10 | REAR END | 0 | 0 | 0 | CLEAR | DAYLIGHT |
| 20180117872 | CALDER PARK PD | CP18-03620 | LPI-01 | 06/21/2018 | 05:24 | THU | 26TH ST | HARLOW AVE | 10 | SIDESWIPE OPP DIR | C | 2 | 0 | CLEAR | DAYLIGHT |
| 20180122339 | CALDER PARK PD | CP18-04443 | LPI-01 | 07/30/2018 | 17:09 | MON | HARLOW AVE | 26TH ST | 40 | OTHER OBJECT | 0 | 0 | 0 | CLEAR | DAYLIGHT |
| 20180122966 | CALDER PARK PD | CP18-04449 | LPI-01 | 08/10/2018 | 20:13 | FRI | HARLOW AVE | 26TH ST | 40 | REAR END | 0 | 0 | 0 | CLEAR | DAWN/DUSK |
| 20180124169 | CALDER PARK PD | CP18-04907 | LPI-01 | 09/02/2018 | 16:33 | SUN | HARLOW AVE | 26TH ST | 40 | ANGLE | 0 | 0 | 0 | CLEAR | DAYLIGHT |
| 20180125382 | CALDER PARK PD | CP18-05367 | LPI-01 | 09/12/2018 | 16:13 | WED | HARLOW AVE | 26TH ST | 130 | ANGLE | 0 | 0 | 0 | CLEAR | DAYLIGHT |
| 20180131051 | CALDER PARK PD | CP18-06227 | LPI-01 | 11/07/2018 | 08:13 | WED | HARLOW AVE | 26TH ST | 5 | PEDESTRIAN | B | 1 | 1 | CLEAR | DAYLIGHT |
| 20180131708 | CALDER PARK PD | CP18-06486 | LPI-01 | 11/20/2018 | 20:16 | TUE | 26TH ST | HARLOW AVE | 0 | SIDESWIPE SAME DIR | 0 | 0 | 0 | CLEAR | DARKNESS, LIGHTED ROAD |
| 20180133140 | CALDER PARK PD | CP18-06559 | LPI-01 | 12/11/2018 | 13:19 | TUE | HARLOW AVE | 26TH ST | 10 | PEDALCYCLIST | 0 | 0 | 1 | CLEAR | DAYLIGHT |
| 20180133182 | CALDER PARK PD | CP18-06934 | LPI-01 | 12/12/2018 | 17:40 | WED | HARLOW AVE | 26TH ST | 25 | TURNING | 0 | 0 | 0 | CLEAR | DARKNESS, LIGHTED ROAD |
| 20180134519 | CALDER PARK PD | CP18-07677 | LPI-01 | 12/31/2018 | 00:51 | MON | HARLOW AVE | 26TH ST | 5 | PEDESTRIAN | C | 2 | 1 | CLEAR | DARKNESS, LIGHTED ROAD |
| 20190102532 | CALDER PARK PD | CP19-00298 | LPI-01 | 01/15/2019 | 07:17 | TUE | HARLOW AVE | 26TH ST | 60 | REAR END | 0 | 0 | 0 | CLEAR | DAYLIGHT |
| 20190102764 | CALDER PARK PD | CP19-00410 | LPI-01 | 01/21/2019 | 08:34 | MON | HARLOW AVE | 26TH ST | 200 | ANGLE | 0 | 0 | 0 | CLEAR | DAYLIGHT |
| 20190105250 | CALDER PARK PD | CP19-00984 | LPI-01 | 02/15/2019 | 14:58 | FRI | HARLOW AVE | 26TH ST | 10 | TURNING | 0 | 0 | 0 | CLOUDY/OVERCAST | DAYLIGHT |
| 20190106688 | CALDER PARK PD | CP19-01293 | LPI-01 | 03/05/2019 | 08:56 | TUE | HARLOW AVE | 26TH ST | 40 | ANGLE | C | 1 | 0 | RAIN | DAYLIGHT |
| 20190110713 | CALDER PARK PD | CP19-01804 | LPI-01 | 04/04/2019 | 21:42 | THU | HARLOW AVE | 26TH ST | 200 | REAR END | 0 | 0 | 0 | CLEAR | DARKNESS, LIGHTED ROAD |
| 20190113610 | CALDER PARK PD | CP19-02369 | LPI-01 | 04/28/2019 | 14:31 | SUN | HARLOW AVE | 26TH ST | 0 | REAR END | 0 | 0 | 0 | RAIN | DAYLIGHT |
| 20190115576 | CALDER PARK PD | CP19-02889 | LPI-01 | 05/17/2019 | 18:06 | FRI | HARLOW AVE | 26TH ST | 90 | TURNING | 0 | 0 | 0 | CLEAR | DAYLIGHT |
| 20190119801 | CALDER PARK PD | CP19-03575 | LPI-01 | 06/19/2019 | 15:22 | WED | 26TH ST | HARLOW AVE | 25 | SIDESWIPE SAME DIR | 0 | 0 | 0 | CLOUDY/OVERCAST | DAYLIGHT |
| 20190125074 | CALDER PARK PD | CP19-04317 | LPI-01 | 08/15/2019 | 07:21 | THU | HARLOW AVE | 26TH ST | 130 | TURNING | 0 | 0 | 0 | CLEAR | DAYLIGHT |
| 20190126540 | CALDER PARK PD | CP19-05053 | LPI-01 | 08/28/2019 | 17:45 | WED | HARLOW AVE | 26TH ST | 15 | PEDESTRIAN | B | 1 | 1 | CLEAR | DAYLIGHT |
| 20190127880 | CALDER PARK PD | CP19-04825 | LPI-01 | 09/10/2019 | 17:37 | TUE | HARLOW AVE | 26TH ST | 0 | PARKED MOTOR VEHICLE | 0 | 0 | 0 | CLEAR | DAYLIGHT |
| 20190130190 | CALDER PARK PD | CP19-05488 | LPI-01 | 10/01/2019 | 11:45 | TUE | HARLOW AVE | 26TH ST | 90 | REAR END | C | 1 | 0 | CLOUDY/OVERCAST | DAYLIGHT |
| 20190130506 | CALDER PARK PD | CP19-05489 | LPI-01 | 10/01/2019 | 22:27 | TUE | HARLOW AVE | 26TH ST | 90 | TURNING | 0 | 0 | 0 | CLEAR | DARKNESS, LIGHTED ROAD |
| 20190132477 | CALDER PARK PD | CP19-05742 | LPI-01 | 10/14/2019 | 17:57 | MON | HARLOW AVE | 26TH ST | 10 | PEDESTRIAN | B | 1 | 1 | CLEAR | DAYLIGHT |
| 20190134451 | CALDER PARK PD | CP19-06234 | LPI-01 | 10/23/2019 | 19:24 | WED | HARLOW AVE | 26TH ST | 200 | REAR END | 0 | 0 | 0 | RAIN | DARKNESS, LIGHTED ROAD |
| 20190134966 | CALDER PARK PD | CP19-06252 | LPI-01 | 10/24/2019 | 17:38 | THU | HARLOW AVE | 26TH ST | 0 | REAR END | 0 | 0 | 0 | CLEAR | DAYLIGHT |
| 20200104934 | CALDER PARK PD | CP20-01293 | LPI-01 | 03/08/2020 | 17:07 | SUN | HARLOW AVE | 26TH ST | 60 | REAR END | 0 | 0 | 0 | CLEAR | DAYLIGHT |
| 20200109374 | CALDER PARK PD | CP20-02562 | LPI-01 | 05/13/2020 | 03:08 | WED | HARLOW AVE | 26TH ST | 10 | REAR END | 0 | 0 | 0 | CLEAR | DARKNESS, LIGHTED ROAD |
| 20200109701 | CALDER PARK PD | CP20-02851 | LPI-01 | 05/14/2020 | 13:45 | THU | HARLOW AVE | 26TH ST | 130 | REAR END | 0 | 0 | 0 | CLEAR | DAYLIGHT |
| 20200111793 | CALDER PARK PD | CP20-03115 | LPI-01 | 06/11/2020 | 13:01 | THU | HARLOW AVE | 26TH ST | 0 | REAR END | 0 | 0 | 0 | CLEAR | DAYLIGHT |
| 20200112959 | CALDER PARK PD | CP20-03585 | LPI-01 | 06/27/2020 | 17:00 | SAT | HARLOW AVE | 26TH ST | 0 | SIDESWIPE SAME DIR | 0 | 0 | 0 | CLEAR | DAYLIGHT |
| 20200114142 | CALDER PARK PD | CP20-03984 | LPI-01 | 07/17/2020 | 18:31 | FRI | 26TH ST | HARLOW AVE | 0 | REAR END | B | 1 | 0 | CLEAR | DAYLIGHT |
| 20200117986 | CALDER PARK PD | CP20-05365 | LPI-01 | 09/11/2020 | 20:12 | FRI | 26TH ST | HARLOW AVE | 10 | PEDALCYCLIST | 0 | 0 | 1 | CLEAR | DARKNESS, LIGHTED ROAD |
| 20200121003 | CALDER PARK PD | CP20-05697 | LPI-01 | 10/25/2020 | 16:09 | SUN | HARLOW AVE | 26TH ST | 0 | PEDALCYCLIST | 0 | 0 | 1 | RAIN | DAYLIGHT |
| 20200121762 | CALDER PARK PD | CP20-06174 | LPI-01 | 11/03/2020 | 19:26 | TUE | HARLOW AVE | 26TH ST | 10 | PEDALCYCLIST | B | 1 | 1 | CLEAR | DARKNESS, LIGHTED ROAD |
| 20200122507 | CALDER PARK PD | CP20-06692 | LPI-01 | 11/13/2020 | 08:04 | FRI | HARLOW AVE | 26TH ST | 210 | PEDESTRIAN | C | 1 | 1 | CLEAR | DAYLIGHT |
| 20200124519 | CALDER PARK PD | CP20-07198 | LPI-01 | 12/07/2020 | 14:42 | MON | HARLOW AVE | 26TH ST | 0 | REAR END | 0 | 0 | 0 | SNOW | DAYLIGHT |
| 20200125670 | CALDER PARK PD | CP20-07428 | LPI-01 | 12/18/2020 | 23:24 | FRI | HARLOW AVE | 26TH ST | 0 | PEDESTRIAN | C | 2 | 1 | CLEAR | DARKNESS, LIGHTED ROAD |
| 20210104745 | CALDER PARK PD | CP21-01062 | LPI-01 | 02/22/2021 | 15:03 | MON | HARLOW AVE | 26TH ST | 10 | TURNING | 0 | 0 | 0 | CLOUDY/OVERCAST | DAYLIGHT |

… (2,078 more rows and more columns in the original file)

## Crash\_Narratives\_NonMotorist.xlsx

[Open the file](inputs/Crash_Narratives_NonMotorist.xlsx) · Excel workbook, 42 KB

**Sheet: Narratives**

| CRASH\_ID | SITE\_ID | CRASH\_DATE | AGENCY\_RPT | OFFICER | NARRATIVE |
|---|---|---|---|---|---|
| 20170100927 | LPI-06 | 2017-01-10 | MH17-00208 | 152 | V1 WAS EB ON GRANDON AVE BEHIND A BUS. WHEN THE BUS CLEARED, V1 WENT LEFT ON STATION ST AND THE FRONT BUMPER CONTACTED THE PED ABOUT MID-CROSSWALK. PED HAD A CUT TO THE FOREHEAD, TREATED BY THE FIRE DEPARTMENT. NO CITATIONS ISSUED AT THIS TIME. |
| 20170102846 | LPI-09 | 2017-01-25 | B17-00511 | 136 | R/O responded to a crash at Belden Rd and Ridge St. Pedestrian is a 47 year old female. Vehicle 1 was eastbound on Belden Rd proceeding through the intersection on a green signal when the pedestrian walked into the east crosswalk against the signal and was struck. Witness at the corner gave the … |
| 20170102953 | LPI-06 | 2017-01-29 | MH17-00611 | 226 | V1 WAS STOPPED AT THE RED ON EB GRANDON AVE OVER THE CROSSWALK LINES. DRIVER BACKED UP TO CLEAR THE CROSSWALK AND STRUCK THE PED WHO WAS PASSING BEHIND V1. PED: FEMALE, 83. PED HAD A HEAD INJURY AND WAS TRANSPORTED TO THE TRAUMA CENTER. |
| 20170104132 | LPI-01 | 2017-02-04 | CP17-00671 | 371 | Pedestrian: female, 36. Driver of Unit 1 related he was northbound on Harlow Ave, fell asleep for a second, and went through the light. Pedestrian was in the south crosswalk. Language line was used for the pedestrian's statement. Pedestrian complained of soreness and said she would see her own … |
| 20170104199 | LPI-16 | 2017-02-07 | EM17-00804 | 207 | Ped was about two thirds of the way across Fullerby Ave. U1 came from s/b Sayer Ave, A-pillar may have blocked the driver's view, and the left front corner hit the ped in the east xwalk. No camera at this location. Ped complained of leg pain and refused transport. |
| 20170104959 | LPI-06 | 2017-02-16 | MH17-00993 | 340 | PED: FEMALE, 29. V1 WAS EB ON GRANDON AVE APPROACHING STATION ST W/ THE SUN LOW. DRIVER DID NOT SEE THE SIGNAL WAS RED UNTIL HE WAS IN THE INTER. PED WAS STRUCK NEAR THE CENTER LINE IN THE WEST CROSSWALK. DRIVER WAS CITED AND GIVEN A COURT DATE. PED COMPLAINED OF LEG PAIN AND REFUSED TRANSPORT. |
| 20170106307 | LPI-01 | 2017-02-26 | CP17-01150 | 227 | Unit 1 came up the curb lane on 26th St, did not slow for the corner, and struck the pedestrian in the south crosswalk as he headed southbound. Pedestrian: male, 52. Pedestrian complained of soreness and said he would see his own doctor. |
| 20170106350 | LPI-12 | 2017-02-26 | EM17-01099 | 207 | U1 w/b on Fullerby Ave braked hard for the ped in the xwalk and was hit from behind by U2. Ped was not touched by either unit, and walked over to check on the drivers. Driver of U1 had neck pain. |
| 20170107564 | LPI-08 | 2017-03-16 | MH17-01441 | 290 | BICYCLIST WAS RIDING THE WRONG WAY ON THACKERAY RD. V1 PULLED UP TO THE STOP LINE ON LATHROP ST AND THE BICYCLE STRUCK THE FRONT OF V1. BICYCLIST HAD SCRAPES TO THE ARM AND LEG. |
| 20170108108 | LPI-13 | 2017-03-21 | EM17-01528 | 210 | Two vehicles were headed from Fullerby Ave onto s/b Norwell Ave back to back. The first one missed the ped. U1 was the second one and did not. Ped had a swollen ankle and scraped hands. Store video was requested. |
| 20170108587 | LPI-03 | 2017-03-23 | CP17-01576 | 283 | Two vehicles were headed from Mannering Rd onto westbound 26th St back to back. The first one missed the pedestrian. Unit 1 was the second one and did not. Pedestrian: male, 71. Pedestrian had a cut to the forehead, treated by the fire department. Store video was requested. |
| 20170109639 | LPI-08 | 2017-03-30 | MH17-01704 | 378 | V1 WAS STOPPED AT THE LIGHT ON THACKERAY RD. BICYCLIST RODE BETWEEN V1 AND THE CURB, CLIPPED THE MIRROR AND FELL. BICYCLIST COMPLAINED OF PAIN. DRIVER OF V1 REMAINED ON SCENE. |
| 20170110058 | LPI-14 | 2017-04-03 | LG17-01872 | 200 | Unit #1 was westbound on Linden Ave and stopped for one pedestrian, then continued northbound and struck a second pedestrian who was a few steps behind the first in the north crosswalk. Struck pedestrian complained of back pain, checked by paramedics and released. Unit #1 remained on scene. |
| 20170111292 | LPI-06 | 2017-04-14 | MH17-02080 | 378 | TWO PEDS WERE CROSSING STATION ST TOGETHER AGAINST THE LIGHT. ONE TURNED AROUND AND RAN BACK. THE OTHER WAS STRUCK BY V1, WHICH WAS NB IN THE LEFT LANE. PED: FEMALE, 14. STRUCK PED HAD A SWOLLEN ANKLE AND SCRAPED HANDS. |
| 20170111712 | LPI-10 | 2017-04-15 | B17-02011 | 171 | The pedestrian was crossing Belden Rd on the east side of the intersection with the walk signal. Vehicle 1 came from Forest Ave on a green ball, cut the corner and knocked the pedestrian down. Pedestrian is a 61 year old female. Pedestrian was transported by ambulance with a broken leg. Language … |
| 20170111916 | LPI-13 | 2017-04-16 | EM17-02129 | 210 | Ped: male, 16. U1 was in the intersection waiting to go left from s/b Norwell Ave. The light changed to yellow, U1 accelerated to clear the intersection and struck the ped in the east xwalk. Ped was transported by ambulance with a broken leg. |
| 20170112702 | LPI-16 | 2017-04-20 | EM17-02326 | 100 | U1 turned left off Fullerby Ave into the bank driveway and struck the ped who was walking past on the sidewalk. Driver said she was looking at the drive-up lane. |
| 20170114613 | LPI-15 | 2017-04-30 | EM17-02288 | 185 | Ped is a 19 year old male. U1 ran the red on n/b Palmira Ave at a high rate of speed. Ped was in the north xwalk with the walk signal. Witness at the gas station right on the corner got a partial plate. Ped complained of back pain, checked by paramedics and released. |
| 20170115547 | LPI-02 | 2017-05-09 | CP17-02727 | 180 | Unit 1 and Unit 2 both were going right from eastbound 31st St side by side. Units sideswiped in the turn. Unit 1 then ran wide and hit a teenager who was in the south crosswalk on Harlow Ave. Teenager had a bruised shoulder and was released to his mother. |
| 20170115778 | LPI-07 | 2017-05-10 | MH17-02601 | 226 | V1 WAS NB ON WESLEY ST W/ A GREEN LIGHT. BICYCLIST RODE OFF THE SIDEWALK INTO THE SOUTH CROSSWALK AGAINST THE SIGNAL AND WAS STRUCK. BICYCLIST COMPLAINED OF PAIN. BICYCLE WAS NOT RIDEABLE. |
| 20170115924 | LPI-01 | 2017-05-12 | CP17-02511 | 230 | Witness stated the light had just turned green for Harlow Ave and the pedestrian was still in the roadway. Unit 1 started forward from the stop line and struck the pedestrian. Pedestrian complained of back pain, checked by paramedics and released. |
| 20170117081 | LPI-08 | 2017-05-25 | MH17-02764 | 378 | BICYCLIST WAS CROSSING THACKERAY RD W/ THE LIGHT. V1 WAS NB AND RAN THE RED, STRIKING THE FRONT WHEEL OF THE BICYCLE. BICYCLIST HAD SCRAPES TO THE ARM AND LEG. DRIVER OF V1 REMAINED ON SCENE. |
| 20170119723 | LPI-12 | 2017-06-20 | EM17-03265 | 164 | Officers observed the ped lying in the north xwalk. Driver of U1 said she was looking at oncoming cars and never saw anyone until she was already heading n/b. Ped had abrasions to the knee and elbow and was transported. No camera at this location. |
| 20170121079 | LPI-14 | 2017-06-26 | LG17-03378 | 200 | Bicyclist was riding across Depot Rd in the crosswalk with the walk signal when Unit #1 turned into his path. Bicyclist transported with a broken collarbone. No helmet. |
| 20170122124 | LPI-03 | 2017-07-10 | CP17-04028 | 126 | Unit 1 was westbound on 26th St. Pedestrian left the median and was struck in the west crosswalk. Pedestrian said the walk light ran out before she could get all the way over. Pedestrian: female, 78. Pedestrian complained of back pain, checked by paramedics and released. Language line was used for … |
| 20170122175 | LPI-07 | 2017-07-11 | MH17-03663 | 290 | TWO VEHS WERE HEADED FROM GRANDON AVE ONTO SB WESLEY ST BACK TO BACK. THE FIRST ONE MISSED THE PED. V1 WAS THE SECOND ONE AND DID NOT. PED IS AN 83 YEAR OLD FEMALE. PED HAD ABRASIONS TO THE KNEE AND ELBOW AND WAS TRANSPORTED. PED'S STATEMENT WAS TAKEN AT THE HOSPITAL. |
| 20170122744 | LPI-10 | 2017-07-14 | B17-04105 | 327 | Pedestrian is a 31 year old male. Pedestrian stated he had the walk sign and was halfway across Forest Ave when a car coming off Belden Rd hit him on his left side. Driver of Vehicle 1 stated the sun was in his eyes as he came around. Pedestrian complained of leg pain and refused transport. |
| 20170123090 | LPI-03 | 2017-07-15 | CP17-04134 | 126 | Bicyclist stated he was going through the intersection on Mannering Rd and the light turned yellow. Unit 1 started on green from 26th St and contacted the bicycle. No injury. No helmet. |
| 20170123905 | LPI-13 | 2017-07-21 | EM17-04041 | 210 | U1 was making a right turn from e/b Fullerby Ave. Bicyclist was riding on the sidewalk, entered the xwalk at speed and hit the right front door. Bicyclist had scrapes to the arm and leg. |
| 20170124153 | LPI-11 | 2017-07-21 | B17-04055 | 136 | R/O was dispatched to Ridge St and Cermont Rd. Vehicle 1 was eastbound on Ridge St proceeding through the intersection on a green signal when the pedestrian walked into the west crosswalk against the signal and was struck. Pedestrian transported with a suspected fractured hip. Witness at the corner … |
| 20170124238 | LPI-07 | 2017-07-22 | MH17-04267 | 290 | OCCURRED IN THE LOT OF THE FAST FOOD RESTAURANT AT GRANDON AVE AND WESLEY ST. PED WAS WALKING UP TO THE WINDOW AND V1 ROLLED OVER HIS FOOT IN THE DRIVE-THROUGH LANE. BOOT WAS DAMAGED, NO INJURY. |
| 20170126119 | LPI-08 | 2017-08-11 | MH17-04472 | 227 | V1 WAS SB ON THACKERAY RD AND FAILED TO STOP FOR THE RED LIGHT. THE PED WAS CROSSING THACKERAY RD IN THE SOUTH CROSSWALK AND WAS STRUCK BY THE RIGHT FRONT OF V1. V1 REMAINED ON SCENE. PED HAD VISIBLE BRUISING TO THE HIP AND WAS TAKEN TO THE HOSPITAL BY AMBULANCE. |
| 20170127093 | LPI-04 | 2017-08-17 | CP17-04587 | 230 | Pedestrian stated he had the walk sign and was halfway across 22nd Pl when a car coming off Oakhurst Ave hit him on his left side. Driver of Unit 1 stated the sun was in her eyes as she came around. Language line was used for the pedestrian's statement. Pedestrian had a swollen ankle and scraped … |
| 20170127184 | LPI-01 | 2017-08-19 | CP17-04396 | 371 | Pedestrian: male, 17. Officers observed the pedestrian lying in the west crosswalk. Driver of Unit 1 said he was looking at oncoming cars and never saw anyone until he was already heading westbound. Witness at the corner gave the same account. Pedestrian had visible bruising to the hip and was … |
| 20170128880 | LPI-01 | 2017-09-18 | CP17-05490 | 114 | Driver of Unit 1 related he had a green light on Harlow Ave and was heading westbound on 26th St when he felt a thump on the passenger side. Pedestrian was in the crosswalk with the walk signal. Pedestrian: male, 16. Pedestrian complained of back pain, checked by paramedics and released. |
| 20170130990 | LPI-07 | 2017-10-01 | MH17-05207 | 340 | PED WAS PUSHING A STROLLER OVER WESLEY ST W/ THE LIGHT. V1 WAS TURNING LEFT FROM WB GRANDON AVE AND STOPPED W/ ITS BUMPER AGAINST THE PED'S LEG. INFANT WAS NOT HURT. PED: FEMALE, 78. PED HAD VISIBLE BRUISING TO THE HIP AND WAS TAKEN TO THE HOSPITAL BY AMBULANCE. PED'S STATEMENT WAS TAKEN AT THE … |
| 20170131199 | LPI-10 | 2017-10-05 | B17-05842 | 193 | R/O was dispatched to Belden Rd and Forest Ave. Vehicle 1 pulled over to the curb on Belden Rd near the corner and a bicyclist who was westbound behind it ran into the rear bumper. Bicyclist had scrapes to the arm and leg. No helmet. |
| 20170131499 | LPI-16 | 2017-10-06 | EM17-05580 | 185 | U1 was s/b and moved to the curb lane to go onto w/b Fullerby Ave. The ped entered the west xwalk at the same time. Both had a green indication per witness. U1 pulled to the right curb and driver called 911. Ped had visible bruising to the hip and was taken to the hospital by ambulance. |
| 20170132035 | LPI-14 | 2017-10-13 | LG17-06010 | 200 | Unit #1 was stopped at the red light on northbound Depot Rd. Driver looked left for a break in traffic, then rolled forward to go eastbound on Linden Ave. The pedestrian had just stepped off the curb on the driver's right and was struck. Driver of Unit #1 was issued a citation for failure to yield. … |
| 20170132670 | LPI-06 | 2017-10-17 | MH17-05804 | 106 | PED IS A 44 YEAR OLD MALE. DRIVER OF V1 RELATED HE WAS SB ON STATION ST, FELL ASLEEP FOR A SECOND, AND WENT THROUGH THE LIGHT. PED WAS IN THE SOUTH CROSSWALK. LANGUAGE LINE WAS USED FOR THE PED'S STATEMENT. PED COMPLAINED OF SORENESS AND SAID HE WOULD SEE HIS OWN DOCTOR. |
| 20170133655 | LPI-15 | 2017-10-26 | EM17-06283 | 210 | Driver of U1 said he was following the car ahead of him from e/b Norwell Ave onto Palmira Ave. Driver did not check the north xwalk. Ped was struck on the hip. Ped: female, 17. Ped complained of back pain, checked by paramedics and released. Driver of U1 showed no signs of impairment. |
| 20170134287 | LPI-03 | 2017-10-30 | CP17-06063 | 157 | Unit 1 was in the intersection waiting to go left from eastbound 26th St. The light changed to yellow, Unit 1 accelerated to clear the intersection and struck the pedestrian in the north crosswalk. Store video was requested. No injury reported. |
| 20170134536 | LPI-15 | 2017-11-01 | EM17-06100 | 207 | U1 was making a right turn from n/b Palmira Ave. Bicyclist was riding on the sidewalk, entered the xwalk at speed and hit the right front door. Bicyclist had scrapes to the arm and leg. No helmet. |
| 20170135179 | LPI-05 | 2017-11-08 | MH17-06240 | 227 | TWO VEHS WERE HEADED FROM GRANDON AVE ONTO NB LATHROP ST BACK TO BACK. THE FIRST ONE MISSED THE PED. V1 WAS THE SECOND ONE AND DID NOT. PED IS A 71 YEAR OLD MALE. PED COMPLAINED OF BACK PAIN, CHECKED BY PARAMEDICS AND RELEASED. WITNESS AT THE CORNER GAVE THE SAME ACCOUNT. |
| 20170135279 | LPI-05 | 2017-11-10 | MH17-06280 | 340 | PED: MALE, 29. V1 WAS EB ON GRANDON AVE PROCEEDING THROUGH THE INTER ON A GREEN SIGNAL WHEN THE PED WALKED INTO THE EAST CROSSWALK AGAINST THE SIGNAL AND WAS STRUCK. PED HAD A CUT TO THE FOREHEAD, TREATED BY THE FIRE DEPARTMENT. |
| 20170135418 | LPI-09 | 2017-11-11 | B17-06311 | 181 | Vehicle 1 was turning right into the grocery store entrance from Belden Rd. Pedestrian was crossing the entrance and was struck on the hand by the mirror. |
| 20170136444 | LPI-12 | 2017-11-16 | EM17-06731 | 207 | U1 was w/b on Fullerby Ave and stopped for one ped, then continued n/b and struck a second ped who was a few steps behind the first in the north xwalk. Ped is a 31 year old female. Struck ped complained of soreness and said she would see her own doctor. Driver of U1 showed no signs of impairment. |
| 20170136518 | LPI-05 | 2017-11-10 | MH17-06734 | 290 | LATE REPORT. SUBJECT STATES HE WAS THE PED STRUCK AT GRANDON AVE AND LATHROP ST ON 11/10 AND THAT THE FIRST OFFICER DID NOT LIST HIS CUTS AND BRUISES. SAME VEH AND DRIVER AS LISTED BY THE FIRST OFFICER. PED IS A 29 YEAR OLD MALE. |
| 20170136870 | LPI-06 | 2017-11-18 | MH17-06124 | 393 | PED WAS CROSSING STATION ST AND HAD REACHED THE LAST LANE. V1 CAME UP NB ON THE RIGHT SIDE OF STOPPED TRAFFIC, DID NOT SEE WHY THE OTHERS WERE STOPPED, AND HIT THE PED IN THE SOUTH CROSSWALK. PED IS A 12 YEAR OLD MALE. PED COMPLAINED OF BACK PAIN, CHECKED BY PARAMEDICS AND RELEASED. NO CAMERA AT … |
| 20170138599 | LPI-02 | 2017-11-26 | CP17-06612 | 283 | Pedestrian had the walk signal and was crossing 31st St. Unit 1 was southbound on Harlow Ave in the left turn bay, got the gap it was waiting for, and struck the pedestrian with the driver side mirror. Pedestrian had abrasions to the knee and elbow and was transported. Pedestrian's statement was … |
| 20170139481 | LPI-13 | 2017-11-30 | EM17-07021 | 102 | Ride share passenger stepped out of U2 at the curb on Fullerby Ave. U2 then rolled back over her foot. Passenger declined transport. |
| 20170141271 | LPI-09 | 2017-12-13 | B17-06606 | 181 | A vehicle in the right turn lane had stopped and waved the pedestrian across. Vehicle 1 was eastbound in the next lane, continued straight and struck the pedestrian as he came out from in front of the stopped vehicle. Pedestrian's statement was taken at the hospital. Pedestrian had visible bruising … |
| 20170142434 | LPI-05 | 2017-12-26 | MH17-07565 | 106 | PED IS A 27 YEAR OLD FEMALE. DRIVER OF V1 SAID SHE WAS FOLLOWING THE CAR AHEAD OF HER FROM WB GRANDON AVE ONTO LATHROP ST. DRIVER DID NOT CHECK THE SOUTH CROSSWALK. PED WAS STRUCK ON THE HIP. PHOTOS TAKEN. PED HAD A CUT TO THE FOREHEAD, TREATED BY THE FIRE DEPARTMENT. |
| 20170143248 | LPI-05 | 2017-12-30 | MH17-07660 | 152 | V1 WAS STOPPED AT THE RED LIGHT ON SB LATHROP ST. DRIVER LOOKED LEFT FOR A BREAK IN TRAFFIC, THEN ROLLED FORWARD TO GO WB ON GRANDON AVE. THE PED HAD JUST STEPPED OFF THE CURB ON THE DRIVER'S RIGHT AND WAS STRUCK. PED IS A 31 YEAR OLD MALE. NO INJURY REPORTED. DRIVER WAS CITED AND GIVEN A COURT … |
| 20180101545 | LPI-03 | 2018-01-07 | CP18-00151 | 371 | The pedestrian was crossing Mannering Rd on the north side of the intersection with the walk signal. Unit 1 came from 26th St on a green ball, cut the corner and knocked the pedestrian down. Pedestrian is a 55 year old female. Pedestrian complained of leg pain and refused transport. Unit 1 pulled … |
| 20180103548 | LPI-10 | 2018-01-28 | B18-00544 | 181 | R/O arrived at Belden Rd and Forest Ave and spoke with the parties. Two pedestrians were crossing Belden Rd together against the light. One turned around and ran back. The other was struck by Vehicle 1, which was westbound in the left lane. Pedestrian is a 38 year old male. Struck pedestrian … |
| 20180103661 | LPI-15 | 2018-01-28 | EM18-00597 | 207 | Driver of U1 adv she had a green light on Palmira Ave and was heading w/b on Norwell Ave when she felt a thump on the passenger side. Ped was in the xwalk with the walk signal. Ped: male, 78. Ped complained of soreness and said he would see his own doctor. |
| 20180104748 | LPI-07 | 2018-02-10 | MH18-00870 | 106 | DRIVER OF V1 SAID HE WAS FOLLOWING THE CAR AHEAD OF HIM FROM WB GRANDON AVE ONTO WESLEY ST. DRIVER DID NOT CHECK THE SOUTH CROSSWALK. PED WAS STRUCK ON THE HIP. PED IS A 41 YEAR OLD FEMALE. PED HAD ABRASIONS TO THE KNEE AND ELBOW AND WAS TRANSPORTED. NO CAMERA AT THIS LOCATION. |
| 20180106206 | LPI-11 | 2018-02-28 | B18-01246 | 308 | Vehicle 1 was stopped for the red on southbound Cermont Rd, first in line. Vehicle 2 did not slow down and hit Vehicle 1 from behind. Vehicle 1 was pushed into the north crosswalk and contacted a woman who was crossing in front of it. Woman was knocked to the ground. Driver of Vehicle 2 said his … |

… (286 more rows in the original file)

## Fwd\_Cermont\_and\_Ridge.eml

[Open the file](inputs/Fwd_Cermont_and_Ridge.eml) · email, 1 KB

```
From: Raul Evans <revans@galewoodmayors.org>
To: Transportation staff <transportation@galewoodmayors.org>
Date: Fri, 16 Oct 2026 08:47:12 -0500
Subject: Fwd: Cermont and Ridge

Parking this in the LPI folder. Told her we'd get back to her.

Raul

---------- Forwarded message ----------
From: Heather Abernathy <habernathy@villageofbrantwood.org>
Date: Thu, Oct 15, 2026 at 4:12 PM
Subject: Cermont and Ridge
To: Raul Evans <revans@galewoodmayors.org>

Hi Raul,

Trustees have asked me twice now about the woman who was killed at Cermont
and Ridge in November 2024. They approved the LPI there in 2022 and they
want to know why it didn't help. We also got a records request last month
from a law firm representing the family, asking for anything we have on
that signal.

I'm told your final report is coming out. Could you send me a paragraph I
can read at our board meeting on the 27th? Something like: the LPI was
put in August 2022, it was running as designed, and these are still a
good idea overall. If the report gets into that crash I'd like to know
what it says before it goes in a public packet.

Thanks,
Heather

Heather Abernathy
Village Manager, Village of Brantwood
```

## Interim\_Results\_Memo\_2025-10.docx

[Open the file](inputs/Interim_Results_Memo_2025-10.docx) · Word document, 37 KB

#### Memo: LPI interim results

To: Transportation Committee, Mayor Barbara Carlson, chair  
From: Elijah Stevens, planning liaison  
Date: October 6, 2025  
Re: Safer Crossings Round 1, interim results

**Leading pedestrian intervals have cut pedestrian crashes in half at our 16 Round 1 signals.**

Before the project, in 2017 through 2019, the 16 signals averaged 2.8 pedestrian crashes per signal per year. From completion through the end of 2024 they averaged 1.4. That is a drop of 50 percent.

|                             | **Before (2017-2019)** | **After (completion to 12/2024)** |
|-----------------------------|------------------------|-----------------------------------|
| Pedestrian crashes          | 136                    | 50                                |
| Signal-months               | 576                    | 422                               |
| Crashes per signal per year | 2.83                   | 1.42                              |
| Change                      |                        | -50%                              |

##### How it was done

Crashes are records with collision type PEDESTRIAN in the state file at each signal. The after period starts the month after the LPI complete date on the site list and includes all 16 signals. There was no time to read narratives for this memo; the final report will do that.

##### Other points

- One pedestrian was killed in the after period, at Cermont and Ridge in Brantwood in November 2024. One was killed in the before period, at Belden and Forest in 2018.

- All five villages report that the LPIs are popular with residents. Marlow Heights had some complaints about left turn queues on Grandon.

- If the committee wants a Round 2, staff can bring a candidate list in 2026.

## LPI\_Evaluation\_Plan\_2021-11.docx

[Open the file](inputs/LPI_Evaluation_Plan_2021-11.docx) · Word document, 38 KB

#### Safer Crossings Round 1: evaluation plan for leading pedestrian intervals

Galewood Corridor Council of Mayors  
Adopted by the Transportation Committee November 18, 2021. Prepared by Elijah Stevens, planning liaison.

##### 1. What we are doing

Round 1 puts a leading pedestrian interval (LPI) at 16 signalized intersections in Calder Park, Marlow Heights, Brantwood, Eastmoor and Linden Grove. The walk signal comes on 5 or 6 seconds before the parallel green so that people are out in the crosswalk before drivers start to turn. Work is by the Council's signal contractor, Tri-Lakes Signal Service, under a state safety grant. Installation is expected to run from spring 2022 to spring 2023.

##### 2. How the 16 were picked

We ranked the signals in the five municipalities by pedestrian crashes in 2017, 2018 and 2019 and worked down the list. Signals with controllers too old to run an LPI were passed over. LPI-04, LPI-08 and LPI-16 ranked lower and were added to fill gaps along a corridor. The ranking used the coded crash type in the state file.

##### 3. Definitions

These were agreed with the five police departments and public works directors. The state crash file is a starting point. Where the coded fields and the officer's narrative disagree, the narrative governs.

- **Pedestrian.** A person on foot, or using a wheelchair or other mobility device, or walking alongside a bicycle, scooter or cart. A person riding a bicycle, scooter, skateboard or moped is not a pedestrian.

- **Pedestrian crash.** A crash in which a motor vehicle touches a pedestrian who is crossing, or waiting to cross or walking, at the intersection: in a crosswalk, inside the intersection, or on the corner. It counts whether the pedestrian was the first thing hit or a later one, and whether or not anyone was hurt. A vehicle that strikes a bicycle or cart the pedestrian is walking with has struck the pedestrian.

- **Not counted.** Parking lots, driveways and alleys; people crossing mid-block; people getting into, out of or loading a parked or stopped vehicle; events with no contact between a vehicle and the pedestrian; and crashes that happened at some other intersection. These are left out even when the file places them at the signal.

- **Turning-vehicle pedestrian crash.** A pedestrian crash in which the vehicle that struck the pedestrian was turning left or right, or making a U-turn, at the intersection. Right on red is included. It still counts as turning if the turning vehicle touched another vehicle first.

- **One crash, one count.** A crash reported more than once is counted once.

##### 4. Measures

Primary: pedestrian crashes at the treated intersections, all severities.

Secondary: turning-vehicle pedestrian crashes. This is the kind of crash an LPI is meant to prevent.

Vehicle-only crashes are not part of the evaluation. They come along in the crash file because that is how the state delivers it. Severity will be described but not tested; the numbers will be too small.

##### 5. Before and after

The before period starts January 1, 2017. Periods are counted in whole calendar months. A month is "before" if it ends before the LPI first goes into operation at that intersection. A month is "after" if the LPI was in operation at that intersection all month, not counting interruptions shorter than a day. All other months are left out.

The final report will be written once there are at least two full years of after data at most sites, expected fall 2026. An interim memo may go to the committee before then.

##### 6. Method

Left to whoever writes the final report. The committee's only instruction was that it should hold up if somebody at IDOT or a university reads it closely. The Council has its own safety performance functions for signals (Technical Note TN-18-03) and will keep a group of untreated signals for reference.

##### 7. Other work at the sites

The municipalities agreed to hold other signal and geometric changes at the 16 intersections through 2025 where they can. The signal contractor keeps a log of everything done at each cabinet.

##### 8. Who does what

| **Item**                  | **Who**                       | **When**       |
|---------------------------|-------------------------------|----------------|
| Site list and volumes     | Council staff                 | Kept current   |
| Crash file and narratives | Council staff, from the state | Each September |
| Signal log                | Tri-Lakes Signal Service      | On request     |
| Interim memo              | Planning liaison              | Fall 2025      |
| Final report              | To be assigned                | Fall 2026      |

## LPI\_Site\_List.xlsx

[Open the file](inputs/LPI_Site_List.xlsx) · Excel workbook, 9 KB

**Sheet: Sites**

| LPI Round 1 - site list |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Galewood Corridor Council of Mayors / Safer Crossings program. Maintained by E. Stevens to 10/2025, then D. Wright. |   |   |   |   |   |   |   |   |   |   |   |   |
| Site ID | Municipality | Major street | Minor street | Major runs | Legs | Max lanes crossed by a pedestrian | Signal owner | Ped crashes 2017-19 (selection ranking) | LPI complete | LPI length (s) | Grant pay item closed | Remarks |
| LPI-01 | Calder Park | Harlow Ave | 26th St | NS | 4 | 4 | Village | 10 | 2022-05-17 | 5 | 2022-06-10 |   |
| LPI-02 | Calder Park | Harlow Ave | 31st St | NS | 4 | 4 | Village | 5 | 2022-06-08 | 5 | 2022-07-05 | School crossing guard AM/PM, west leg |
| LPI-03 | Calder Park | Mannering Rd | 26th St | NS | 4 | 5 | IDOT | 6 | 2022-08-16 | 5 | 2022-09-15 | State route |
| LPI-04 | Calder Park | Oakhurst Ave | 22nd Pl | NS | 3 | 3 | Village | 4 | 2022-06-21 | 5 | 2022-07-24 | T-intersection, 22nd Pl ends at Oakhurst |
| LPI-05 | Marlow Heights | Grandon Ave | Lathrop St | EW | 4 | 4 | Village | 11 | 2022-09-13 | 5 | 2022-10-19 |   |
| LPI-06 | Marlow Heights | Grandon Ave | Station St | EW | 4 | 5 | Village | 18 | 2023-05-22 | 6 | 2023-06-15 | Metra/Pace transfer. Highest ped volume in the program. |
| LPI-07 | Marlow Heights | Grandon Ave | Wesley St | EW | 4 | 4 | Village | 10 | 2022-09-27 | 5 | 2022-10-24 |   |
| LPI-08 | Marlow Heights | Thackeray Rd | Lathrop St | NS | 3 | 4 | Village | 5 | 2022-10-04 | 5 | 2022-11-03 | T-intersection, Lathrop ends at Thackeray |
| LPI-09 | Brantwood | Belden Rd | Ridge St | EW | 4 | 5 | IDOT | 11 | 2022-07-12 | 5 | 2022-08-14 |   |
| LPI-10 | Brantwood | Belden Rd | Forest Ave | EW | 4 | 5 | IDOT | 10 | 2022-07-19 | 6 | 2022-08-24 |   |
| LPI-11 | Brantwood | Cermont Rd | Ridge St | NS | 4 | 5 | CCDOTH | 11 | 2022-08-02 | 6 | 2022-08-26 |   |
| LPI-12 | Eastmoor | Fullerby Ave | 72nd Ct | EW | 4 | 4 | Village | 11 | 2022-11-08 | 5 | 2022-12-05 |   |
| LPI-13 | Eastmoor | Fullerby Ave | Norwell Ave | EW | 4 | 4 | Village | 6 | 2022-11-10 | 6 | 2022-12-10 | Library on NE corner |
| LPI-14 | Linden Grove | Depot Rd | Linden Ave | NS | 4 | 4 | IDOT | 5 | 2022-10-12 | 5 | 2022-11-14 | At-grade rail crossing 140 ft south of the signal |
| LPI-15 | Eastmoor | Palmira Ave | Norwell Ave | NS | 4 | 4 | Village | 8 | 2023-03-14 | 5 | 2023-04-19 |   |
| LPI-16 | Eastmoor | Fullerby Ave | Sayer Ave | EW | 4 | 4 | Village | 5 | 2023-03-21 | 5 | 2023-04-14 |   |

**Sheet: Volumes**

| Traffic and pedestrian volumes |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| AADT = both directions, vehicles/day. Pedestrian volume = crossings per day, all legs added, expanded from 12-hour counts. Counted only in the years shown. |   |   |   |   |   |   |   |   |   |
| Site ID | Major AADT 2017 | Major AADT 2021 | Major AADT 2024 | Minor AADT 2017 | Minor AADT 2021 | Minor AADT 2024 | Ped volume 2018 | Ped volume 2022 | Ped volume 2024 |
| LPI-01 | 27400 | 24900 | 26100 | 11200 | 10100 | 10600 | 3650 | 2960 | 3110 |
| LPI-02 | 28100 | 25300 | 26500 | 12900 | 11600 | 12100 | 4480 | 3700 | 3850 |
| LPI-03 | 33800 | 30600 | 32000 | 12300 | 11200 | 11500 | 3920 | 3240 | 3360 |
| LPI-04 | 16900 | 15100 | 15800 | 6400 | 5700 | 6000 | 3100 | 2630 | 2740 |
| LPI-05 | 24600 | 22300 | 23300 | 13400 | 12200 | 12600 | 5240 | 4190 | 4420 |
| LPI-06 | 29900 | 27000 | 28200 | 17800 | 16200 | 16900 | 10850 | 8120 | 8740 |
| LPI-07 | 23900 | 21600 | 22500 | 9800 | 8900 | 9200 | 4760 | 3870 | 4050 |
| LPI-08 | 21300 | 19200 | 20100 | 8700 | 7900 | 8200 | 3380 | 2810 | 2950 |
| LPI-09 | 31200 | 28400 | 29600 | 10900 | 9900 | 10300 | 3290 | 2760 | 2880 |
| LPI-10 | 32400 | 29500 | 30700 | 14600 | 13300 | 13700 | 4150 | 3440 | 3590 |
| LPI-11 | 35600 | 32500 | 33700 | 15100 | 13700 | 14300 | 4620 | 3790 | 3980 |
| LPI-12 | 26700 | 24300 | 25200 | 10400 | 9500 | 9800 | 4390 | 3680 | 3810 |
| LPI-13 | 27300 | 24800 | 25800 | 13700 | 12400 | 12900 | 5610 | 4650 | 4870 |
| LPI-14 | 22800 | 20700 | 21600 | 9300 | 8400 | 8800 | 3540 | 2900 | 3050 |
| LPI-15 | 24100 | 21900 | 22800 | 12200 | 11100 | 11500 | 4980 | 4090 | 4260 |
| LPI-16 | 25900 | 23500 | 24400 | 9900 | 9000 | 9300 | 3970 | 3310 | 3450 |

## Reference\_Signals\_2017-2025.xlsx

[Open the file](inputs/Reference_Signals_2017-2025.xlsx) · Excel workbook, 20 KB

**Sheet: Notes**

- Reference signals, 2017-2025
- Prepared by Deepa Wright, September 2026
- 60 signalized intersections in member municipalities. None had an LPI, a phasing change or a rebuild between 2017 and 2025.
- Pedestrian crash counts come from the same state crash file as the LPI site extract. I read the narratives and applied the definitions in Section 3 of the evaluation plan, so these are reviewed counts and not the coded ones.
- Ped\_All = pedestrian crashes. Ped\_Turn = turning-vehicle pedestrian crashes (a subset of Ped\_All).
- AADT and pedestrian volumes are on the same basis and from the same count years as the LPI site list.
- Reference signals are in seven municipalities. Eastmoor has none: its other signals are at the expressway ramps.
- Lanes = max lanes crossed by a pedestrian, same as the site list.

**Sheet: Signals**

| Ref ID | Municipality | Major street | Minor street | Legs | Lanes | Major AADT 2017 | Major AADT 2021 | Major AADT 2024 | Minor AADT 2017 | Minor AADT 2021 | Minor AADT 2024 | Ped volume 2018 | Ped volume 2022 | Ped volume 2024 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| REF-01 | Calder Park | Mannering Rd | Riverwood Dr | 4 | 3 | 27400 | 25600 | 26400 | 10400 | 9700 | 10000 | 3500 | 3040 | 3080 |
| REF-02 | Marlow Heights | Chandler St | Hannah Ave | 4 | 5 | 24900 | 22800 | 23600 | 7200 | 6600 | 6800 | 2500 | 1990 | 2090 |
| REF-03 | Brantwood | Cermont Rd | Kemper Pl | 4 | 3 | 16200 | 15000 | 15700 | 5900 | 5500 | 5700 | 1660 | 1350 | 1440 |
| REF-04 | Linden Grove | Linden Ave | Park Pl | 4 | 5 | 26900 | 24300 | 25200 | 16300 | 14700 | 15300 | 3400 | 2770 | 2950 |
| REF-05 | Norwick | Cumber Rd | Leland St | 4 | 3 | 16900 | 15000 | 15400 | 7600 | 6700 | 6900 | 5690 | 4460 | 4680 |
| REF-06 | Fenmoor | Burnley Rd | 127th Pl | 4 | 3 | 27700 | 25600 | 26200 | 16800 | 15600 | 15900 | 3730 | 3100 | 3320 |
| REF-07 | Port Marian | First Ave | Quincy Ct | 4 | 4 | 29200 | 25900 | 27400 | 8400 | 7500 | 7900 | 5190 | 4390 | 4600 |
| REF-08 | Calder Park | Harlow Ave | Riverwood Dr | 4 | 4 | 26100 | 23700 | 24900 | 11600 | 10500 | 11000 | 5180 | 4140 | 4410 |
| REF-09 | Marlow Heights | Grandon Ave | Elgar St | 4 | 5 | 33300 | 30400 | 31100 | 14700 | 13400 | 13700 | 3060 | 2630 | 2740 |
| REF-10 | Brantwood | Belden Rd | Prairie Ave | 4 | 3 | 17400 | 15800 | 16100 | 7100 | 6500 | 6600 | 2230 | 1850 | 1900 |
| REF-11 | Linden Grove | Linden Ave | Thomas St | 3 | 4 | 35900 | 33200 | 34400 | 17400 | 16100 | 16700 | 1820 | 1410 | 1470 |
| REF-12 | Norwick | Cumber Rd | Foster Pl | 4 | 4 | 16800 | 15700 | 16300 | 7100 | 6700 | 6900 | 2490 | 2090 | 2180 |
| REF-13 | Fenmoor | Burnley Rd | Artesia Dr | 4 | 4 | 28700 | 27000 | 27900 | 9000 | 8500 | 8800 | 1060 | 850 | 890 |
| REF-14 | Port Marian | Roscoe Rd | Oak Ct | 4 | 4 | 21500 | 19400 | 20500 | 11100 | 10000 | 10600 | 1860 | 1540 | 1590 |
| REF-15 | Calder Park | Ogle Ave | 22nd St | 3 | 4 | 34300 | 31400 | 32400 | 21000 | 19300 | 19900 | 2270 | 1930 | 2010 |
| REF-16 | Marlow Heights | Chandler St | Marengo Ave | 4 | 4 | 22500 | 19900 | 21100 | 11400 | 10100 | 10700 | 2930 | 2470 | 2610 |
| REF-17 | Brantwood | Cermont Rd | Prairie Ave | 3 | 3 | 34700 | 31200 | 32900 | 13800 | 12400 | 13100 | 1220 | 1040 | 1050 |
| REF-18 | Linden Grove | Keystone Rd | Park Pl | 4 | 3 | 21700 | 19400 | 20100 | 12400 | 11100 | 11500 | 1860 | 1460 | 1530 |
| REF-19 | Norwick | Gunnar St | Foster Pl | 4 | 3 | 32100 | 28500 | 29500 | 13000 | 11500 | 11900 | 2040 | 1740 | 1770 |
| REF-20 | Fenmoor | Burnley Rd | Vermont Ct | 3 | 4 | 32600 | 28800 | 29700 | 17100 | 15100 | 15500 | 4680 | 3650 | 3820 |
| REF-21 | Port Marian | Madden St | Legion St | 4 | 4 | 28900 | 27100 | 28200 | 13300 | 12500 | 13000 | 2380 | 1930 | 1970 |
| REF-22 | Calder Park | Harlow Ave | 16th St | 4 | 3 | 33600 | 30100 | 31000 | 14900 | 13300 | 13700 | 2330 | 2020 | 2150 |
| REF-23 | Marlow Heights | Grandon Ave | Marengo Ave | 4 | 3 | 15600 | 14200 | 14900 | 6400 | 5800 | 6100 | 4720 | 3670 | 3860 |
| REF-24 | Brantwood | Cermont Rd | Kirby Ave | 4 | 4 | 21500 | 19900 | 20400 | 9500 | 8700 | 8900 | 3480 | 2930 | 3100 |
| REF-25 | Linden Grove | Depot Rd | Thomas St | 4 | 3 | 33400 | 29600 | 30200 | 11100 | 9900 | 10100 | 3600 | 3060 | 3070 |
| REF-26 | Norwick | Lawson Ave | Olcott Ct | 4 | 4 | 33600 | 31500 | 32200 | 17100 | 16000 | 16400 | 3650 | 3040 | 3070 |
| REF-27 | Fenmoor | Calvert Ave | Vermont Ct | 4 | 5 | 23500 | 21300 | 22400 | 10900 | 9800 | 10300 | 3140 | 2450 | 2500 |
| REF-28 | Port Marian | Roscoe Rd | Iowa St | 4 | 4 | 15800 | 14200 | 15000 | 9600 | 8600 | 9100 | 2890 | 2200 | 2220 |
| REF-29 | Calder Park | Ogle Ave | 16th St | 3 | 4 | 27800 | 26000 | 27300 | 14600 | 13600 | 14300 | 5480 | 4760 | 5020 |
| REF-30 | Marlow Heights | Thackeray Rd | Elgar St | 3 | 3 | 21900 | 19300 | 20100 | 7100 | 6300 | 6600 | 2880 | 2310 | 2370 |
| REF-31 | Brantwood | Ridge St | Monitor Ave | 4 | 4 | 21700 | 19300 | 20100 | 8900 | 7900 | 8200 | 3510 | 2800 | 2930 |
| REF-32 | Linden Grove | Keystone Rd | Greenfield St | 4 | 4 | 20900 | 19300 | 20300 | 8600 | 8000 | 8400 | 4130 | 3370 | 3420 |
| REF-33 | Norwick | Cumber Rd | Wilmar Ave | 4 | 4 | 15300 | 14300 | 14800 | 4700 | 4400 | 4600 | 3170 | 2630 | 2730 |
| REF-34 | Fenmoor | Calvert Ave | Ann St | 4 | 3 | 24100 | 21600 | 22900 | 10500 | 9400 | 10000 | 4800 | 3890 | 4030 |
| REF-35 | Port Marian | Madden St | Harrison Pl | 4 | 4 | 26800 | 24100 | 25500 | 8300 | 7500 | 7900 | 4150 | 3390 | 3580 |
| REF-36 | Calder Park | Oakhurst Ave | 19th St | 4 | 3 | 28300 | 25900 | 26800 | 12300 | 11200 | 11600 | 4160 | 3260 | 3330 |
| REF-37 | Marlow Heights | Thackeray Rd | Hannah Ave | 3 | 4 | 28500 | 25100 | 26500 | 12300 | 10800 | 11400 | 2580 | 1980 | 2040 |
| REF-38 | Brantwood | Cermont Rd | Grove Ave | 4 | 3 | 31400 | 28200 | 29500 | 18700 | 16800 | 17600 | 2660 | 2130 | 2280 |
| REF-39 | Linden Grove | Depot Rd | Bonnie Brae | 3 | 4 | 29600 | 26100 | 26700 | 17700 | 15600 | 16000 | 1950 | 1680 | 1730 |
| REF-40 | Norwick | Gunnar St | Leland St | 4 | 4 | 19100 | 16800 | 17700 | 6100 | 5400 | 5700 | 3100 | 2530 | 2560 |
| REF-41 | Fenmoor | Calvert Ave | Union St | 4 | 4 | 29900 | 27000 | 28600 | 17400 | 15700 | 16700 | 3300 | 2730 | 2760 |
| REF-42 | Port Marian | Roscoe Rd | Legion St | 4 | 3 | 34500 | 31500 | 32400 | 19100 | 17500 | 18000 | 2890 | 2280 | 2360 |
| REF-43 | Calder Park | Mannering Rd | 19th St | 4 | 4 | 15700 | 14600 | 15300 | 5900 | 5500 | 5800 | 1450 | 1190 | 1250 |
| REF-44 | Marlow Heights | Grandon Ave | Circle Dr | 4 | 3 | 31900 | 28500 | 30100 | 15300 | 13700 | 14500 | 1540 | 1260 | 1340 |
| REF-45 | Brantwood | Cermont Rd | Monitor Ave | 4 | 4 | 22400 | 20900 | 21700 | 9300 | 8700 | 9000 | 3960 | 3030 | 3180 |
| REF-46 | Linden Grove | Linden Ave | Ashbel Ave | 4 | 4 | 35400 | 33200 | 34300 | 16800 | 15800 | 16300 | 2620 | 2090 | 2190 |
| REF-47 | Norwick | Gunnar St | Oriole Ln | 4 | 5 | 35900 | 33500 | 35000 | 18600 | 17300 | 18100 | 4730 | 4060 | 4220 |
| REF-48 | Fenmoor | Calvert Ave | Artesia Dr | 4 | 4 | 18400 | 16500 | 17000 | 11200 | 10100 | 10400 | 2250 | 1910 | 2010 |
| REF-49 | Port Marian | Roscoe Rd | Harrison Pl | 4 | 4 | 18300 | 16700 | 17600 | 6600 | 6000 | 6300 | 4070 | 3240 | 3260 |
| REF-50 | Calder Park | Ogle Ave | 35th St | 3 | 3 | 23900 | 21600 | 22200 | 7600 | 6800 | 7000 | 1320 | 1130 | 1210 |
| REF-51 | Marlow Heights | Grandon Ave | Hannah Ave | 3 | 3 | 29700 | 26800 | 28200 | 13000 | 11700 | 12400 | 2260 | 1720 | 1730 |
| REF-52 | Brantwood | Ridge St | Prairie Ave | 4 | 5 | 33900 | 30700 | 32300 | 15400 | 14000 | 14700 | 2420 | 1850 | 1900 |
| REF-53 | Linden Grove | Keystone Rd | Bonnie Brae | 4 | 4 | 18100 | 16900 | 17300 | 11200 | 10500 | 10700 | 1710 | 1400 | 1400 |
| REF-54 | Norwick | Cumber Rd | Olcott Ct | 4 | 5 | 33700 | 29800 | 31000 | 15000 | 13300 | 13800 | 1300 | 1120 | 1200 |
| REF-55 | Fenmoor | Burnley Rd | Union St | 3 | 4 | 28300 | 25700 | 26500 | 13600 | 12300 | 12700 | 2210 | 1710 | 1800 |
| REF-56 | Port Marian | Madden St | Quincy Ct | 4 | 3 | 33900 | 30400 | 31800 | 15000 | 13400 | 14100 | 3500 | 2710 | 2780 |
| REF-57 | Calder Park | Oakhurst Ave | Riverwood Dr | 3 | 4 | 28600 | 25500 | 26600 | 10100 | 9000 | 9400 | 1790 | 1370 | 1470 |
| REF-58 | Marlow Heights | Thackeray Rd | Circle Dr | 4 | 4 | 17800 | 16600 | 17100 | 5200 | 4900 | 5000 | 2720 | 2350 | 2510 |
| REF-59 | Brantwood | Cermont Rd | Maple St | 3 | 3 | 29800 | 27400 | 28200 | 12100 | 11200 | 11500 | 2690 | 2130 | 2230 |

… (1 more rows in the original file)

**Sheet: Ped\_All**

| Ref ID | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|
| REF-01 | 1 | 0 | 1 | 0 | 0 | 2 | 0 | 1 | 4 |
| REF-02 | 3 | 2 | 5 | 4 | 3 | 3 | 1 | 2 | 2 |
| REF-03 | 4 | 1 | 0 | 0 | 0 | 0 | 2 | 0 | 1 |
| REF-04 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 3 | 0 |
| REF-05 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| REF-06 | 2 | 0 | 1 | 0 | 0 | 1 | 2 | 0 | 2 |
| REF-07 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 1 |
| REF-08 | 2 | 1 | 0 | 1 | 0 | 1 | 2 | 3 | 1 |
| REF-09 | 1 | 2 | 0 | 0 | 1 | 0 | 2 | 0 | 2 |
| REF-10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| REF-11 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| REF-12 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| REF-13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 0 |
| REF-14 | 1 | 1 | 2 | 0 | 1 | 0 | 1 | 1 | 0 |
| REF-15 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 1 |
| REF-16 | 0 | 1 | 2 | 1 | 1 | 0 | 1 | 1 | 0 |
| REF-17 | 0 | 0 | 0 | 1 | 2 | 0 | 0 | 0 | 0 |
| REF-18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| REF-19 | 2 | 2 | 0 | 0 | 1 | 1 | 2 | 2 | 1 |
| REF-20 | 1 | 1 | 2 | 2 | 0 | 1 | 0 | 1 | 2 |
| REF-21 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 0 |
| REF-22 | 1 | 0 | 1 | 1 | 0 | 2 | 1 | 1 | 0 |
| REF-23 | 2 | 1 | 1 | 1 | 3 | 0 | 0 | 2 | 1 |
| REF-24 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| REF-25 | 0 | 1 | 5 | 1 | 1 | 1 | 2 | 1 | 0 |
| REF-26 | 2 | 1 | 4 | 2 | 1 | 3 | 2 | 0 | 0 |
| REF-27 | 1 | 3 | 0 | 1 | 2 | 3 | 4 | 4 | 2 |
| REF-28 | 1 | 2 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| REF-29 | 1 | 1 | 1 | 0 | 0 | 2 | 1 | 0 | 0 |
| REF-30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| REF-31 | 2 | 3 | 0 | 1 | 2 | 1 | 0 | 1 | 1 |
| REF-32 | 0 | 0 | 2 | 1 | 2 | 2 | 0 | 2 | 1 |
| REF-33 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| REF-34 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| REF-35 | 2 | 8 | 2 | 0 | 1 | 1 | 1 | 1 | 0 |
| REF-36 | 1 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 0 |
| REF-37 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| REF-38 | 1 | 0 | 1 | 2 | 1 | 2 | 0 | 1 | 1 |
| REF-39 | 1 | 0 | 2 | 0 | 2 | 0 | 0 | 0 | 1 |
| REF-40 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| REF-41 | 2 | 4 | 2 | 1 | 0 | 5 | 3 | 0 | 0 |
| REF-42 | 2 | 2 | 2 | 2 | 0 | 3 | 0 | 2 | 1 |
| REF-43 | 1 | 0 | 2 | 1 | 1 | 0 | 1 | 0 | 0 |
| REF-44 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 2 |
| REF-45 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 0 |
| REF-46 | 1 | 0 | 0 | 1 | 1 | 0 | 1 | 0 | 1 |
| REF-47 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 2 |
| REF-48 | 0 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| REF-49 | 2 | 6 | 1 | 2 | 1 | 2 | 1 | 0 | 0 |
| REF-50 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 3 |
| REF-51 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 1 |
| REF-52 | 1 | 0 | 1 | 0 | 2 | 0 | 1 | 0 | 0 |
| REF-53 | 0 | 0 | 2 | 0 | 1 | 1 | 1 | 0 | 0 |
| REF-54 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| REF-55 | 2 | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| REF-56 | 1 | 0 | 1 | 0 | 1 | 0 | 2 | 0 | 0 |
| REF-57 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| REF-58 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 1 |
| REF-59 | 0 | 1 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |

… (2 more rows in the original file)

**Sheet: Ped\_Turn**

| Ref ID | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|
| REF-01 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 3 |
| REF-02 | 2 | 1 | 1 | 1 | 2 | 2 | 0 | 1 | 2 |
| REF-03 | 4 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| REF-04 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| REF-05 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| REF-06 | 1 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | 0 |
| REF-07 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| REF-08 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 3 | 1 |
| REF-09 | 1 | 0 | 0 | 0 | 1 | 0 | 2 | 0 | 1 |
| REF-10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| REF-11 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| REF-12 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| REF-13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| REF-14 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| REF-15 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| REF-16 | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 1 | 0 |
| REF-17 | 0 | 0 | 0 | 1 | 2 | 0 | 0 | 0 | 0 |
| REF-18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| REF-19 | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 2 | 0 |
| REF-20 | 1 | 0 | 2 | 1 | 0 | 1 | 0 | 1 | 2 |
| REF-21 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| REF-22 | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| REF-23 | 1 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| REF-24 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| REF-25 | 0 | 1 | 3 | 0 | 1 | 1 | 1 | 0 | 0 |
| REF-26 | 2 | 1 | 2 | 1 | 0 | 1 | 0 | 0 | 0 |
| REF-27 | 0 | 2 | 0 | 1 | 0 | 2 | 2 | 3 | 2 |
| REF-28 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| REF-29 | 1 | 0 | 1 | 0 | 0 | 2 | 0 | 0 | 0 |
| REF-30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| REF-31 | 0 | 2 | 0 | 0 | 1 | 1 | 0 | 0 | 0 |
| REF-32 | 0 | 0 | 2 | 1 | 2 | 0 | 0 | 0 | 0 |
| REF-33 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| REF-34 | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 1 |
| REF-35 | 2 | 5 | 1 | 0 | 1 | 1 | 0 | 1 | 0 |
| REF-36 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 |
| REF-37 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| REF-38 | 1 | 0 | 1 | 2 | 1 | 1 | 0 | 0 | 0 |
| REF-39 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| REF-40 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| REF-41 | 0 | 2 | 1 | 1 | 0 | 2 | 2 | 0 | 0 |
| REF-42 | 1 | 2 | 1 | 0 | 0 | 2 | 0 | 1 | 0 |
| REF-43 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| REF-44 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 |
| REF-45 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| REF-46 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 |
| REF-47 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| REF-48 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| REF-49 | 2 | 3 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| REF-50 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 2 |
| REF-51 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 1 |
| REF-52 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| REF-53 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 |
| REF-54 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| REF-55 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 |
| REF-56 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| REF-57 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| REF-58 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| REF-59 | 0 | 1 | 0 | 0 | 0 | 0 | 2 | 0 | 0 |

… (2 more rows in the original file)

## Round2\_Candidates.xlsx

[Open the file](inputs/Round2_Candidates.xlsx) · Excel workbook, 8 KB

**Sheet: Round 2**

| Safer Crossings Round 2 - candidate signals |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Top 24 of the reference signals ranked on pedestrian crashes, 2021-2025. All have countdown pedestrian heads and concurrent walk. Draft for committee, D. Wright 9/28/2026 |   |   |   |   |   |   |   |   |   |   |
| Rank | Ref ID | Municipality | Intersection | 2021 | 2022 | 2023 | 2024 | 2025 | Ped crashes 2021-2025 | Per year |
| 1 | REF-27 | Fenmoor | Calvert Ave &amp; Vermont Ct | 2 | 3 | 4 | 4 | 2 | 15 | 3 |
| 2 | REF-02 | Marlow Heights | Chandler St &amp; Hannah Ave | 3 | 3 | 1 | 2 | 2 | 11 | 2.2 |
| 3 | REF-41 | Fenmoor | Calvert Ave &amp; Union St | 0 | 5 | 3 | 0 | 0 | 8 | 1.6 |
| 4 | REF-01 | Calder Park | Mannering Rd &amp; Riverwood Dr | 0 | 2 | 0 | 1 | 4 | 7 | 1.4 |
| 5 | REF-08 | Calder Park | Harlow Ave &amp; Riverwood Dr | 0 | 1 | 2 | 3 | 1 | 7 | 1.4 |
| 6 | REF-19 | Norwick | Gunnar St &amp; Foster Pl | 1 | 1 | 2 | 2 | 1 | 7 | 1.4 |
| 7 | REF-32 | Linden Grove | Keystone Rd &amp; Greenfield St | 2 | 2 | 0 | 2 | 1 | 7 | 1.4 |
| 8 | REF-42 | Port Marian | Roscoe Rd &amp; Legion St | 0 | 3 | 0 | 2 | 1 | 6 | 1.2 |
| 9 | REF-23 | Marlow Heights | Grandon Ave &amp; Marengo Ave | 3 | 0 | 0 | 2 | 1 | 6 | 1.2 |
| 10 | REF-26 | Norwick | Lawson Ave &amp; Olcott Ct | 1 | 3 | 2 | 0 | 0 | 6 | 1.2 |
| 11 | REF-09 | Marlow Heights | Grandon Ave &amp; Elgar St | 1 | 0 | 2 | 0 | 2 | 5 | 1 |
| 12 | REF-25 | Linden Grove | Depot Rd &amp; Thomas St | 1 | 1 | 2 | 1 | 0 | 5 | 1 |
| 13 | REF-06 | Fenmoor | Burnley Rd &amp; 127th Pl | 0 | 1 | 2 | 0 | 2 | 5 | 1 |
| 14 | REF-31 | Brantwood | Ridge St &amp; Monitor Ave | 2 | 1 | 0 | 1 | 1 | 5 | 1 |
| 15 | REF-38 | Brantwood | Cermont Rd &amp; Grove Ave | 1 | 2 | 0 | 1 | 1 | 5 | 1 |
| 16 | REF-44 | Marlow Heights | Grandon Ave &amp; Circle Dr | 0 | 1 | 1 | 1 | 2 | 5 | 1 |
| 17 | REF-04 | Linden Grove | Linden Ave &amp; Park Pl | 1 | 1 | 0 | 3 | 0 | 5 | 1 |
| 18 | REF-47 | Norwick | Gunnar St &amp; Oriole Ln | 1 | 1 | 0 | 1 | 2 | 5 | 1 |
| 19 | REF-20 | Fenmoor | Burnley Rd &amp; Vermont Ct | 0 | 1 | 0 | 1 | 2 | 4 | 0.8 |
| 20 | REF-34 | Fenmoor | Calvert Ave &amp; Ann St | 1 | 0 | 1 | 1 | 1 | 4 | 0.8 |
| 21 | REF-35 | Port Marian | Madden St &amp; Harrison Pl | 1 | 1 | 1 | 1 | 0 | 4 | 0.8 |
| 22 | REF-50 | Calder Park | Ogle Ave &amp; 35th St | 0 | 0 | 0 | 1 | 3 | 4 | 0.8 |
| 23 | REF-22 | Calder Park | Harlow Ave &amp; 16th St | 0 | 2 | 1 | 1 | 0 | 4 | 0.8 |
| 24 | REF-49 | Port Marian | Roscoe Rd &amp; Harrison Pl | 1 | 2 | 1 | 0 | 0 | 4 | 0.8 |
|   |   |   | Total |   |   |   |   |   | 144 | 28.8 |
|   |   |   | Interim result, Round 1 |   |   |   |   |   |   | 0.5 |
|   |   |   | Ped crashes prevented per year if Round 2 does the same |   |   |   |   |   |   | 14.4 |

## SPF\_Technical\_Note\_TN-18-03.pdf

[Open the file](inputs/SPF_Technical_Note_TN-18-03.pdf) · PDF, 4 KB

```
TN-18-03, March 2018
Page 1
Technical Note TN-18-03
Safety performance functions for pedestrian crashes at signalized intersections
Galewood Corridor Council of Mayors. March 2018. Prepared by Gregory Collins, P.E., then staff traffic engineer.
Purpose
The pedestrian model in Chapter 12 of the Highway Safety Manual was fitted elsewhere and under-predicts here. This
note refits the same form to 118 signalized intersections in the Council's municipalities, using pedestrian crashes from
2012 through 2016.
Form
N = exp[ a + b·ln(AADTtotal) + c·ln(AADTminor / AADTmajor) + d·ln(PedVol) + e·nlanes ]
N is pedestrian crashes per year at one intersection. AADTtotal is major plus minor street AADT. PedVol is pedestrian
crossings per day, all legs added. nlanes is the most lanes a pedestrian crosses in one crossing.
Coefficients
Model
Legs
a
b
c
d
e
k
PED-ALL, all pedestrian crashes
4
-7.71
0.38
0.24
0.47
0.05
0.28
PED-ALL, all pedestrian crashes
3
-5.06
0.07
0.22
0.43
0.08
0.45
PED-TURN, turning-vehicle pedestrian
crashes
4
-8.02
0.33
0.31
0.50
0.03
0.36
PED-TURN, turning-vehicle pedestrian
crashes
3
-5.92
0.09
0.28
0.47
0.04
0.55
k is the negative binomial overdispersion parameter, for a model in crashes per year: variance = µ + k·µ².
Fit
Model
Sites
Crashes 2012-2016
R² (Freeman-Tukey)
PED-ALL, 4-leg
93
481
0.52
PED-ALL, 3-leg
25
49
0.31
PED-TURN, 4-leg
93
247
0.49
PED-TURN, 3-leg
25
26
0.27
Range of the data
AADT total 14,000 to 58,000. Pedestrian volume 700 to 11,500 per day. Lanes crossed 2 to 6. Do not use the models
outside these ranges. Crash definitions are narrative-reviewed: a person on foot struck at the intersection, not riders,
driveways or mid-block.
Limits
The models describe 2012 to 2016. They have not been recalibrated for later years. The 3-leg models rest on few
crashes.
Example
4-leg signal, major AADT 28,000, minor AADT 12,000, 3,000 crossings per day, 5 lanes. PED-ALL: N = 1.13 per year.
PED-TURN: N = 0.53 per year.
```

## Signal\_Work\_Log\_2022-2026.pdf

[Open the file](inputs/Signal_Work_Log_2022-2026.pdf) · PDF, 41 KB

```
--- page 1 of 11 ---
Tri-Lakes Signal Service. Work log, 16 locations
Page 1
Tri-Lakes Signal Service: work log by cabinet
Customer: Galewood Corridor Council of Mayors, 16 locations (LPI-01 to LPI-16). Period 01/01/2022 to 09/15/2026. Printed 09/21/2026 at the request of D.
Wright.
Tech = technician number. Type: PM = preventive maintenance, MOD = timing or equipment change, CALL = service call or request. dB = controller database.
MMU/monitor = conflict monitor.
Date
WO
Site
Location
Type
Tech
Notes
01/03/22
22009
LPI-01
Harlow Ave / 26th St
PM
102
Annual PM. Cleaned cab, changed filter, tested monitor.
01/04/22
22021
LPI-04
Oakhurst Ave / 22nd Pl
PM
118
Annual PM. Monitor cert, battery test, vacuumed cab.
01/07/22
22040
LPI-08
Thackeray Rd / Lathrop St
PM
115
Annual PM. Cleaned cab, changed filter, tested monitor. Timing matches sheet.
01/10/22
22055
LPI-12
Fullerby Ave / 72nd Ct
PM
115
Annual PM. Relamped as needed, checked grounds, tested monitor. Timing matches sheet.
01/10/22
22073
LPI-13
Fullerby Ave / Norwell Ave
REPAIR
115
Intersection dark, ComEd outage. Back in 2 hrs, controller came up in normal plan.
01/12/22
22091
LPI-09
Belden Rd / Ridge St
PM
118
Annual PM. Cleaned cab, changed filter, tested monitor. Timing matches sheet.
01/24/22
22098
LPI-07
Grandon Ave / Wesley St
PM
118
Annual PM. Monitor cert, battery test, vacuumed cab.
01/24/22
22111
LPI-15
Palmira Ave / Norwell Ave
PM
115
Annual PM. Monitor cert, battery test, vacuumed cab. Timing matches sheet.
01/26/22
22114
LPI-05
Grandon Ave / Lathrop St
REPAIR
115
Ped button stuck, SE corner. Replaced.
02/07/22
22119
LPI-02
Harlow Ave / 31st St
CALL
115
Emergency vehicle preempt tested w/ fire dept. OK.
02/08/22
22136
LPI-04
Oakhurst Ave / 22nd Pl
REPAIR
115
Pole NW corner tagged. Painted.
02/08/22
22141
LPI-11
Cermont Rd / Ridge St
PM
102
Annual PM. Relamped as needed, checked grounds, tested monitor. Timing matches sheet.
02/10/22
22154
LPI-02
Harlow Ave / 31st St
CALL
121
Max green SB up 4 sec PM plan per village.
02/11/22
22167
LPI-10
Belden Rd / Forest Ave
PM
115
Annual PM. Cleaned cab, changed filter, tested monitor.
02/23/22
22180
LPI-03
Mannering Rd / 26th St
PM
102
Annual PM. Cleaned cab, changed filter, tested monitor.
02/26/22
22188
LPI-03
Mannering Rd / 26th St
CALL
118
Locate for gas co. Marked conduit.
03/06/22
22207
LPI-04
Oakhurst Ave / 22nd Pl
REPAIR
115
Truck hit signal head NB. Replaced head and bracket, back same day.
03/07/22
22212
LPI-16
Fullerby Ave / Sayer Ave
PM
121
Annual PM. Monitor cert, battery test, vacuumed cab.
03/09/22
22221
LPI-06
Grandon Ave / Station St
PM
102
Annual PM. Monitor cert, battery test, vacuumed cab. Timing matches sheet.
03/09/22
22227
LPI-14
Depot Rd / Linden Ave
PM
102
Annual PM. Relamped as needed, checked grounds, tested monitor.
03/11/22
22240
LPI-05
Grandon Ave / Lathrop St
PM
121
Annual PM. Monitor cert, battery test, vacuumed cab.
03/16/22
22255
LPI-07
Grandon Ave / Wesley St
CALL
118
Yellow/red clearance updated all phases per owner sheet. Nothing else changed.
03/21/22
22262
LPI-13
Fullerby Ave / Norwell Ave
PM
118
Annual PM. Cleaned cab, changed filter, tested monitor.
03/22/22
22278
LPI-02
Harlow Ave / 31st St
PM
118
Annual PM. Monitor cert, battery test, vacuumed cab. Timing matches sheet.
03/31/22
22289
LPI-03
Mannering Rd / 26th St
CALL
118
Audible unit at SW corner too loud per resident. Turned down.
03/31/22
22305
LPI-06
Grandon Ave / Station St
CALL
102
Audible unit at SE corner too loud per resident. Turned down.
04/05/22
22322
LPI-02
Harlow Ave / 31st St
REPAIR
115
Ped button stuck, SE corner. Replaced.
04/07/22
22325
LPI-08
Thackeray Rd / Lathrop St
REPAIR
102
Coord drift 4 sec. Reset clock, GPS OK.

--- page 2 of 11 ---
Tri-Lakes Signal Service. Work log, 16 locations
Page 2
Date
WO
Site
Location
Type
Tech
Notes
04/13/22
22334
LPI-13
Fullerby Ave / Norwell Ave
CALL
118
Max green SB up 4 sec PM plan per village.
04/15/22
22351
LPI-01
Harlow Ave / 26th St
REPAIR
118
Intersection dark, ComEd outage. Back in 5 hrs, controller came up in normal plan.
04/16/22
22360
LPI-12
Fullerby Ave / 72nd Ct
REPAIR
102
Ants in cabinet. Sprayed, cleaned.
04/18/22
22363
LPI-13
Fullerby Ave / Norwell Ave
REPAIR
118
Ped button stuck, NE corner. Replaced.
04/25/22
22370
LPI-11
Cermont Rd / Ridge St
REPAIR
121
Cabinet door lock broken. Replaced.
05/06/22
22389
LPI-10
Belden Rd / Forest Ave
CALL
121
Audible unit at SW corner too loud per resident. Turned down.
05/12/22
22392
LPI-03
Mannering Rd / 26th St
REPAIR
118
LED out, EB far left head. Replaced.
05/12/22
22404
LPI-03
Mannering Rd / 26th St
CALL
115
Emergency vehicle preempt tested w/ fire dept. OK.
05/13/22
22407
LPI-14
Depot Rd / Linden Ave
REPAIR
118
Countdown head bad segment, NE corner. Replaced module.
05/17/22
22424
LPI-01
Harlow Ave / 26th St
MOD
121
LPI turned on, 5 sec, all xwalks. Watched 4 cycles each phase, OK. Timing sheet in cabinet
updated.
05/24/22
22438
LPI-16
Fullerby Ave / Sayer Ave
REPAIR
121
Ped head turned by wind, SE corner. Realigned and tightened.
05/26/22
22450
LPI-09
Belden Rd / Ridge St
REPAIR
102
Video detection lens cleaned SB.
05/30/22
22465
LPI-05
Grandon Ave / Lathrop St
CALL
102
Locate for gas co. Marked conduit.
06/02/22
22473
LPI-05
Grandon Ave / Lathrop St
REPAIR
121
Flash on monitor, power surge. Reset, running normal. No timing change.
06/04/22
22487
LPI-10
Belden Rd / Forest Ave
REPAIR
102
Truck hit signal head WB. Replaced head and bracket, back same day.
06/05/22
22502
LPI-11
Cermont Rd / Ridge St
CALL
121
Audible unit at SE corner too loud per resident. Turned down.
06/08/22
22515
LPI-02
Harlow Ave / 31st St
MOD
115
LPI 5 sec in dB for all peds, enabled. Ran 30 min, no conflict. Sheet posted in cab.
06/21/22
22523
LPI-04
Oakhurst Ave / 22nd Pl
MOD
102
LPI turned on, 5 sec, all xwalks. Watched 4 cycles each phase, OK. Timing sheet in cabinet
updated.
06/21/22
22538
LPI-10
Belden Rd / Forest Ave
REPAIR
102
Cabinet door lock broken. Replaced.
06/25/22
22546
LPI-09
Belden Rd / Ridge St
REPAIR
102
Cabinet door lock broken. Replaced.
06/26/22
22558
LPI-09
Belden Rd / Ridge St
REPAIR
115
Loop 10 resealed, recall removed.
07/11/22
22562
LPI-12
Fullerby Ave / 72nd Ct
REPAIR
115
Loop 1 failed, WB. Put on recall until resealed.
07/12/22
22571
LPI-09
Belden Rd / Ridge St
MOD
121
LPI turned on, 5 sec, all xwalks. Watched 4 cycles each phase, OK. Timing sheet in cabinet
updated.
07/16/22
22574
LPI-07
Grandon Ave / Wesley St
REPAIR
118
Video detection lens cleaned WB.
07/19/22
22582
LPI-10
Belden Rd / Forest Ave
MOD
121
LPI 6 sec in dB for all peds, enabled. Ran 30 min, no conflict. Sheet posted in cab.
07/30/22
22594
LPI-11
Cermont Rd / Ridge St
REPAIR
121
Ped head turned by wind, NW corner. Realigned and tightened.
07/30/22
22599
LPI-13
Fullerby Ave / Norwell Ave
CALL
121
Yellow/red clearance updated all phases per owner sheet. Nothing else changed.
08/02/22
22605
LPI-11
Cermont Rd / Ridge St
MOD
102
LPI 6 sec enabled all peds. Obs 4 cycles OK. County timing sheet rev 2022-07 posted.
08/08/22
22611
LPI-05
Grandon Ave / Lathrop St
CALL
102
Locate for gas co. Marked conduit.
08/12/22
22627
LPI-16
Fullerby Ave / Sayer Ave
REPAIR
118
Loop 16 failed, NB. Put on recall until resealed.
08/16/22
22639
LPI-03
Mannering Rd / 26th St
MOD
102
Installed countdown heads and pushbuttons all corners. LPI programmed in dB but NOT
enabled, revised timing sheet still at IDOT for signature. Job otherwise complete, sent
closeout to Council.

--- page 3 of 11 ---
Tri-Lakes Signal Service. Work log, 16 locations
Page 3
Date
WO
Site
Location
Type
Tech
Notes
08/22/22
22651
LPI-06
Grandon Ave / Station St
CALL
121
Audible unit at NW corner too loud per resident. Turned down.
08/25/22
22669
LPI-05
Grandon Ave / Lathrop St
REPAIR
121
Ped head turned by wind, NW corner. Realigned and tightened.
09/04/22
22676
LPI-15
Palmira Ave / Norwell Ave
REPAIR
102
Ped head turned by wind, NE corner. Realigned and tightened.
09/05/22
22693
LPI-15
Palmira Ave / Norwell Ave
REPAIR
118
Loop 16 failed, SB. Put on recall until resealed.
09/13/22
22707
LPI-05
Grandon Ave / Lathrop St
MOD
118
LPI 5 sec in dB for all peds, enabled. Ran 30 min, no conflict. Sheet posted in cab.
09/20/22
22717
LPI-04
Oakhurst Ave / 22nd Pl
REPAIR
118
Flash on monitor, lightning. Reset, running normal. No timing change.
09/27/22
22725
LPI-07
Grandon Ave / Wesley St
MOD
121
Installed new ped heads (12 ea) and enabled LPI 5 sec all ped phases. Obs OK. Copy of
timing to village.
10/01/22
22729
LPI-13
Fullerby Ave / Norwell Ave
REPAIR
121
Ants in cabinet. Sprayed, cleaned.
10/04/22
22743
LPI-08
Thackeray Rd / Lathrop St
MOD
121
LPI 5 sec in dB for all peds, enabled. Ran 30 min, no conflict. Sheet posted in cab.
10/07/22
22759
LPI-01
Harlow Ave / 26th St
REPAIR
102
Countdown head bad segment, SW corner. Replaced module.
10/08/22
22777
LPI-16
Fullerby Ave / Sayer Ave
CALL
102
Yellow/red clearance updated all phases per owner sheet. Nothing else changed.
10/09/22
22791
LPI-16
Fullerby Ave / Sayer Ave
REPAIR
121
Ants in cabinet. Sprayed, cleaned.
10/12/22
22794
LPI-14
Depot Rd / Linden Ave
MOD
115
LPI 5 sec enabled all peds. Obs OK.
10/14/22
22812
LPI-14
Depot Rd / Linden Ave
MOD
102
LPI turned OFF. IDOT/RR say it cuts into track clearance green at preempt. Leave off until
preempt re-study is done.
10/16/22
22816
LPI-05
Grandon Ave / Lathrop St
CALL
118
Audible unit at NW corner too loud per resident. Turned down.
10/20/22
22821
LPI-03
Mannering Rd / 26th St
CALL
118
Locate for gas co. Marked conduit.
10/22/22
22831
LPI-03
Mannering Rd / 26th St
CALL
115
Locate for gas co. Marked conduit.
10/23/22
22845
LPI-12
Fullerby Ave / 72nd Ct
REPAIR
115
Ped head turned by wind, SE corner. Realigned and tightened.
11/08/22
22858
LPI-12
Fullerby Ave / 72nd Ct
MOD
102
LPI 5 sec in dB for all peds, enabled. Ran 30 min, no conflict. Sheet posted in cab.
11/10/22
22875
LPI-13
Fullerby Ave / Norwell Ave
MOD
121
LPI 6 sec in dB for all peds, enabled. Ran 30 min, no conflict. Sheet posted in cab.
11/11/22
22892
LPI-11
Cermont Rd / Ridge St
REPAIR
102
Pole SE corner tagged. Painted.
12/03/22
22903
LPI-10
Belden Rd / Forest Ave
CALL
118
Audible unit at NW corner too loud per resident. Turned down.
12/06/22
22906
LPI-03
Mannering Rd / 26th St
CALL
102
IDOT District asked for corrected ped clearance on sheet 2. Resubmitted. No change in field.
12/11/22
22921
LPI-10
Belden Rd / Forest Ave
REPAIR
118
Ped head turned by wind, SE corner. Realigned and tightened.
12/15/22
22938
LPI-09
Belden Rd / Ridge St
CALL
115
Emergency vehicle preempt tested w/ fire dept. OK.
12/17/22
22952
LPI-12
Fullerby Ave / 72nd Ct
REPAIR
118
Loop 4 failed, SB. Put on recall until resealed.
12/19/22
22960
LPI-06
Grandon Ave / Station St
CALL
115
Locate for gas co. Marked conduit.
12/27/22
22974
LPI-11
Cermont Rd / Ridge St
REPAIR
118
Intersection dark, ComEd outage. Back in 6 hrs, controller came up in normal plan.
12/29/22
22993
LPI-10
Belden Rd / Forest Ave
REPAIR
115
Intersection dark, ComEd outage. Back in 5 hrs, controller came up in normal plan.
12/30/22
23006
LPI-11
Cermont Rd / Ridge St
REPAIR
121
Pole SW corner tagged. Painted.
01/02/23
23024
LPI-10
Belden Rd / Forest Ave
REPAIR
121
LED out, SB far left head. Replaced.
01/03/23
23042
LPI-01
Harlow Ave / 26th St
PM
118
Annual PM. Monitor cert, battery test, vacuumed cab. LPI 5 sec obs OK.
01/04/23
23046
LPI-04
Oakhurst Ave / 22nd Pl
PM
115
Annual PM. Cleaned cab, changed filter, tested monitor. Walk leads green 5 sec all legs.

--- page 4 of 11 ---
Tri-Lakes Signal Service. Work log, 16 locations
Page 4
Date
WO
Site
Location
Type
Tech
Notes
01/06/23
23058
LPI-14
Depot Rd / Linden Ave
REPAIR
115
Loop 4 resealed, recall removed.
01/09/23
23072
LPI-08
Thackeray Rd / Lathrop St
PM
115
Annual PM. Monitor cert, battery test, vacuumed cab. Timing matches sheet, LPI 5.
01/10/23
23090
LPI-04
Oakhurst Ave / 22nd Pl
REPAIR
102
Loop 1 resealed, recall removed.
01/10/23
23101
LPI-12
Fullerby Ave / 72nd Ct
PM
115
Annual PM. Cleaned cab, changed filter, tested monitor. Walk leads green 5 sec all legs.
01/11/23
23111
LPI-14
Depot Rd / Linden Ave
REPAIR
102
Countdown head bad segment, NE corner. Replaced module.
01/12/23
23115
LPI-09
Belden Rd / Ridge St
PM
102
Annual PM. Relamped as needed, checked grounds, tested monitor. Timing matches sheet,
LPI 5.
01/12/23
23128
LPI-10
Belden Rd / Forest Ave
REPAIR
115
Flash on monitor, power surge. Reset, running normal. No timing change.
01/20/23
23145
LPI-09
Belden Rd / Ridge St
REPAIR
115
Video detection lens cleaned SB.
01/23/23
23150
LPI-15
Palmira Ave / Norwell Ave
PM
118
Annual PM. Relamped as needed, checked grounds, tested monitor.
01/24/23
23168
LPI-07
Grandon Ave / Wesley St
PM
121
Annual PM. Monitor cert, battery test, vacuumed cab. Walk leads green 5 sec all legs.
01/26/23
23175
LPI-01
Harlow Ave / 26th St
REPAIR
115
Street name sign loose on mast arm. Tightened.
01/30/23
23194
LPI-05
Grandon Ave / Lathrop St
CALL
115
Locate for gas co. Marked conduit.
02/08/23
23212
LPI-04
Oakhurst Ave / 22nd Pl
REPAIR
102
Ants in cabinet. Sprayed, cleaned.
02/10/23
23215
LPI-15
Palmira Ave / Norwell Ave
REPAIR
102
Ped head turned by wind, NW corner. Realigned and tightened.
02/13/23
23222
LPI-10
Belden Rd / Forest Ave
PM
121
Annual PM. Monitor cert, battery test, vacuumed cab. Timing matches sheet, LPI 6.
02/14/23
23236
LPI-11
Cermont Rd / Ridge St
PM
102
Annual PM. Monitor cert, battery test, vacuumed cab. LPI 6 sec obs OK.
02/23/23
23252
LPI-03
Mannering Rd / 26th St
PM
102
Annual PM. Relamped as needed, checked grounds, tested monitor. LPI in dB, not enabled,
waiting on IDOT.
03/05/23
23268
LPI-11
Cermont Rd / Ridge St
REPAIR
118
Countdown head bad segment, NE corner. Replaced module.
03/05/23
23284
LPI-16
Fullerby Ave / Sayer Ave
REPAIR
118
Ped head turned by wind, NW corner. Realigned and tightened.
03/07/23
23303
LPI-16
Fullerby Ave / Sayer Ave
PM
121
Annual PM. Monitor cert, battery test, vacuumed cab.
03/09/23
23306
LPI-06
Grandon Ave / Station St
PM
121
Annual PM. Monitor cert, battery test, vacuumed cab.
03/09/23
23313
LPI-14
Depot Rd / Linden Ave
PM
102
Annual PM. Relamped as needed, checked grounds, tested monitor. LPI off in dB, no word
on preempt.
03/13/23
23331
LPI-05
Grandon Ave / Lathrop St
PM
115
Annual PM. Monitor cert, battery test, vacuumed cab. Timing matches sheet, LPI 5.
03/14/23
23350
LPI-15
Palmira Ave / Norwell Ave
MOD
115
LPI turned on, 5 sec, all xwalks. Watched 4 cycles each phase, OK. Timing sheet in cabinet
updated.
03/21/23
23362
LPI-08
Thackeray Rd / Lathrop St
REPAIR
121
Countdown head bad segment, SE corner. Replaced module.
03/21/23
23381
LPI-13
Fullerby Ave / Norwell Ave
PM
115
Annual PM. Cleaned cab, changed filter, tested monitor. Walk leads green 6 sec all legs.
03/21/23
23398
LPI-16
Fullerby Ave / Sayer Ave
MOD
102
LPI turned on, 5 sec, all xwalks. Watched 4 cycles each phase, OK. Timing sheet in cabinet
updated.
03/22/23
23415
LPI-02
Harlow Ave / 31st St
PM
102
Annual PM. Relamped as needed, checked grounds, tested monitor. Walk leads green 5 sec
all legs.
04/05/23
23421
LPI-01
Harlow Ave / 26th St
REPAIR
121
Coord drift 3 sec. Reset clock, GPS OK.

--- page 5 of 11 ---
Tri-Lakes Signal Service. Work log, 16 locations
Page 5
Date
WO
Site
Location
Type
Tech
Notes
04/06/23
23433
LPI-03
Mannering Rd / 26th St
MOD
102
Signed timing sheet rec'd from IDOT 4/4. Enabled LPI 5 sec all ped phases. Obs 5 cycles
OK.
04/06/23
23446
LPI-06
Grandon Ave / Station St
REPAIR
115
Ants in cabinet. Sprayed, cleaned.
04/15/23
23465
LPI-12
Fullerby Ave / 72nd Ct
CALL
102
Max green WB up 4 sec PM plan per village.
05/22/23
23481
LPI-06
Grandon Ave / Station St
MOD
102
Cut over to new cabinet and mast arms (village job 23-117). New LT arrows all 4 apprs, ph
1/3/5/7 now PROT ONLY, was PERM on green ball. LPI 6 sec enabled same time. Obs 1 hr
w/ village engr, OK.
05/30/23
23494
LPI-02
Harlow Ave / 31st St
REPAIR
102
Cabinet door lock broken. Replaced.
06/01/23
23500
LPI-06
Grandon Ave / Station St
CALL
115
Complaint long LT queue EB Grandon. Added 3 sec ph 5 AM/PM plans. LT stays prot only
per village.
06/04/23
23517
LPI-02
Harlow Ave / 31st St
REPAIR
115
Countdown head bad segment, SW corner. Replaced module.
06/19/23
23531
LPI-08
Thackeray Rd / Lathrop St
REPAIR
121
Pole SW corner tagged. Painted.
06/30/23
23536
LPI-03
Mannering Rd / 26th St
REPAIR
121
Cabinet door lock broken. Replaced.
06/30/23
23545
LPI-04
Oakhurst Ave / 22nd Pl
CALL
121
Audible unit at SW corner too loud per resident. Turned down.
07/01/23
23549
LPI-06
Grandon Ave / Station St
REPAIR
121
Video detection lens cleaned EB.
07/18/23
23557
LPI-08
Thackeray Rd / Lathrop St
CALL
118
Audible unit at SW corner too loud per resident. Turned down.
07/25/23
23567
LPI-07
Grandon Ave / Wesley St
REPAIR
118
LED out, NB far left head. Replaced.
08/16/23
23570
LPI-03
Mannering Rd / 26th St
REPAIR
102
Battery backup low. Replaced 2 batteries.
08/17/23
23587
LPI-11
Cermont Rd / Ridge St
REPAIR
121
Ped button stuck, SE corner. Replaced.
08/17/23
23598
LPI-14
Depot Rd / Linden Ave
REPAIR
115
Pole SW corner tagged. Painted.
09/01/23
23605
LPI-09
Belden Rd / Ridge St
REPAIR
121
Intersection dark, ComEd outage. Back in 2 hrs, controller came up in normal plan.
09/16/23
23609
LPI-06
Grandon Ave / Station St
REPAIR
121
Loop 12 failed, WB. Put on recall until resealed.
09/16/23
23615
LPI-10
Belden Rd / Forest Ave
CALL
102
Audible unit at SW corner too loud per resident. Turned down.
09/30/23
23632
LPI-01
Harlow Ave / 26th St
REPAIR
115
Intersection dark, ComEd outage. Back in 2 hrs, controller came up in normal plan.
10/03/23
23649
LPI-05
Grandon Ave / Lathrop St
CALL
115
Resident says walk and green don't line up. Explained LPI. No change.
10/13/23
23652
LPI-16
Fullerby Ave / Sayer Ave
REPAIR
115
Loop 16 resealed, recall removed.
10/16/23
23657
LPI-11
Cermont Rd / Ridge St
REPAIR
118
Countdown head bad segment, NW corner. Replaced module.
10/27/23
23669
LPI-04
Oakhurst Ave / 22nd Pl
CALL
118
Yellow/red clearance updated all phases per owner sheet. Nothing else changed.
10/28/23
23678
LPI-03
Mannering Rd / 26th St
REPAIR
121
Battery backup low. Replaced 2 batteries.
11/01/23
23683
LPI-13
Fullerby Ave / Norwell Ave
CALL
118
Audible unit at SE corner too loud per resident. Turned down.
11/18/23
23689
LPI-01
Harlow Ave / 26th St
REPAIR
102
Flash on monitor, power surge. Reset, running normal. No timing change.
11/27/23
23707
LPI-10
Belden Rd / Forest Ave
REPAIR
121
Ants in cabinet. Sprayed, cleaned.
12/13/23
23723
LPI-04
Oakhurst Ave / 22nd Pl
REPAIR
102
Coord drift 6 sec. Reset clock, GPS OK.
12/25/23
23733
LPI-13
Fullerby Ave / Norwell Ave
REPAIR
121
Flash on monitor, lightning. Reset, running normal. No timing change.
12/28/23
23744
LPI-01
Harlow Ave / 26th St
REPAIR
121
Ants in cabinet. Sprayed, cleaned.
12/30/23
23758
LPI-05
Grandon Ave / Lathrop St
CALL
121
Adjusted offset plan 3 per corridor retiming. Splits same.

--- page 6 of 11 ---
Tri-Lakes Signal Service. Work log, 16 locations
Page 6
Date
WO
Site
Location
Type
Tech
Notes
01/03/24
23769
LPI-01
Harlow Ave / 26th St
PM
102
Annual PM. Monitor cert, battery test, vacuumed cab. Walk leads green 5 sec all legs.
01/04/24
23783
LPI-04
Oakhurst Ave / 22nd Pl
PM
118
Annual PM. Cleaned cab, changed filter, tested monitor. LPI 5 sec obs OK.
01/06/24
23789
LPI-09
Belden Rd / Ridge St
REPAIR
118
Coord drift 8 sec. Reset clock, GPS OK.
01/08/24
23803
LPI-01
Harlow Ave / 26th St
CALL
118
Audible unit at SW corner too loud per resident. Turned down.
01/08/24
23818
LPI-08
Thackeray Rd / Lathrop St
PM
115
Annual PM. Relamped as needed, checked grounds, tested monitor. Timing matches sheet,
LPI 5.
01/09/24
23837
LPI-15
Palmira Ave / Norwell Ave
REPAIR
102
Pole SW corner tagged. Painted.
01/10/24
23840
LPI-12
Fullerby Ave / 72nd Ct
PM
121
Annual PM. Cleaned cab, changed filter, tested monitor. Timing matches sheet, LPI 5.
01/12/24
23859
LPI-09
Belden Rd / Ridge St
PM
102
Annual PM. Monitor cert, battery test, vacuumed cab. Timing matches sheet, LPI 5.
01/14/24
23877

… (the rest is in the original file)
```
