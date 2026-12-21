# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-03-24\_jacobs\_january\_rerun.eml

[Open the file](inputs/2026-03-24_jacobs_january_rerun.eml) · email, 1 KB

```
From: Jin Jacobs <jin.jacobs@kestrelmobility.com>
To: Vernon Bradley <vbradley@twoheartedtruck.com>
Cc: Maria Reyes <mreyes@twoheartedtruck.com>, Elizabeth Soto <esoto@twoheartedtruck.com>
Date: Tue, 24 Mar 2026 10:14:00 -0400
Subject: January readings rerun on 2.3

Vernon,

The portal now shows one software version for the whole season. We went back and ran the stored January signals through 2.3 and replaced the old 2.1 readings. Those rows are marked 2.3r in the sw column. Everything from 2 February on is 2.3 as it ran on the truck. The old January 2.1 readings are not kept.

Thank Elizabeth for sending the January trailer runs over on the 29th. They were a great help. We used all of them to fit the environment model for your part of the world, which is most of what changed between 2.1 and 2.3. The tire model is the same.

The unit setup did not change in the update. I have put the configuration file on the portal for Maria.

Jin

Jin Jacobs
Application Engineer, Kestrel Mobility Software
```

## 2026-06-17\_jacobs\_software\_2.4.eml

[Open the file](inputs/2026-06-17_jacobs_software_2.4.eml) · email, 2 KB

```
From: Jin Jacobs <jin.jacobs@kestrelmobility.com>
To: Vernon Bradley <vbradley@twoheartedtruck.com>
Cc: Julia Alvarado <julia.alvarado@kestrelmobility.com>
Date: Wed, 17 Jun 2026 15:41:00 -0400
Subject: RE: False alarms

Vernon,

Julia and I went through your quick look. We see the same thing you do, and 2.4 is built to fix it. Two changes:

- The SLIPPERY limit drops from 0.30 to 0.24.
- A segment only shows SLIPPERY if the one the truck drove just before it was also below 0.24. One odd reading no longer turns the light red. Anything that would have been SLIPPERY under 2.3 and is not under 2.4 shows as FAIR.

The grip numbers themselves are the same as 2.3. Only the rule for the red light changes.

We replayed your whole season against your trailer. Wrong SLIPPERY calls drop from 311 to 103, about two thirds fewer.

If you are happy we can make 2.4 the standard build for your 2027 trucks. Julia needs a yes or no from you, with reasons if it is a no, because other plow customers will get the same rule.

Jin

Jin Jacobs
Application Engineer, Kestrel Mobility Software


-----Original Message-----
From: Vernon Bradley
Sent: Wednesday, June 3, 2026 8:52 AM
To: Jin Jacobs
Subject: False alarms

Jin,

First pass over the season against the trailer. It catches 83 percent of the slippery segments, which clears our mark. But 35 percent of the SLIPPERY calls are wrong and we said 25. What can you do about the false alarms?

Vernon
```

## 2026-07-08\_parker\_winterlink\_2027.eml

[Open the file](inputs/2026-07-08_parker_winterlink_2027.eml) · email, 1 KB

```
From: Roger Parker <rparker@twoheartedtruck.com>
To: Deborah Schultz <dschultz@twoheartedtruck.com>
Cc: Vernon Bradley <vbradley@twoheartedtruck.com>
Date: Wed, 08 Jul 2026 07:35:00 -0400
Subject: GripCast for the 2027 trucks

Deborah,

Four road commissions have 2027 trucks out for bid between now and October. Nobody else up here offers a grip reading. I would like to quote it.

What I would like to say yes to:

1. The green, amber and red light in the cab.
2. The live map in the garage, with a link the road commission can put on its public page.
3. Auto-rate. This is the one they ask about, because salt is the biggest thing they buy after fuel. My table:

   Reading      Salt rate
   SLIPPERY     400 lb per lane mile
   FAIR         200 lb per lane mile
   GOOD         none

I tell people it will save salt. Can somebody check that against what the trial trucks really put down last winter? Use my table on every GripCast reading we have and compare the tons.

I would go with Kestrel's 40 truck price. At 12 trucks we pay more per truck and look like we are not sure.

Debra Brown also asked me what came of it. Her drivers looked at that light all winter and nobody has told them anything. She would like a page she can pin up at the garages.

Roger
```

## export\_notes.txt

[Open the file](inputs/export_notes.txt) · text, 2 KB

```
GRIPCAST SEGMENT EXPORT - NOTES
Pulled 3 April 2026 by Maria Reyes from the Kestrel portal
File: gripcast_segment_export_2026-01_to_2026-03.csv

One row per truck per half-mile segment driven while in trial service, 15 storms.
Every row the portal holds is in the file. Nothing filtered.

rec_seq           Counter kept by the truck unit. Goes up by one for each segment
                  record the unit makes. Does not reset.
unit              Truck number
sw                GripCast software that produced the reading. See the 24 March
                  email from Kestrel for 2.3r.
seg_id, dir       Segment as in trial_trucks_and_routes.xlsx. OUT = away from the
                  start of the route.
t_seg_utc         When the truck left the segment, UTC
t_server_utc      When the record reached the server, UTC
speed_mph         Segment average
eng_rpm           Segment average
eng_torque_pct    Segment average, net torque at the flywheel as a percent of
                  reference torque (fan, pump and friction already taken off)
gear              Gear held for most of the segment, converter locked
air_temp_f        Truck sensor
road_temp_f       Infrared road sensor
wiper             1 = wipers running for most of the segment
plow_down         1 = blade on the road
material          SALT, SAND or NONE, from the spreader controller
rate_lb_lane_mi   Spreader rate actually put down, pounds per lane mile. The truck
                  spreads one lane.
grip              GripCast reading, 0 to 1, same scale as the friction trailer
grip_class        SLIPPERY below 0.30, FAIR 0.30 to below 0.45, GOOD 0.45 and up
confidence        GripCast confidence, 0 to 100

Truck units store up to 20 records when there is no cell link and send them
when the link returns.
```

## gripcast\_segment\_export\_2026-01\_to\_2026-03.csv

[Open the file](inputs/gripcast_segment_export_2026-01_to_2026-03.csv) · CSV table, 1.6 MB

| rec\_seq | unit | sw | seg\_id | dir | t\_seg\_utc | t\_server\_utc | speed\_mph | eng\_rpm | eng\_torque\_pct | gear | air\_temp\_f | road\_temp\_f | wiper | plow\_down | material |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 8572 | 411 | 2.3r | M28-01 | OUT | 2026-01-05T09:10:26Z | 2026-01-05T09:10:29Z | 30.9 | 1112 | 49 | 4 | 24 | 25.4 | 1 | 1 | SALT |
| 8573 | 411 | 2.3r | M28-02 | OUT | 2026-01-05T09:11:24Z | 2026-01-05T09:11:31Z | 29.8 | 1070 | 58 | 4 | 24 | 25.5 | 1 | 1 | NONE |
| 8574 | 411 | 2.3r | M28-03 | OUT | 2026-01-05T09:12:24Z | 2026-01-05T09:12:26Z | 30.0 | 1079 | 57 | 4 | 25 | 25.7 | 1 | 1 | NONE |
| 8575 | 411 | 2.3r | M28-04 | OUT | 2026-01-05T09:13:26Z | 2026-01-05T09:13:32Z | 30.1 | 1081 | 45 | 4 | 23 | 25.7 | 1 | 1 | SALT |
| 8576 | 411 | 2.3r | M28-05 | OUT | 2026-01-05T09:14:27Z | 2026-01-05T09:14:33Z | 33.2 | 1194 | 60 | 4 | 22 | 24.4 | 1 | 1 | SALT |
| 8577 | 411 | 2.3r | M28-06 | OUT | 2026-01-05T09:15:21Z | 2026-01-05T09:15:29Z | 30.8 | 1105 | 57 | 4 | 24 | 25.6 | 1 | 1 | SALT |
| 8578 | 411 | 2.3r | M28-07 | OUT | 2026-01-05T09:16:21Z | 2026-01-05T09:16:28Z | 33.7 | 1209 | 56 | 4 | 23 | 25.7 | 1 | 1 | SALT |
| 8579 | 411 | 2.3r | M28-08 | OUT | 2026-01-05T09:17:17Z | 2026-01-05T09:17:24Z | 32.6 | 1171 | 55 | 4 | 22 | 24.6 | 1 | 1 | SALT |
| 8580 | 411 | 2.3r | M28-09 | OUT | 2026-01-05T09:18:14Z | 2026-01-05T09:18:18Z | 24.5 | 880 | 59 | 4 | 24 | 26.3 | 1 | 1 | SALT |
| 8581 | 411 | 2.3r | M28-10 | OUT | 2026-01-05T09:19:30Z | 2026-01-05T09:19:35Z | 29.7 | 1066 | 80 | 4 | 23 | 25.5 | 1 | 1 | SALT |
| 6790 | 414 | 2.3r | M77-01 | OUT | 2026-01-05T09:19:45Z | 2026-01-05T09:19:51Z | 25.6 | 921 | 17 | 4 | 22 | 22.8 | 0 | 0 | SALT |
| 8582 | 411 | 2.3r | M28-11 | OUT | 2026-01-05T09:20:29Z | 2026-01-05T09:20:37Z | 27.5 | 987 | 51 | 4 | 24 | 25.8 | 1 | 1 | SALT |
| 6791 | 414 | 2.3r | M77-02 | OUT | 2026-01-05T09:20:57Z | 2026-01-05T09:21:01Z | 23.0 | 1262 | 68 | 3 | 22 | 24.4 | 1 | 1 | SALT |
| 6792 | 414 | 2.3r | M77-03 | OUT | 2026-01-05T09:22:16Z | 2026-01-05T09:22:20Z | 22.8 | 1254 | 65 | 3 | 20 | 23.8 | 1 | 1 | SALT |
| 6793 | 414 | 2.3r | M77-04 | OUT | 2026-01-05T09:23:38Z | 2026-01-05T09:23:41Z | 28.6 | 1027 | 43 | 4 | 20 | 23.0 | 1 | 1 | SALT |
| 6794 | 414 | 2.3r | M77-05 | OUT | 2026-01-05T09:24:40Z | 2026-01-05T09:24:43Z | 27.9 | 1001 | 38 | 4 | 24 | 23.3 | 1 | 1 | SALT |
| 6795 | 414 | 2.3r | M77-06 | OUT | 2026-01-05T09:25:45Z | 2026-01-05T09:25:48Z | 25.8 | 927 | 52 | 4 | 20 | 23.1 | 1 | 1 | SALT |
| 6796 | 414 | 2.3r | M77-07 | OUT | 2026-01-05T09:26:56Z | 2026-01-05T09:26:59Z | 27.4 | 985 | 43 | 4 | 22 | 23.2 | 1 | 1 | SALT |
| 4255 | 417 | 2.3r | M123-01 | OUT | 2026-01-05T09:28:00Z | 2026-01-05T09:28:03Z | 29.0 | 1306 | 31 | 4 | 23 | 25.1 | 1 | 1 | SALT |
| 6797 | 414 | 2.3r | M77-08 | OUT | 2026-01-05T09:28:02Z | 2026-01-05T09:28:06Z | 31.2 | 1120 | 32 | 4 | 22 | 24.5 | 1 | 1 | SALT |
| 6798 | 414 | 2.3r | M77-09 | OUT | 2026-01-05T09:28:59Z | 2026-01-05T09:29:02Z | 26.1 | 938 | 0 | 4 | 20 | 22.5 | 0 | 1 | SALT |
| 4256 | 417 | 2.3r | M123-02 | OUT | 2026-01-05T09:29:05Z | 2026-01-05T09:29:10Z | 30.1 | 1029 | 55 | 5 | 23 | 25.0 | 1 | 1 | SALT |
| 4257 | 417 | 2.3r | M123-03 | OUT | 2026-01-05T09:30:05Z | 2026-01-05T09:30:11Z | 26.9 | 1210 | 7 | 4 | 24 | 26.5 | 1 | 1 | SALT |
| 6799 | 414 | 2.3r | M77-10 | OUT | 2026-01-05T09:30:10Z | 2026-01-05T09:30:15Z | 22.0 | 1208 | 69 | 3 | 21 | 23.2 | 0 | 1 | SALT |
| 4258 | 417 | 2.3r | M123-04 | OUT | 2026-01-05T09:31:11Z | 2026-01-05T09:31:15Z | 26.7 | 1202 | 19 | 4 | 24 | 25.2 | 1 | 1 | SALT |
| 6800 | 414 | 2.3r | M77-11 | OUT | 2026-01-05T09:31:30Z | 2026-01-05T09:31:38Z | 29.2 | 1049 | 20 | 4 | 22 | 23.9 | 0 | 1 | SALT |
| 4259 | 417 | 2.3r | M123-05 | OUT | 2026-01-05T09:32:21Z | 2026-01-05T09:32:25Z | 28.8 | 1292 | 8 | 4 | 25 | 25.5 | 1 | 1 | SALT |
| 6801 | 414 | 2.3r | M77-12 | OUT | 2026-01-05T09:32:32Z | 2026-01-05T09:32:39Z | 27.6 | 993 | 0 | 4 | 22 | 23.5 | 0 | 1 | SALT |
| 4260 | 417 | 2.3r | M123-06 | OUT | 2026-01-05T09:33:24Z | 2026-01-05T09:33:28Z | 24.2 | 1665 | 64 | 3 | 24 | 25.8 | 1 | 1 | SALT |
| 6802 | 414 | 2.3r | M77-13 | OUT | 2026-01-05T09:33:39Z | 2026-01-05T09:33:44Z | 24.4 | 878 | 74 | 4 | 23 | 23.3 | 0 | 1 | SALT |
| 4261 | 417 | 2.3r | M123-07 | OUT | 2026-01-05T09:34:37Z | 2026-01-05T09:34:44Z | 22.9 | 1028 | 79 | 4 | 25 | 26.0 | 1 | 1 | SALT |
| 6803 | 414 | 2.3r | M77-14 | OUT | 2026-01-05T09:34:53Z | 2026-01-05T09:34:59Z | 22.9 | 824 | 51 | 4 | 22 | 23.5 | 0 | 1 | SALT |
| 4262 | 417 | 2.3r | M123-08 | OUT | 2026-01-05T09:35:59Z | 2026-01-05T09:36:05Z | 33.4 | 1142 | 40 | 5 | 21 | 23.7 | 1 | 0 | SALT |
| 4263 | 417 | 2.3r | M123-09 | OUT | 2026-01-05T09:36:51Z | 2026-01-05T09:36:54Z | 29.3 | 1318 | 37 | 4 | 23 | 25.2 | 1 | 1 | NONE |
| 4264 | 417 | 2.3r | M123-10 | OUT | 2026-01-05T09:37:51Z | 2026-01-05T09:37:59Z | 27.7 | 1244 | 63 | 4 | 25 | 25.5 | 1 | 1 | NONE |
| 4265 | 417 | 2.3r | M123-11 | OUT | 2026-01-05T09:38:56Z | 2026-01-05T09:39:02Z | 22.5 | 1011 | 70 | 4 | 23 | 25.2 | 1 | 1 | NONE |
| 4266 | 417 | 2.3r | M123-12 | OUT | 2026-01-05T09:40:16Z | 2026-01-05T09:40:25Z | 27.6 | 1241 | 4 | 4 | 24 | 24.7 | 1 | 1 | SALT |
| 4267 | 417 | 2.3r | M123-13 | OUT | 2026-01-05T09:41:22Z | 2026-01-05T09:41:30Z | 25.1 | 1128 | 85 | 4 | 23 | 23.2 | 1 | 1 | SALT |
| 4268 | 417 | 2.3r | M123-14 | OUT | 2026-01-05T09:42:32Z | 2026-01-05T09:42:41Z | 22.7 | 1022 | 70 | 4 | 20 | 24.7 | 1 | 1 | SALT |
| 4269 | 417 | 2.3r | M123-15 | OUT | 2026-01-05T09:43:55Z | 2026-01-05T09:44:01Z | 26.9 | 1207 | 38 | 4 | 22 | 23.8 | 1 | 0 | SALT |
| 4270 | 417 | 2.3r | M123-16 | OUT | 2026-01-05T09:45:02Z | 2026-01-05T09:45:04Z | 27.7 | 1247 | 13 | 4 | 22 | 24.0 | 1 | 1 | NONE |
| 4271 | 417 | 2.3r | M123-17 | OUT | 2026-01-05T09:46:09Z | 2026-01-05T09:46:16Z | 30.5 | 1041 | 39 | 5 | 24 | 24.9 | 1 | 1 | SALT |
| 4272 | 417 | 2.3r | M123-18 | OUT | 2026-01-05T09:47:08Z | 2026-01-05T09:47:13Z | 28.8 | 1293 | 29 | 4 | 22 | 23.8 | 1 | 1 | SALT |
| 4273 | 417 | 2.3r | M123-19 | OUT | 2026-01-05T09:48:11Z | 2026-01-05T09:48:19Z | 26.6 | 1196 | 57 | 4 | 21 | 25.1 | 1 | 1 | SALT |
| 4274 | 417 | 2.3r | M123-20 | OUT | 2026-01-05T09:49:22Z | 2026-01-05T09:49:28Z | 22.0 | 989 | 58 | 4 | 23 | 25.9 | 1 | 1 | SALT |
| 8602 | 411 | 2.3r | M28-31 | OUT | 2026-01-05T09:40:03Z | 2026-01-05T09:50:39Z | 33.7 | 1212 | 48 | 4 | 22 | 25.4 | 1 | 1 | SALT |
| 8597 | 411 | 2.3r | M28-26 | OUT | 2026-01-05T09:35:34Z | 2026-01-05T09:50:39Z | 32.1 | 1154 | 39 | 4 | 23 | 25.1 | 1 | 1 | SALT |
| 8594 | 411 | 2.3r | M28-23 | OUT | 2026-01-05T09:32:29Z | 2026-01-05T09:50:40Z | 30.0 | 1076 | 47 | 4 | 25 | 25.2 | 1 | 1 | SALT |
| 8600 | 411 | 2.3r | M28-29 | OUT | 2026-01-05T09:38:10Z | 2026-01-05T09:50:41Z | 34.0 | 1223 | 48 | 4 | 23 | 24.4 | 1 | 1 | NONE |
| 8595 | 411 | 2.3r | M28-24 | OUT | 2026-01-05T09:33:29Z | 2026-01-05T09:50:41Z | 30.1 | 1081 | 53 | 4 | 23 | 25.0 | 1 | 1 | SALT |
| 8596 | 411 | 2.3r | M28-25 | OUT | 2026-01-05T09:34:30Z | 2026-01-05T09:50:41Z | 27.9 | 1003 | 41 | 4 | 21 | 24.0 | 1 | 0 | SALT |
| 8599 | 411 | 2.3r | M28-28 | OUT | 2026-01-05T09:37:19Z | 2026-01-05T09:50:41Z | 36.1 | 986 | 43 | 5 | 21 | 24.2 | 1 | 1 | SALT |
| 8604 | 411 | 2.3r | M28-33 | OUT | 2026-01-05T09:41:49Z | 2026-01-05T09:50:41Z | 31.9 | 1144 | 54 | 4 | 25 | 25.6 | 1 | 1 | SALT |
| 8598 | 411 | 2.3r | M28-27 | OUT | 2026-01-05T09:36:30Z | 2026-01-05T09:50:41Z | 35.7 | 1283 | 51 | 4 | 24 | 24.6 | 1 | 1 | SALT |
| 8601 | 411 | 2.3r | M28-30 | OUT | 2026-01-05T09:39:05Z | 2026-01-05T09:50:42Z | 30.9 | 1110 | 64 | 4 | 23 | 24.9 | 1 | 1 | NONE |
| 8609 | 411 | 2.3r | M28-38 | OUT | 2026-01-05T09:46:38Z | 2026-01-05T09:50:45Z | 34.0 | 1220 | 93 | 4 | 22 | 24.2 | 1 | 1 | SALT |
| 8613 | 411 | 2.3r | M28-42 | OUT | 2026-01-05T09:50:32Z | 2026-01-05T09:50:46Z | 30.2 | 1085 | 49 | 4 | 23 | 24.5 | 1 | 1 | SALT |
| 8608 | 411 | 2.3r | M28-37 | OUT | 2026-01-05T09:45:33Z | 2026-01-05T09:50:46Z | 27.4 | 985 | 59 | 4 | 23 | 26.3 | 1 | 1 | SALT |
| 8603 | 411 | 2.3r | M28-32 | OUT | 2026-01-05T09:40:57Z | 2026-01-05T09:50:46Z | 33.8 | 1214 | 61 | 4 | 23 | 25.2 | 1 | 1 | NONE |

… (14,451 more rows and more columns in the original file)

## gripcast\_unit\_config.json

[Open the file](inputs/gripcast_unit_config.json) · JSON data, 3 KB

```
{
  "site": "TWO-HEARTED-TP-2025-14",
  "exported": "2026-04-03T13:22:08Z",
  "firmware_history": [
    {
      "version": "2.1",
      "from": "2025-12-15"
    },
    {
      "version": "2.3",
      "from": "2026-02-02"
    }
  ],
  "segment_length_mi": 0.5,
  "class_limits": {
    "slippery_below": 0.3,
    "fair_below": 0.45
  },
  "store_and_forward_records": 20,
  "units": [
    {
      "unit": 411,
      "device_id": "KG-7301",
      "engine_ref_torque_lbft": 1650,
      "gear_ratios": [
        4.7,
        2.21,
        1.53,
        1.0,
        0.76,
        0.67
      ],
      "final_drive_ratio": 4.3,
      "driveline_efficiency": 0.88,
      "tire_rev_per_mile": 501,
      "drive_axle_load_lb": 34000,
      "road_temp_source": "J1939",
      "installed": "2025-12-09"
    },
    {
      "unit": 412,
      "device_id": "KG-7308",
      "engine_ref_torque_lbft": 1650,
      "gear_ratios": [
        4.7,
        2.21,
        1.53,
        1.0,
        0.76,
        0.67
      ],
      "final_drive_ratio": 4.3,
      "driveline_efficiency": 0.88,
      "tire_rev_per_mile": 501,
      "drive_axle_load_lb": 34000,
      "road_temp_source": "J1939",
      "installed": "2025-12-09"
    },
    {
      "unit": 414,
      "device_id": "KG-7315",
      "engine_ref_torque_lbft": 1650,
      "gear_ratios": [
        4.7,
        2.21,
        1.53,
        1.0,
        0.76,
        0.67
      ],
      "final_drive_ratio": 4.3,
      "driveline_efficiency": 0.88,
      "tire_rev_per_mile": 501,
      "drive_axle_load_lb": 34000,
      "road_temp_source": "J1939",
      "installed": "2025-12-10"
    },
    {
      "unit": 415,
      "device_id": "KG-7322",
      "engine_ref_torque_lbft": 1650,
      "gear_ratios": [
        4.7,
        2.21,
        1.53,
        1.0,
        0.76,
        0.67
      ],
      "final_drive_ratio": 4.3,
      "driveline_efficiency": 0.88,
      "tire_rev_per_mile": 501,
      "drive_axle_load_lb": 34000,
      "road_temp_source": "J1939",
      "installed": "2025-12-10"
    },
    {
      "unit": 417,
      "device_id": "KG-7329",
      "engine_ref_torque_lbft": 1650,
      "gear_ratios": [
        4.7,
        2.21,
        1.53,
        1.0,
        0.76,
        0.67
      ],
      "final_drive_ratio": 4.3,
      "driveline_efficiency": 0.88,
      "tire_rev_per_mile": 501,
      "drive_axle_load_lb": 34000,
      "road_temp_source": "J1939",
      "installed": "2025-12-11"
    },
    {
      "unit": 418,
      "device_id": "KG-7336",
      "engine_ref_torque_lbft": 1650,
      "gear_ratios": [
        4.7,
        2.21,
        1.53,
        1.0,
        0.76,
        0.67
      ],
      "final_drive_ratio": 4.3,
      "driveline_efficiency": 0.88,
      "tire_rev_per_mile": 501,
      "drive_axle_load_lb": 34000,
      "road_temp_source": "J1939",
      "installed": "2025-12-11"
    }
  ]
}
```

## kestrel\_TN-118\_how\_gripcast\_works.pdf

[Open the file](inputs/kestrel_TN-118_how_gripcast_works.pdf) · PDF, 55 KB

```
--- page 1 of 2 ---
Kestrel Mobility Software   TN-118 rev 4
Page 1
How GripCast works
Technical note TN-118, revision 4, January 2026. Applies to software 2.1 and later.
1. What it does
GripCast estimates how much grip the road offers the driven tires. It uses signals the truck already has
and adds no road-facing sensor. It gives one grip reading from 0 to 1 and one confidence figure from 0
to 100 for every segment the truck drives, in all conditions.
2. The two models
Tire model. When a tire drives the truck forward it turns slightly faster than the truck moves. That
difference is slip. GripCast works out the traction the driven tires are putting into the road for each
pound they carry:
traction = engine torque × gear ratio × axle ratio × driveline efficiency ÷ (tire radius × drive axle
load)
and compares it with the slip between wheel speed and satellite ground speed. The slope of traction
against slip falls as the road gets slicker. A recursive filter follows the slope, and a fitted curve turns it
into grip. Gear ratios, axle ratio, tire size and drive axle load are read from the unit configuration file.
Environment model. Road temperature, air temperature and wiper state go into a fitted model that
gives the grip usually found in those conditions.
Fusion. The two estimates are combined for each segment, each weighted by how certain it is at the
time. The segment reading is the weighted result.
3. Confidence
Confidence starts at 100. It comes down as the segment reading moves away from the environment
model, and for poor satellite reception or noisy wheel speeds. We suggest acting only on readings with
confidence of 80 or more.

--- page 2 of 2 ---
Kestrel Mobility Software   TN-118 rev 4
Page 2
4. Classes
Class
Grip reading
Suggested display
GOOD
0.45 and up
Green
FAIR
0.30 to below 0.45
Amber
SLIPPERY
Below 0.30
Red
5. Setup
Each truck needs a configuration entry with engine reference torque, gear ratios, axle ratio, driveline
efficiency, tire revolutions per mile and drive axle load. For trucks that carry a changing load, enter the
load at half full. The spreader should be behind the driven axles, so that the reading is taken before
fresh material reaches the tires.
6. Published results
Passenger and delivery fleet, Lower Peninsula, winter 2024-25, software 2.1, against an optical road
condition sensor.
Road condition
Segments
Class agreed
Dry
7,068
97%
Wet
2,736
88%
Snow or ice
1,596
69%
All
11,400
91%
7. Data link
The truck unit sends each segment record as soon as it is made. Without a cell link it stores up to 20
records and sends them when the link returns. When the store is full the oldest record is replaced.
```

## kestrel\_offer\_KQ-2607.pdf

[Open the file](inputs/kestrel_offer_KQ-2607.pdf) · PDF, 3 KB

```
Kestrel Mobility Software   Offer KQ-2607   6 July 2026
Page 1
Kestrel Mobility Software
400 West Liberty, Ann Arbor, Michigan
6 July 2026
Offer KQ-2607
Deborah Schultz, Vice President Engineering
Two Hearted Truck Equipment Co.
Newberry, Michigan
Dear Ms. Schultz,
Thank you for a season of work on GripCast. In January your trucks caught 91% of the segments your
own trailer found slippery, and only 11% of our SLIPPERY calls were wrong. We think the product is
ready for your 2027 trucks. We offer three ways forward.
1. Production
2. Starter
3. Trial extension
Trucks
40
12
The 6 trial trucks
Term
36 months from 1 October
2026
12 months from 1 October
2026
To 30 April 2027
Price
$38 per truck per month
$46 per truck per month
No license fee
One-time
charges
$9,500 integration
$3,200 setup
$2,400 data handling
Software
2.4 and all later releases
2.4 and all later releases
Any release, held fixed for the
season if you ask
Includes
Cab indicator, live map,
spreader interface
Cab indicator, live map
Trial screens and portal. Full
data access: tire model
output, slip, traction and
fusion weight for each
segment
Leaving early
Balance of term is due
Balance of term is due
30 days notice, nothing further
due
Trucks beyond the number in options 1 and 2 can be added at the same monthly rate. Prices hold until
Friday 14 August 2026. Options 1 and 2 may be shown to your customers as a WinterLink feature.
Option 3 may not be sold on, but your trial customer can keep using it.
Software 2.4 is ready now and deals with the false alarms Mr. Bradley raised. Jin Jacobs has written to
him separately.
I would be glad to talk it through.
Sincerely,
Grace Boudreaux
Director of Sales
```

## quick\_look\_vbradley.xlsx

[Open the file](inputs/quick_look_vbradley.xlsx) · Excel workbook, 7 KB

**Sheet: Quick look**

| GripCast trial, quick look |   |   |   |   |
|---|---|---|---|---|
| V. Bradley, 2 June 2026. Whole season, every trailer reading with a truck record on the same segment up to 30 minutes before it. |   |   |   |   |
| Trailer says | GripCast SLIPPERY | GripCast FAIR | GripCast GOOD | Total |
| SLIPPERY | 584 | 65 | 56 | 705 |
| FAIR | 162 | 135 | 74 | 371 |
| GOOD | 149 | 136 | 291 | 576 |
| Total | 895 | 336 | 421 | 1652 |
| Slippery segments caught | 0.8284 | Plan asks 80% or better |   |   |
| SLIPPERY calls that were wrong | 0.3475 | Plan asks 25% or less |   |   |
| Same class, all three | 0.6114 |   |   |   |
| My read: it finds the ice and cries wolf a bit too often. Sent to Kestrel 3 June. |   |   |   |   |

(1 chart on this sheet)

## reference\_friction\_runs.xlsx

[Open the file](inputs/reference_friction_runs.xlsx) · Excel workbook, 73 KB

**Sheet: Runs**

| Run | Storm | Date | Start (EST) | End (EST) | Truck followed | Route | Dir | Segments read | Notes |
|---|---|---|---|---|---|---|---|---|---|
| R001 | S01 | 2026-01-05 | 04:37 | 05:04 | 414 | M-77 Seney to Grand Marais | OUT | 25 |   |
| R002 | S01 | 2026-01-05 | 07:37 | 08:10 | 417 | M-123 Newberry toward Paradise | OUT | 31 |   |
| R003 | S01 | 2026-01-05 | 09:28 | 09:55 | 412 | M-28 Seney to Shingleton | IN | 28 |   |
| R004 | S01 | 2026-01-05 | 11:51 | 12:19 | 418 | M-123 Newberry toward Paradise | IN | 24 |   |
| R005 | S02 | 2026-01-09 | 05:52 | 06:19 | 417 | M-123 Newberry toward Paradise | OUT | 25 |   |
| R006 | S02 | 2026-01-09 | 07:39 | 08:08 | 414 | M-77 Seney to Grand Marais | OUT | 27 |   |
| R007 | S02 | 2026-01-09 | 08:39 | 09:12 | 414 | M-77 Seney to Grand Marais | IN | 28 |   |
| R008 | S02 | 2026-01-09 | 10:57 | 11:27 | 412 | M-28 Seney to Shingleton | IN | 32 | Held at the garage for fuel, caught up late |
| R009 | S03 | 2026-01-13 | 05:10 | 05:37 | 414 | M-77 Seney to Grand Marais | OUT | 28 |   |
| R010 | S03 | 2026-01-13 | 07:22 | 07:57 | 417 | M-123 Newberry toward Paradise | OUT | 35 |   |
| R011 | S03 | 2026-01-13 | 09:34 | 10:05 | 412 | M-28 Seney to Shingleton | IN | 33 |   |
| R012 | S03 | 2026-01-13 | 11:20 | 11:52 | 418 | M-123 Newberry toward Paradise | IN | 33 |   |
| R013 | S04 | 2026-01-16 | 04:10 | 04:43 | 417 | M-123 Newberry toward Paradise | OUT | 30 |   |
| R014 | S04 | 2026-01-16 | 06:48 | 07:16 | 414 | M-77 Seney to Grand Marais | OUT | 27 |   |
| R015 | S04 | 2026-01-16 | 08:48 | 09:19 | 415 | M-77 Seney to Grand Marais | OUT | 31 |   |
| R016 | S04 | 2026-01-16 | 10:56 | 11:18 | 412 | M-28 Seney to Shingleton | OUT | 22 |   |
| R017 | S05 | 2026-01-20 | 04:46 | 05:12 | 414 | M-77 Seney to Grand Marais | OUT | 25 |   |
| R018 | S05 | 2026-01-20 | 07:06 | 07:43 | 417 | M-123 Newberry toward Paradise | OUT | 33 |   |
| R019 | S05 | 2026-01-20 | 09:03 | 09:30 | 412 | M-28 Seney to Shingleton | OUT | 28 |   |
| R020 | S05 | 2026-01-20 | 11:10 | 11:40 | 418 | M-123 Newberry toward Paradise | IN | 28 |   |
| R021 | S06 | 2026-01-24 | 05:53 | 06:20 | 418 | M-123 Newberry toward Paradise | OUT | 26 |   |
| R022 | S06 | 2026-01-24 | 07:44 | 08:19 | 415 | M-77 Seney to Grand Marais | OUT | 33 |   |
| R023 | S06 | 2026-01-24 | 10:17 | 10:43 | 414 | M-77 Seney to Grand Marais | OUT | 23 |   |
| R024 | S07 | 2026-01-28 | 04:56 | 05:25 | 414 | M-77 Seney to Grand Marais | OUT | 25 |   |
| R025 | S07 | 2026-01-28 | 07:21 | 07:59 | 417 | M-123 Newberry toward Paradise | OUT | 34 |   |
| R026 | S07 | 2026-01-28 | 09:09 | 09:38 | 412 | M-28 Seney to Shingleton | OUT | 30 |   |
| R027 | S07 | 2026-01-28 | 11:25 | 11:53 | 418 | M-123 Newberry toward Paradise | IN | 26 |   |
| R028 | S08 | 2026-02-04 | 04:31 | 05:05 | 417 | M-123 Newberry toward Paradise | OUT | 31 |   |
| R029 | S08 | 2026-02-04 | 06:21 | 06:55 | 414 | M-77 Seney to Grand Marais | IN | 32 | Came across from the other route, joined behind |
| R030 | S08 | 2026-02-04 | 07:18 | 07:55 | 414 | M-77 Seney to Grand Marais | OUT | 33 |   |
| R031 | S08 | 2026-02-04 | 09:22 | 09:59 | 412 | M-28 Seney to Shingleton | OUT | 36 | Started late, trailer light |
| R032 | S09 | 2026-02-08 | 05:23 | 05:58 | 414 | M-77 Seney to Grand Marais | OUT | 33 | Started late, trailer light |
| R033 | S09 | 2026-02-08 | 07:21 | 08:01 | 414 | M-77 Seney to Grand Marais | OUT | 38 |   |
| R034 | S09 | 2026-02-08 | 09:07 | 09:58 | 417 | M-123 Newberry toward Paradise | IN | 39 | Came across from the other route, joined behind |
| R035 | S09 | 2026-02-08 | 10:46 | 11:19 | 418 | M-123 Newberry toward Paradise | OUT | 31 |   |
| R036 | S10 | 2026-02-13 | 04:38 | 05:20 | 417 | M-123 Newberry toward Paradise | OUT | 40 | Held at the garage for fuel, caught up late |
| R037 | S10 | 2026-02-13 | 06:43 | 07:22 | 414 | M-77 Seney to Grand Marais | OUT | 34 |   |
| R038 | S10 | 2026-02-13 | 09:05 | 09:38 | 415 | M-77 Seney to Grand Marais | OUT | 30 | Waited on plow to clear turnaround |
| R039 | S11 | 2026-02-18 | 04:30 | 05:07 | 415 | M-77 Seney to Grand Marais | OUT | 34 |   |
| R040 | S11 | 2026-02-18 | 07:32 | 08:06 | 418 | M-123 Newberry toward Paradise | OUT | 30 | Came across from the other route, joined behind |
| R041 | S11 | 2026-02-18 | 09:39 | 10:14 | 411 | M-28 Seney to Shingleton | IN | 32 | Started late, trailer light |
| R042 | S11 | 2026-02-18 | 11:18 | 11:52 | 417 | M-123 Newberry toward Paradise | IN | 30 | Started late, trailer light |
| R043 | S12 | 2026-02-23 | 05:21 | 05:54 | 417 | M-123 Newberry toward Paradise | OUT | 32 | Came across from the other route, joined behind |
| R044 | S12 | 2026-02-23 | 07:08 | 07:45 | 414 | M-77 Seney to Grand Marais | OUT | 35 |   |
| R045 | S12 | 2026-02-23 | 08:27 | 08:57 | 414 | M-77 Seney to Grand Marais | IN | 27 | Held at the garage for fuel, caught up late |
| R046 | S12 | 2026-02-23 | 10:11 | 10:44 | 412 | M-28 Seney to Shingleton | IN | 35 |   |
| R047 | S13 | 2026-03-03 | 04:11 | 04:50 | 414 | M-77 Seney to Grand Marais | OUT | 36 |   |
| R048 | S13 | 2026-03-03 | 05:35 | 06:21 | 414 | M-77 Seney to Grand Marais | IN | 40 | Held at the garage for fuel, caught up late |
| R049 | S13 | 2026-03-03 | 08:29 | 08:57 | 417 | M-123 Newberry toward Paradise | IN | 26 |   |
| R050 | S13 | 2026-03-03 | 09:58 | 10:39 | 418 | M-123 Newberry toward Paradise | OUT | 36 | Held at the garage for fuel, caught up late |
| R051 | S14 | 2026-03-11 | 04:54 | 05:30 | 414 | M-77 Seney to Grand Marais | OUT | 34 | Waited on plow to clear turnaround |
| R052 | S14 | 2026-03-11 | 06:56 | 07:27 | 414 | M-77 Seney to Grand Marais | OUT | 29 |   |
| R053 | S14 | 2026-03-11 | 08:31 | 09:02 | 417 | M-123 Newberry toward Paradise | IN | 30 |   |
| R054 | S14 | 2026-03-11 | 10:18 | 11:00 | 418 | M-123 Newberry toward Paradise | OUT | 39 | Started late, trailer light |
| R055 | S15 | 2026-03-19 | 04:51 | 05:29 | 414 | M-77 Seney to Grand Marais | OUT | 35 |   |
| R056 | S15 | 2026-03-19 | 08:10 | 08:40 | 417 | M-123 Newberry toward Paradise | OUT | 31 | Came across from the other route, joined behind |
| R057 | S15 | 2026-03-19 | 10:23 | 10:49 | 412 | M-28 Seney to Shingleton | IN | 28 | Came across from the other route, joined behind |

**Sheet: Readings**

| Run | Time (EST) | Segment | Dir | Truck followed | Trailer speed (mph) | Friction (mu) |
|---|---|---|---|---|---|---|
| R001 | 2026-01-05 04:37 | M77-14 | OUT | 414 | 23 | 0.23 |
| R001 | 2026-01-05 04:38 | M77-15 | OUT | 414 | 27 | 0.24 |
| R001 | 2026-01-05 04:39 | M77-16 | OUT | 414 | 22 | 0.18 |
| R001 | 2026-01-05 04:40 | M77-17 | OUT | 414 | 32 | 0.15 |
| R001 | 2026-01-05 04:41 | M77-18 | OUT | 414 | 27 | 0.29 |
| R001 | 2026-01-05 04:43 | M77-19 | OUT | 414 | 26 | 0.15 |
| R001 | 2026-01-05 04:44 | M77-20 | OUT | 414 | 25 | 0.21 |
| R001 | 2026-01-05 04:45 | M77-21 | OUT | 414 | 30 | 0.23 |
| R001 | 2026-01-05 04:46 | M77-22 | OUT | 414 | 24 | 0.26 |
| R001 | 2026-01-05 04:47 | M77-23 | OUT | 414 | 27 | 0.19 |
| R001 | 2026-01-05 04:48 | M77-24 | OUT | 414 | 27 | 0.42 |
| R001 | 2026-01-05 04:49 | M77-25 | OUT | 414 | 21 | 0.18 |
| R001 | 2026-01-05 04:51 | M77-26 | OUT | 414 | 27 | 0.23 |
| R001 | 2026-01-05 04:52 | M77-27 | OUT | 414 | 28 | 0.19 |
| R001 | 2026-01-05 04:53 | M77-28 | OUT | 414 | 23 | 0.21 |
| R001 | 2026-01-05 04:54 | M77-29 | OUT | 414 | 27 | 0.35 |
| R001 | 2026-01-05 04:55 | M77-30 | OUT | 414 | 27 | 0.22 |
| R001 | 2026-01-05 04:56 | M77-31 | OUT | 414 | 28 | 0.18 |
| R001 | 2026-01-05 04:57 | M77-32 | OUT | 414 | 29 | 0.2 |
| R001 | 2026-01-05 04:58 | M77-33 | OUT | 414 | 20 | 0.25 |
| R001 | 2026-01-05 05:00 | M77-34 | OUT | 414 | 24 | 0.21 |
| R001 | 2026-01-05 05:01 | M77-35 | OUT | 414 | 26 | 0.15 |
| R001 | 2026-01-05 05:02 | M77-36 | OUT | 414 | 31 | 0.17 |
| R001 | 2026-01-05 05:03 | M77-37 | OUT | 414 | 24 | 0.19 |
| R001 | 2026-01-05 05:04 | M77-38 | OUT | 414 | 35 | 0.45 |
| R002 | 2026-01-05 07:37 | M123-17 | OUT | 417 | 30 | 0.19 |
| R002 | 2026-01-05 07:38 | M123-18 | OUT | 417 | 32 | 0.23 |
| R002 | 2026-01-05 07:39 | M123-19 | OUT | 417 | 29 | 0.3 |
| R002 | 2026-01-05 07:40 | M123-20 | OUT | 417 | 27 | 0.28 |
| R002 | 2026-01-05 07:41 | M123-21 | OUT | 417 | 21 | 0.24 |
| R002 | 2026-01-05 07:43 | M123-22 | OUT | 417 | 28 | 0.19 |
| R002 | 2026-01-05 07:44 | M123-23 | OUT | 417 | 27 | 0.27 |
| R002 | 2026-01-05 07:45 | M123-24 | OUT | 417 | 28 | 0.22 |
| R002 | 2026-01-05 07:46 | M123-25 | OUT | 417 | 30 | 0.24 |
| R002 | 2026-01-05 07:48 | M123-26 | OUT | 417 | 30 | 0.26 |
| R002 | 2026-01-05 07:48 | M123-27 | OUT | 417 | 30 | 0.2 |
| R002 | 2026-01-05 07:49 | M123-28 | OUT | 417 | 27 | 0.31 |
| R002 | 2026-01-05 07:50 | M123-29 | OUT | 417 | 24 | 0.26 |
| R002 | 2026-01-05 07:52 | M123-30 | OUT | 417 | 31 | 0.19 |
| R002 | 2026-01-05 07:53 | M123-31 | OUT | 417 | 27 | 0.15 |
| R002 | 2026-01-05 07:54 | M123-32 | OUT | 417 | 29 | 0.2 |
| R002 | 2026-01-05 07:55 | M123-33 | OUT | 417 | 25 | 0.26 |
| R002 | 2026-01-05 07:57 | M123-34 | OUT | 417 | 34 | 0.25 |
| R002 | 2026-01-05 07:58 | M123-35 | OUT | 417 | 27 | 0.28 |
| R002 | 2026-01-05 07:59 | M123-36 | OUT | 417 | 29 | 0.48 |
| R002 | 2026-01-05 08:00 | M123-37 | OUT | 417 | 25 | 0.25 |
| R002 | 2026-01-05 08:01 | M123-38 | OUT | 417 | 35 | 0.43 |
| R002 | 2026-01-05 08:02 | M123-39 | OUT | 417 | 29 | 0.2 |
| R002 | 2026-01-05 08:03 | M123-40 | OUT | 417 | 29 | 0.27 |
| R002 | 2026-01-05 08:04 | M123-41 | OUT | 417 | 29 | 0.46 |
| R002 | 2026-01-05 08:05 | M123-42 | OUT | 417 | 30 | 0.51 |
| R002 | 2026-01-05 08:06 | M123-43 | OUT | 417 | 30 | 0.49 |
| R002 | 2026-01-05 08:07 | M123-44 | OUT | 417 | 30 | 0.44 |
| R002 | 2026-01-05 08:08 | M123-45 | OUT | 417 | 33 | 0.46 |
| R002 | 2026-01-05 08:09 | M123-46 | OUT | 417 | 30 | 0.3 |
| R002 | 2026-01-05 08:10 | M123-47 | OUT | 417 | 26 | 0.22 |
| R003 | 2026-01-05 09:28 | M28-45 | IN | 412 | 32 | 0.29 |
| R003 | 2026-01-05 09:29 | M28-44 | IN | 412 | 31 | 0.39 |
| R003 | 2026-01-05 09:30 | M28-43 | IN | 412 | 33 | 0.45 |

… (1,707 more rows in the original file)

**Sheet: Storms**

| Storm | Date | Weather | Driver and crew remarks (from shift sheets) |
|---|---|---|---|
| S01 | 2026-01-05 | Lake-effect, steady all morning | 411: nothing to report |
| S02 | 2026-01-09 | Lake-effect, dropping temperature | 414: reads about what I feel under me |
| S03 | 2026-01-13 | Wet snow turning to slush | 417: amber up every hill on 123, road was wet, not slick |
| S04 | 2026-01-16 | Heavy lake-effect, 9 in at Grand Marais | 414: long day, no complaints about the box |
| S05 | 2026-01-20 | Arctic air, blowing snow over old pack | 412: red on M-28 where it was blown bare. Ground blizzard |
| S06 | 2026-01-24 | Lake-effect | 418: good on the hills by the falls |
| S07 | 2026-01-28 | Heavy lake-effect | 415: no complaints |
| S08 | 2026-02-04 | Freezing drizzle, started before shift | 412: green going out to Shingleton and I could not stop at the crossing |
| S09 | 2026-02-08 | Below zero at start, blowing snow | 411: ran sand at the intersections only. 414 did all of 77, 415 down for a hose |
| S10 | 2026-02-13 | Cleared overnight, wet road froze | 415: black ice on the flat stretches, showed green. Went red once I was pulling a hill |
| S11 | 2026-02-18 | Lake-effect | 417: amber when it is bare, I have quit looking at it |
| S12 | 2026-02-23 | Single digits, blowing snow | 414: sand on the hills, rest left alone |
| S13 | 2026-03-03 | Freezing drizzle off the lake | 418: some of it red, some not, all of it was ice |
| S14 | 2026-03-11 | Wet road froze before daylight, clear | 415: looked dry, was not. Salted it all on feel |
| S15 | 2026-03-19 | Wet snow near freezing | 411: modem light off most of the stretch, same as always |

**Sheet: Trailer notes**

- Reference friction readings, winter 2026 trial TP-2025-14
- Kept by Elizabeth Soto
- Towed friction trailer, single measuring wheel at fixed slip, dry (no water film). One figure per half-mile segment, average of the one-second readings, left wheel path.
- Pickup and trailer ran behind the plow truck named in the Truck followed column, same lane, same direction.
- Time is when the trailer left the segment. The trailer logger clock stayed on Eastern Standard Time all season, including after 8 March.
- Static check with the hanging weight at the start of every run day: within 0.01 all season. New measuring tire fitted 2 February, check repeated, no change.
- Segments where the trailer was lifted (rail crossing, parked cars) were left out.

## trial\_plan\_TP-2025-14\_revB.docx

[Open the file](inputs/trial_plan_TP-2025-14_revB.docx) · Word document, 39 KB

TP-2025-14 Rev B, 5 December 2025  
Prepared by Vernon Bradley, Advanced Systems  
Approved by Deborah Schultz, Vice President Engineering

#### 1. Why we are doing this

WinterLink, our truck telematics package, reports position, blade, spreader and road temperature. Customers have asked whether the truck can also tell them how slick the road is. Kestrel Mobility Software of Ann Arbor sells GripCast, software that estimates tire-road grip from signals already on the truck network, with no added road sensor. We want to know whether it is good enough to sell on 2027 trucks, and for what.

#### 2. What we might use it for

| **Use**          | **What the customer would see**                                                                                                                                                                  |
|------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A. Cab indicator | A green, amber or red light on the WinterLink screen for the driver: GOOD, FAIR or SLIPPERY for the segment just driven.                                                                         |
| B. Live grip map | A map on the garage screen, colored by the latest reading on each half mile, so the foreman can send trucks. The road commission would like to pass the map on to a public road conditions page. |
| C. Auto-rate     | The spreader controller sets the salt rate from the grip reading. The driver can override.                                                                                                       |

#### 3. Trucks and routes

Six Two Hearted trucks in regular service with the Tahquamenon Area Road Commission, on three state highway routes. Superintendent Debra Brown has agreed to the trial and to the trailer running behind her trucks. The reading shows on the trial screens for information. Drivers have been told to plow and spread on their own judgment, as they always have.

| **Route**                      | **Trucks** | **Length** | **Character**                               |
|--------------------------------|------------|------------|---------------------------------------------|
| M-28 Seney to Shingleton       | 411, 412   | 25 mi      | Straight, through the Seney swamp           |
| M-77 Seney to Grand Marais     | 414, 415   | 25 mi      | Rolling, heavy lake-effect at the north end |
| M-123 Newberry toward Paradise | 417, 418   | 30 mi      | Rolling, wooded                             |

Each route is cut into half-mile segments. GripCast gives one reading per segment. The truck unit sends it over the cell network.

#### 4. Reference

Elizabeth Soto will tow the friction trailer behind a plow in the same lane and log one reading per half-mile segment. She will follow as closely as is safe. Where she falls behind, readings up to 30 minutes after the plow will be kept. Target is four runs a storm, shared between the routes.

Trailer readings below 0.30 count as slippery, 0.30 to below 0.45 as fair, 0.45 and above as good. GripCast uses the same limits.

We aim for about 15 storms between early January and the end of March. Kestrel will get the trailer readings when the trial closes.

#### 5. Pass marks

Agreed with Deborah Schultz and Roger Parker before the first storm.

| **Use**          | **Pass mark**                                                                                                          |
|------------------|------------------------------------------------------------------------------------------------------------------------|
| A. Cab indicator | Catches at least 80% of the segments the trailer finds slippery, and no more than 25% of its SLIPPERY calls are wrong. |
| B. Live grip map | Meets A. Also, on each route, at least 95% of the segments driven reach the server within 10 minutes.                  |
| C. Auto-rate     | Meets A. Also, reads within 0.10 of the trailer on at least 80% of segments.                                           |

#### 6. Who does what

- Vernon Bradley: runs the trial, does the analysis, writes the report.

- Elizabeth Soto: friction trailer and reference log.

- Maria Reyes: WinterLink data, portal exports, truck and route records.

- Jin Jacobs, Kestrel: unit setup and software support.

- Debra Brown, Tahquamenon Area Road Commission: trucks, drivers, shift sheets.

#### 7. Changes since Rev A

Route M-123 added. Unit 417 replaces 416, which went to another customer. Auto-rate pass mark added at Roger Parker’s request.

## trial\_trucks\_and\_routes.xlsx

[Open the file](inputs/trial_trucks_and_routes.xlsx) · Excel workbook, 12 KB

**Sheet: Build sheets**

| Item | Unit 411 | Unit 412 | Unit 414 | Unit 415 | Unit 417 | Unit 418 |
|---|---|---|---|---|---|---|
| Chassis | Conventional 6x4, 47X | Conventional 6x4, 47X | Conventional 6x4, 47X | Conventional 6x4, 47X | Conventional 6x4, 47X | Conventional 6x4, 47X |
| Engine | Cummins X12, 455 hp | Cummins X12, 455 hp | Cummins X12, 455 hp | Cummins X12, 455 hp | Cummins X12, 455 hp | Cummins X12, 455 hp |
| Peak torque, 100% reference (lb-ft) | 1650 | 1650 | 1650 | 1650 | 1650 | 1650 |
| Transmission | Allison 4500 RDS, 6 speed | Allison 4500 RDS, 6 speed | Allison 4500 RDS, 6 speed | Allison 4500 RDS, 6 speed | Allison 4500 RDS, 6 speed | Allison 4500 RDS, 6 speed |
| Gear ratios 1 to 6 | 4.70 / 2.21 / 1.53 / 1.00 / 0.76 / 0.67 | 4.70 / 2.21 / 1.53 / 1.00 / 0.76 / 0.67 | 4.70 / 2.21 / 1.53 / 1.00 / 0.76 / 0.67 | 4.70 / 2.21 / 1.53 / 1.00 / 0.76 / 0.67 | 4.70 / 2.21 / 1.53 / 1.00 / 0.76 / 0.67 | 4.70 / 2.21 / 1.53 / 1.00 / 0.76 / 0.67 |
| Driven axles | Tandem, 46,000 lb | Tandem, 46,000 lb | Tandem, 46,000 lb | Tandem, 46,000 lb | Tandem, 46,000 lb | Tandem, 46,000 lb |
| Axle ratio | 4.3 | 4.3 | 4.3 | 4.3 | 5.38 | 4.3 |
| Drive tires | 11R22.5, 501 rev/mile | 11R22.5, 501 rev/mile | 11R22.5, 501 rev/mile | 11R22.5, 501 rev/mile | 11R22.5, 501 rev/mile | 11R22.5, 501 rev/mile |
| Front axle weight, empty hopper (lb) | 17000 | 17000 | 17000 | 17000 | 17000 | 17000 |
| Drive tandem weight, empty hopper (lb) | 24500 | 24500 | 24500 | 24500 | 24500 | 24500 |
| Front axle weight, full hopper (lb) | 21500 | 21500 | 21500 | 21500 | 21500 | 21500 |
| Drive tandem weight, full hopper (lb) | 43500 | 43500 | 43500 | 43500 | 43500 | 43500 |
| Front plow | 12 ft reversible | 12 ft reversible | 12 ft reversible | 12 ft reversible | 12 ft reversible | 12 ft reversible |
| Wing | None | None | None | None | 10 ft right hand | None |
| Underbody blade | 10 ft | 10 ft | 10 ft | 10 ft | 10 ft | 10 ft |
| Spreader | V-hopper, rear spinner, ground-speed control | V-hopper, rear spinner, ground-speed control | V-hopper, rear spinner, ground-speed control | V-hopper, rear spinner, ground-speed control | V-hopper, rear spinner, ground-speed control | V-hopper, rear spinner, ground-speed control |
| Road temperature sensor | Infrared, mirror bracket | Infrared, mirror bracket | Infrared, mirror bracket | Infrared, mirror bracket | Infrared, mirror bracket | Infrared, mirror bracket |
| Work order | WO-24117 | WO-24118 | WO-24126 | WO-24127 | WO-25009 | WO-24131 |
| Delivered | 2024-09-18 | 2024-09-20 | 2024-10-09 | 2024-10-11 | 2025-08-27 | 2024-10-22 |

**Sheet: Route segments**

| Segment | Route | Order outbound | Mile from | Mile to | Average grade outbound (%) |
|---|---|---|---|---|---|
| M28-01 | M-28 Seney to Shingleton | 1 | 0 | 0.5 | -0.1 |
| M28-02 | M-28 Seney to Shingleton | 2 | 0.5 | 1 | 0.3 |
| M28-03 | M-28 Seney to Shingleton | 3 | 1 | 1.5 | 0 |
| M28-04 | M-28 Seney to Shingleton | 4 | 1.5 | 2 | 0.3 |
| M28-05 | M-28 Seney to Shingleton | 5 | 2 | 2.5 | 0 |
| M28-06 | M-28 Seney to Shingleton | 6 | 2.5 | 3 | -0.2 |
| M28-07 | M-28 Seney to Shingleton | 7 | 3 | 3.5 | 0.2 |
| M28-08 | M-28 Seney to Shingleton | 8 | 3.5 | 4 | -0.1 |
| M28-09 | M-28 Seney to Shingleton | 9 | 4 | 4.5 | 0.1 |
| M28-10 | M-28 Seney to Shingleton | 10 | 4.5 | 5 | 0.3 |
| M28-11 | M-28 Seney to Shingleton | 11 | 5 | 5.5 | 0.2 |
| M28-12 | M-28 Seney to Shingleton | 12 | 5.5 | 6 | 0.1 |
| M28-13 | M-28 Seney to Shingleton | 13 | 6 | 6.5 | -0.2 |
| M28-14 | M-28 Seney to Shingleton | 14 | 6.5 | 7 | 0 |
| M28-15 | M-28 Seney to Shingleton | 15 | 7 | 7.5 | -0.2 |
| M28-16 | M-28 Seney to Shingleton | 16 | 7.5 | 8 | 0.3 |
| M28-17 | M-28 Seney to Shingleton | 17 | 8 | 8.5 | 0.1 |
| M28-18 | M-28 Seney to Shingleton | 18 | 8.5 | 9 | 0.2 |
| M28-19 | M-28 Seney to Shingleton | 19 | 9 | 9.5 | 0.2 |
| M28-20 | M-28 Seney to Shingleton | 20 | 9.5 | 10 | 0.1 |
| M28-21 | M-28 Seney to Shingleton | 21 | 10 | 10.5 | -0.1 |
| M28-22 | M-28 Seney to Shingleton | 22 | 10.5 | 11 | 0 |
| M28-23 | M-28 Seney to Shingleton | 23 | 11 | 11.5 | 0 |
| M28-24 | M-28 Seney to Shingleton | 24 | 11.5 | 12 | -0.1 |
| M28-25 | M-28 Seney to Shingleton | 25 | 12 | 12.5 | 0 |
| M28-26 | M-28 Seney to Shingleton | 26 | 12.5 | 13 | -0.2 |
| M28-27 | M-28 Seney to Shingleton | 27 | 13 | 13.5 | 0 |
| M28-28 | M-28 Seney to Shingleton | 28 | 13.5 | 14 | -0.1 |
| M28-29 | M-28 Seney to Shingleton | 29 | 14 | 14.5 | 0 |
| M28-30 | M-28 Seney to Shingleton | 30 | 14.5 | 15 | 0.5 |
| M28-31 | M-28 Seney to Shingleton | 31 | 15 | 15.5 | -0.1 |
| M28-32 | M-28 Seney to Shingleton | 32 | 15.5 | 16 | 0.2 |
| M28-33 | M-28 Seney to Shingleton | 33 | 16 | 16.5 | -0.3 |
| M28-34 | M-28 Seney to Shingleton | 34 | 16.5 | 17 | 0.1 |
| M28-35 | M-28 Seney to Shingleton | 35 | 17 | 17.5 | 0.2 |
| M28-36 | M-28 Seney to Shingleton | 36 | 17.5 | 18 | 0.1 |
| M28-37 | M-28 Seney to Shingleton | 37 | 18 | 18.5 | 0 |
| M28-38 | M-28 Seney to Shingleton | 38 | 18.5 | 19 | 0.1 |
| M28-39 | M-28 Seney to Shingleton | 39 | 19 | 19.5 | 0.2 |
| M28-40 | M-28 Seney to Shingleton | 40 | 19.5 | 20 | 0.5 |
| M28-41 | M-28 Seney to Shingleton | 41 | 20 | 20.5 | -0.3 |
| M28-42 | M-28 Seney to Shingleton | 42 | 20.5 | 21 | 0.1 |
| M28-43 | M-28 Seney to Shingleton | 43 | 21 | 21.5 | 0.3 |
| M28-44 | M-28 Seney to Shingleton | 44 | 21.5 | 22 | 0.2 |
| M28-45 | M-28 Seney to Shingleton | 45 | 22 | 22.5 | 0.3 |
| M28-46 | M-28 Seney to Shingleton | 46 | 22.5 | 23 | 0.3 |
| M28-47 | M-28 Seney to Shingleton | 47 | 23 | 23.5 | 0 |
| M28-48 | M-28 Seney to Shingleton | 48 | 23.5 | 24 | 0 |
| M28-49 | M-28 Seney to Shingleton | 49 | 24 | 24.5 | -0.3 |
| M28-50 | M-28 Seney to Shingleton | 50 | 24.5 | 25 | -0.1 |
| M77-01 | M-77 Seney to Grand Marais | 1 | 0 | 0.5 | -1.7 |
| M77-02 | M-77 Seney to Grand Marais | 2 | 0.5 | 1 | 3.6 |
| M77-03 | M-77 Seney to Grand Marais | 3 | 1 | 1.5 | 4.3 |
| M77-04 | M-77 Seney to Grand Marais | 4 | 1.5 | 2 | -0.1 |
| M77-05 | M-77 Seney to Grand Marais | 5 | 2 | 2.5 | 0.4 |
| M77-06 | M-77 Seney to Grand Marais | 6 | 2.5 | 3 | 0.3 |
| M77-07 | M-77 Seney to Grand Marais | 7 | 3 | 3.5 | -0.7 |
| M77-08 | M-77 Seney to Grand Marais | 8 | 3.5 | 4 | -2.3 |
| M77-09 | M-77 Seney to Grand Marais | 9 | 4 | 4.5 | -3.1 |

… (103 more rows in the original file)
