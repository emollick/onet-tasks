# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-07-29\_mccoy\_what\_the\_pictures\_need.eml

[Open the file](inputs/2026-07-29_mccoy_what_the_pictures_need.eml) · email, 2 KB

```
From: Evelyn McCoy <emccoy@echocliffsriver.org>
To: Jeffrey Rios <jrios@echocliffsriver.org>
Cc: James Black <jblack@echocliffsriver.org>
Date: Wed, 29 Jul 2026 10:42:07 -0700
Subject: What I need from the pictures, next two years

Jeff,

You asked for this in one place. This covers October 2026 through October 2028, all 28 stations.

1. Timing. A frame every 15 minutes, 07:00 through 17:45, every day of the year. That's 44 a day. The dam's release goes up and down inside a day and hourly frames step right over the peaks, which is why the last two years of sandbar area don't line up with the gauges. If a station truly can't carry 15 minutes through the winter I can live with every 30 from November 1 through the end of February. Hourly is no use to me any more.

2. Clock. I match each frame to the gauge record, so I have to know when every frame was taken to within 5 minutes, all season.

3. Detail. At the middle of the bar one pixel should cover no more than 10 cm of sand, and that goes for both directions, across the picture and away from the camera. We digitize the water's edge and it runs every which way.

4. Framing. The whole width of the bar, plus a spare 10% of the bar width at each end, because the bars move. If a station can't give me both 3 and 4, the whole bar wins. Tell me which ones and what pixel size I'm getting so I can put it in the error budget.

5. Light. Half of these bars are in full sun and half in deep shade at the same moment and I need to see sand and water's edge in both. I've put down a three-frame bracket at -2, 0 and +2, large JPEG, for every time step.

6. Please don't move any cameras. The whole series is measured off the same viewpoints.

Any gap longer than two weeks in winter costs me that season's sediment budget at that bar, so gaps matter more to me than prettiness.

Thanks,
Evelyn

Evelyn McCoy
Lead scientist, Echo Cliffs River Science
Flagstaff, AZ
```

## 2026-08-05\_morris\_equipment\_award.eml

[Open the file](inputs/2026-08-05_morris_equipment_award.eml) · email, 1 KB

```
From: Christine Morris <cmorris@echocliffsriver.org>
To: Jeffrey Rios <jrios@echocliffsriver.org>
Date: Wed, 05 Aug 2026 14:15:51 -0700
Subject: Camera equipment award, what you have to spend

Hi Jeff,

The amendment came through. Here's how it works for the camera stations.

- $12,000 for equipment and parts. It covers whatever goes out in October and anything you hold for the April trip. One pot, no top-up.
- Has to be spent by June 30, 2027.
- Labor is not in it. Scott and Sean are already in the operating budget for the bench hours you gave me, so there's no overtime and no outside shop.
- Nothing with a monthly bill. The award can't carry service plans past its end date and I don't have another place to put them.
- After this, the camera line in the regular budget goes back to $2,000 a year for replacements. If the new setup is going to cost more than that to keep running, I need to hear it now and not next fall.

I'll need a total by October and April in the write-up so I can set up the two purchase orders.

Christine

Christine Morris
Finance and grants, Echo Cliffs River Science
```

## MK2-E1\_station\_wiring.pdf

[Open the file](inputs/MK2-E1_station_wiring.pdf) · PDF, 3 KB

```
20 W PANEL
16.7 x 13.8 in
on existing bracket
CONTROLLER C-1
PWM, LED screen
LVD 11.5 V
PV / BATT / LOAD
BATTERY A-18
12 V 18 Ah AGM
fresh each fall
CONVERTER B-1
12 V in, 7.98 V out
5 A
CAMERA
EOS Rebel T7
DC coupler in grip
INTERVALOMETER
stand-alone
2 x AAA
16 AWG
F1  7.5 A, at battery +
14 AWG
LOAD
18 AWG
24 AWG
1.8 m
shutter cable,
2.5 mm plug
BATTERY BOX (controller inside lid, panel outside)
CAMERA BOX, acrylic window, gasketed lid, desiccant can
Notes
1. Single line shown; negative runs with each positive, common at controller.
2. Camera switch stays ON, auto power-off 30 s, manual focus, card release lock off.
3. Intervalometer: first frame 07:00, every 60 min, last frame 17:00.
4. Converter lives on the box floor; extra lead is coiled behind the body.
ECHO CLIFFS RIVER SCIENCE, FLAGSTAFF AZ
MARK II CAMERA STATION, WIRING
Dwg MK2-E1   Rev C   2021-03-02
Drawn JB   Checked SS
Not to scale
```

## bench\_notes\_june-july\_2026.docx

[Open the file](inputs/bench_notes_june-july_2026.docx) · Word document, 38 KB

**Bench notes, June and July 2026**

Sean Carpenter. Written up from my notebook July 31. Everything on the bench supply at 12.6 V unless it says otherwise. Cold runs are the chest freezer at -10 C, gear soaked overnight.

**1. What each piece draws sitting there**

| **piece**                                                 | **mA at 12.6 V** | **remarks**                                                       |
|-----------------------------------------------------------|------------------|-------------------------------------------------------------------|
| C-1 controller (Mark II)                                  | 11.2             | screen never goes all the way off                                 |
| B-1 converter, output connected, nothing happening        | 13.1             |                                                                   |
| T7 body asleep on the coupler, seen from the battery side | 4.9              | 18.0 together with B-1                                            |
| C-2 controller                                            | 0.4              |                                                                   |
| C-3 controller                                            | 12.3             | sits hunting for sun in the dark                                  |
| T-1 board                                                 | 0.3              |                                                                   |
| T-2 board                                                 | 0.6              | B-1 reads zero when it's on the far side of T-2's switched output |
| T-3 board                                                 | 3.9              | not counting the sending                                          |
| L-20 battery                                              | 3.0              | its own BMS, all the time                                         |

**2. Scope runs**

All four are in bench_traces_july.csv, 50 samples a second. Amps are measured on the battery side going into B-1 (into T-2 for run T4), volts at the camera end of the lead, card_lamp is 1 while the card light is on. Controller draw is not in the traces. Timer trips at about 2 s.

| **run** | **temp** | **set-up**                                                         | **shot**                                          |
|---------|----------|--------------------------------------------------------------------|---------------------------------------------------|
| T1      | 21 C     | Mark II as built: 24 AWG lead, 1.8 m, body asleep between shots    | one large JPEG                                    |
| T2      | -10 C    | same as T1                                                         | one large JPEG (see 3)                            |
| T3      | -10 C    | R-1 rail kit, body asleep between shots                            | three-frame bracket, large JPEG                   |
| T4      | -10 C    | R-1 rail kit, T-2 cutting power between shots, on-time set to 20 s | one RAW. Picked it because it's the longest write |

**3. Freezer, repeat triggers**

Twenty triggers each, on both shop beaters (T7-001 and T7-002, retired, kept for testing) with the same result, so I don't think it's the body.

| **harness**  | **21 C**        | **5 C** | **-5 C** | **-10 C** |
|--------------|-----------------|---------|----------|-----------|
| Mark II lead | 0 of 20 stopped | 0 of 20 | 2 of 20  | 6 of 20   |
| R-1 kit      | 0 of 20         | 0 of 20 | 0 of 20  | 0 of 20   |

"Stopped" means shutter goes or half goes, card light never comes on, and it ignores every trigger after that. Left one like that over a weekend, still stopped Monday. Warming it up doesn't help. Pull the coupler, count to five, plug it back in and it shoots. Supply sat at 12.6 the whole time.

**4. Long run with T-2 switching the power**

Ran T7-002 on the shelf at 44 shots a day from June 8 to July 17, power cut between shots. No missed shots. T-2 card has a line for every one.

Camera date was right until July 3. From July 4 on, the files are dated 01/01/2017 and the clock starts over each time it powers up. Set it again, it held 24 days on the next go before I needed it for something else. Doesn't stop it shooting.

Tried to set the three-frame bracket Evelyn wants for this run. First shot after a power cut comes up as a plain single frame, bracket gone. Same as it does when you turn the switch off. Tried it on two bodies.

**5. Lenses on the switched rig**

Focused on the brick chimney across the lot, 110 m, taped, then 40 power-ups each. EF 50mm f/1.8 STM: focus had moved in 5 of the 40, ring still taped. EF 50mm f/1.4 USM: 0 of 40.

**6. Odds and ends**

File sizes, averaged over 60 canyon frames re-shot off a print: RAW 27.5 MB, large JPEG 8.4 MB.

P-20 panel on the shop roof two weeks in May with dust on it, charging an A-18: 0.80 Ah into the battery per peak sun hour, after all the losses. Same number with C-1 and C-2 within a couple percent.

B-1 is fine at 7.98 V out, hot or cold. Good for 5 A. No need to change it that I can see.

R-1 cap is the polymer type. The regular can type I had in the drawer was no better than nothing at -10.

## bench\_traces\_july.csv

[Open the file](inputs/bench_traces_july.csv) · CSV table, 132 KB

| run | t\_s | batt\_side\_A | camera\_rail\_V | card\_lamp |
|---|---|---|---|---|
| T1 | 0.00 | 0.0186 | 7.97 | 0 |
| T1 | 0.02 | 0.0175 | 7.98 | 0 |
| T1 | 0.04 | 0.0168 | 7.99 | 0 |
| T1 | 0.06 | 0.0173 | 7.99 | 0 |
| T1 | 0.08 | 0.0178 | 8.00 | 0 |
| T1 | 0.10 | 0.0181 | 7.97 | 0 |
| T1 | 0.12 | 0.0181 | 7.98 | 0 |
| T1 | 0.14 | 0.0188 | 7.96 | 0 |
| T1 | 0.16 | 0.0180 | 7.96 | 0 |
| T1 | 0.18 | 0.0189 | 7.96 | 0 |
| T1 | 0.20 | 0.0183 | 7.98 | 0 |
| T1 | 0.22 | 0.0185 | 7.98 | 0 |
| T1 | 0.24 | 0.0185 | 7.99 | 0 |
| T1 | 0.26 | 0.0184 | 7.98 | 0 |
| T1 | 0.28 | 0.0183 | 7.98 | 0 |
| T1 | 0.30 | 0.0182 | 7.97 | 0 |
| T1 | 0.32 | 0.0188 | 8.00 | 0 |
| T1 | 0.34 | 0.0186 | 7.96 | 0 |
| T1 | 0.36 | 0.0178 | 7.98 | 0 |
| T1 | 0.38 | 0.0184 | 7.98 | 0 |
| T1 | 0.40 | 0.0181 | 8.00 | 0 |
| T1 | 0.42 | 0.0170 | 7.97 | 0 |
| T1 | 0.44 | 0.0182 | 7.97 | 0 |
| T1 | 0.46 | 0.0171 | 7.99 | 0 |
| T1 | 0.48 | 0.0185 | 7.98 | 0 |
| T1 | 0.50 | 0.0180 | 7.98 | 0 |
| T1 | 0.52 | 0.0173 | 7.99 | 0 |
| T1 | 0.54 | 0.0181 | 7.99 | 0 |
| T1 | 0.56 | 0.0185 | 8.00 | 0 |
| T1 | 0.58 | 0.0182 | 7.98 | 0 |
| T1 | 0.60 | 0.0185 | 7.96 | 0 |
| T1 | 0.62 | 0.0188 | 7.98 | 0 |
| T1 | 0.64 | 0.0188 | 7.99 | 0 |
| T1 | 0.66 | 0.0179 | 7.98 | 0 |
| T1 | 0.68 | 0.0183 | 7.97 | 0 |
| T1 | 0.70 | 0.0191 | 7.97 | 0 |
| T1 | 0.72 | 0.0188 | 7.98 | 0 |
| T1 | 0.74 | 0.0172 | 7.98 | 0 |
| T1 | 0.76 | 0.0183 | 7.98 | 0 |
| T1 | 0.78 | 0.0186 | 8.00 | 0 |
| T1 | 0.80 | 0.0190 | 7.99 | 0 |
| T1 | 0.82 | 0.0191 | 8.00 | 0 |
| T1 | 0.84 | 0.0181 | 7.96 | 0 |
| T1 | 0.86 | 0.0181 | 7.99 | 0 |
| T1 | 0.88 | 0.0178 | 7.98 | 0 |
| T1 | 0.90 | 0.0172 | 7.97 | 0 |
| T1 | 0.92 | 0.0175 | 7.99 | 0 |
| T1 | 0.94 | 0.0173 | 7.96 | 0 |
| T1 | 0.96 | 0.0179 | 8.01 | 0 |
| T1 | 0.98 | 0.0174 | 7.96 | 0 |
| T1 | 1.00 | 0.0178 | 7.98 | 0 |
| T1 | 1.02 | 0.0181 | 7.98 | 0 |
| T1 | 1.04 | 0.0167 | 7.98 | 0 |
| T1 | 1.06 | 0.0170 | 7.97 | 0 |
| T1 | 1.08 | 0.0180 | 7.98 | 0 |
| T1 | 1.10 | 0.0183 | 7.99 | 0 |
| T1 | 1.12 | 0.0175 | 7.98 | 0 |
| T1 | 1.14 | 0.0170 | 7.97 | 0 |
| T1 | 1.16 | 0.0169 | 7.97 | 0 |

… (5,641 more rows in the original file)

## box\_logger\_apr25-apr26.csv

[Open the file](inputs/box_logger_apr25-apr26.csv) · CSV table, 1.1 MB

| station | timestamp | battery\_V | box\_temp\_C |
|---|---|---|---|
| 010R | 2025-04-14 00:00 | 12.88 | 8.8 |
| 010R | 2025-04-14 01:00 | 12.89 | 7.3 |
| 010R | 2025-04-14 02:00 | 12.87 | 7.6 |
| 010R | 2025-04-14 03:00 | 12.89 | 6.8 |
| 010R | 2025-04-14 04:00 | 12.86 | 6.5 |
| 010R | 2025-04-14 05:00 | 12.91 | 6.3 |
| 010R | 2025-04-14 06:00 | 12.93 | 7.9 |
| 010R | 2025-04-14 07:00 | 12.89 | 11.2 |
| 010R | 2025-04-14 08:00 | 13.42 | 15.3 |
| 010R | 2025-04-14 09:00 | 13.79 | 19.8 |
| 010R | 2025-04-14 10:00 | 13.98 | 23.9 |
| 010R | 2025-04-14 11:00 | 14.15 | 26.8 |
| 010R | 2025-04-14 12:00 | 14.16 | 29.6 |
| 010R | 2025-04-14 13:00 | 14.15 | 31.2 |
| 010R | 2025-04-14 14:00 | 14.08 | 31.1 |
| 010R | 2025-04-14 15:00 | 13.95 | 29.7 |
| 010R | 2025-04-14 16:00 | 13.74 | 26.4 |
| 010R | 2025-04-14 17:00 | 13.41 | 23.1 |
| 010R | 2025-04-14 18:00 | 12.89 | 19.6 |
| 010R | 2025-04-14 19:00 | 12.87 | 16.7 |
| 010R | 2025-04-14 20:00 | 12.90 | 15.2 |
| 010R | 2025-04-14 21:00 | 12.86 | 13.5 |
| 010R | 2025-04-14 22:00 | 12.88 | 11.4 |
| 010R | 2025-04-14 23:00 | 12.92 | 9.8 |
| 010R | 2025-04-15 00:00 | 12.86 | 8.2 |
| 010R | 2025-04-15 01:00 | 12.89 | 7.3 |
| 010R | 2025-04-15 02:00 | 12.86 | 6.5 |
| 010R | 2025-04-15 03:00 | 12.87 | 5.8 |
| 010R | 2025-04-15 04:00 | 12.86 | 6.5 |
| 010R | 2025-04-15 05:00 | 12.87 | 6.6 |
| 010R | 2025-04-15 06:00 | 12.89 | 7.6 |
| 010R | 2025-04-15 07:00 | 12.93 | 9.7 |
| 010R | 2025-04-15 08:00 | 13.38 | 15.1 |
| 010R | 2025-04-15 09:00 | 13.75 | 19.1 |
| 010R | 2025-04-15 10:00 | 13.99 | 23.5 |
| 010R | 2025-04-15 11:00 | 14.12 | 26.8 |
| 010R | 2025-04-15 12:00 | 14.16 | 28.4 |
| 010R | 2025-04-15 13:00 | 14.18 | 29.8 |
| 010R | 2025-04-15 14:00 | 14.08 | 30.4 |
| 010R | 2025-04-15 15:00 | 13.99 | 28.8 |
| 010R | 2025-04-15 16:00 | 13.73 | 26.8 |
| 010R | 2025-04-15 17:00 | 13.40 | 23.3 |
| 010R | 2025-04-15 18:00 | 12.92 | 18.7 |
| 010R | 2025-04-15 19:00 | 12.87 | 15.5 |
| 010R | 2025-04-15 20:00 | 12.88 | 14.6 |
| 010R | 2025-04-15 21:00 | 12.91 | 12.7 |
| 010R | 2025-04-15 22:00 | 12.90 | 11.6 |
| 010R | 2025-04-15 23:00 | 12.88 | 9.7 |
| 010R | 2025-04-16 00:00 | 12.92 | 7.3 |
| 010R | 2025-04-16 01:00 | 12.92 | 6.1 |
| 010R | 2025-04-16 02:00 | 12.88 | 5.6 |
| 010R | 2025-04-16 03:00 | 12.90 | 5.2 |
| 010R | 2025-04-16 04:00 | 12.92 | 5.0 |
| 010R | 2025-04-16 05:00 | 12.88 | 5.9 |
| 010R | 2025-04-16 06:00 | 12.89 | 6.3 |
| 010R | 2025-04-16 07:00 | 12.92 | 9.4 |
| 010R | 2025-04-16 08:00 | 13.36 | 14.5 |
| 010R | 2025-04-16 09:00 | 13.71 | 19.3 |
| 010R | 2025-04-16 10:00 | 13.94 | 23.4 |

… (34,838 more rows in the original file)

## image\_gaps\_2024-26.csv

[Open the file](inputs/image_gaps_2024-26.csv) · CSV table, 4 KB

| gap | station | last\_good\_frame | next\_good\_frame | days\_lost | cause\_as\_logged |
|---|---|---|---|---|---|
| G001 | 004L | 2025-11-03 07:00 | 2025-12-19 07:00 |   | fogged glass mornings, first 3-4 frames no good (19 days), not a full stop |
| G002 | 004L | 2026-01-08 07:00 | 2026-04-11 15:00 | 93.3 | dead batt |
| G003 | 010R | 2025-01-02 07:00 | 2025-04-13 11:00 | 101.2 | battery dead |
| G004 | 010R | 2026-01-10 08:00 | 2026-04-12 10:00 | 92.1 | dead battery |
| G005 | 017R | 2025-01-02 08:00 | 2025-04-13 13:00 | 101.2 | battery dead |
| G006 | 017R | 2026-01-09 07:00 | 2026-04-12 13:00 | 93.2 | Dead battery |
| G007 | 023L | 2024-12-22 16:00 | 2025-02-12 14:00 | 51.9 | Dead battery |
| G008 | 023L | 2025-08-14 15:00 | 2025-10-13 09:00 | 59.8 | card error |
| G009 | 023L | 2025-12-21 13:00 | 2026-02-13 14:00 | 54.0 | dead batt |
| G010 | 026R | 2025-01-06 07:00 | 2025-04-14 12:00 | 98.2 | dead battery |
| G011 | 026R | 2025-10-29 07:00 | 2025-12-22 07:00 |   | fogged glass mornings, first 3-4 frames no good (30 days), not a full stop |
| G012 | 026R | 2026-01-09 07:00 | 2026-04-13 12:00 | 94.2 | battery dead |
| G013 | 031L | 2025-01-02 08:00 | 2025-04-14 13:00 | 102.2 | dead battery |
| G014 | 031L | 2026-01-09 07:00 | 2026-04-13 13:00 | 94.2 | dead battery |
| G015 | 037L | 2024-12-16 16:00 | 2025-02-20 12:00 | 65.8 | dead battery |
| G016 | 037L | 2025-06-03 11:00 | 2025-06-05 07:00 | 1.8 | hat or towel over window (river trip) |
| G017 | 037L | 2025-12-19 13:00 | 2026-02-21 11:00 | 63.9 | Dead battery |
| G018 | 046R | 2024-11-06 07:00 | 2024-12-20 07:00 |   | fogged glass mornings, first 3-4 frames no good (16 days), not a full stop |
| G019 | 046R | 2025-01-15 07:00 | 2025-04-15 10:00 | 90.1 | Dead battery |
| G020 | 046R | 2025-11-09 07:00 | 2026-02-17 07:00 |   | fogged glass mornings, first 3-4 frames no good (51 days), not a full stop |
| G021 | 052L | 2024-12-22 10:00 | 2025-02-11 13:00 | 51.1 | dead battery |
| G022 | 052L | 2025-07-08 17:00 | 2025-10-14 13:00 | 97.8 | ringtail chewed shutter cable |
| G023 | 052L | 2025-12-23 17:00 | 2026-02-14 12:00 | 52.8 | dead battery |
| G024 | 058R | 2025-01-15 08:00 | 2025-04-16 12:00 | 91.2 | dead battery |
| G025 | 058R | 2026-01-09 07:00 | 2026-04-15 09:00 | 96.1 | dead battery |
| G026 | 069L | 2024-10-30 07:00 | 2025-02-03 07:00 |   | fogged glass mornings, first 3-4 frames no good (54 days), not a full stop |
| G027 | 069L | 2025-05-21 16:00 | 2025-10-16 09:00 | 147.7 | timer AAAs dead |
| G028 | 069L | 2026-01-09 07:00 | 2026-04-16 09:00 | 97.1 | dead battery |
| G029 | 079R | 2024-12-24 17:00 | 2025-02-10 14:00 | 47.9 | battery dead |
| G030 | 079R | 2025-12-25 17:00 | 2026-02-06 14:00 | 42.9 | dead battery |
| G031 | 085L | 2024-11-09 08:00 | 2025-04-09 13:00 | 151.2 | dead batt |
| G032 | 085L | 2025-11-10 16:00 | 2026-04-07 11:00 | 147.8 | dead batt |
| G033 | 089R | 2024-11-10 13:00 | 2025-04-07 13:00 | 148.0 | dead battery |
| G034 | 089R | 2025-06-19 13:00 | 2025-10-17 12:00 | 120.0 | card error |
| G035 | 089R | 2025-11-10 11:00 | 2026-04-07 13:00 | 148.1 | dead battery |
| G036 | 096L | 2024-12-24 17:00 | 2025-02-08 12:00 | 45.8 | Dead battery |
| G037 | 096L | 2025-09-02 12:00 | 2025-10-17 15:00 | 45.1 | timer AAAs dead |
| G038 | 096L | 2025-12-25 08:00 | 2026-02-08 13:00 | 45.2 | dead battery |
| G039 | 102L | 2024-10-24 07:00 | 2024-11-08 07:00 |   | fogged glass mornings, first 3-4 frames no good (6 days), not a full stop |
| G040 | 102L | 2024-11-11 16:00 | 2025-04-14 13:00 | 153.9 | battery dead |
| G041 | 102L | 2025-11-11 13:00 | 2026-04-11 12:00 | 151.0 | dead battery |
| G042 | 109R | 2024-11-11 15:00 | 2025-04-11 13:00 | 150.9 | battery dead |
| G043 | 109R | 2025-11-11 10:00 | 2026-04-10 13:00 | 150.1 | dead batt |
| G044 | 126R | 2024-12-17 15:00 | 2025-02-19 13:00 | 63.9 | battery dead |
| G045 | 126R | 2025-07-28 16:00 | 2025-10-19 15:00 | 83.0 | box knocked over, rockfall |
| G046 | 126R | 2025-12-17 17:00 | 2026-02-20 12:00 | 64.8 | dead battery |
| G047 | 139L | 2024-11-13 16:00 | 2025-04-09 11:00 | 146.8 | dead battery |
| G048 | 139L | 2025-10-27 07:00 | 2025-11-10 07:00 |   | fogged glass mornings, first 3-4 frames no good (8 days), not a full stop |
| G049 | 139L | 2025-11-12 15:00 | 2026-04-08 11:00 | 146.8 | dead batt |
| G050 | 148R | 2024-12-17 16:00 | 2025-02-22 11:00 | 66.8 | Dead battery |
| G051 | 148R | 2025-08-30 09:00 | 2025-10-21 11:00 | 52.1 | timer AAAs dead |
| G052 | 148R | 2025-10-30 07:00 | 2025-12-12 07:00 |   | fogged glass mornings, first 3-4 frames no good (24 days), not a full stop |
| G053 | 148R | 2025-12-17 15:00 | 2026-02-21 14:00 | 66.0 | dead batt |
| G054 | 159L | 2024-11-14 17:00 | 2025-04-08 13:00 | 144.8 | dead batt |
| G055 | 159L | 2025-11-14 11:00 | 2026-04-07 13:00 | 144.1 | dead batt |
| G056 | 186L | 2024-12-24 16:00 | 2025-02-07 12:00 | 44.8 | dead battery |
| G057 | 186L | 2025-09-11 10:00 | 2025-09-12 08:00 | 0.9 | spider web, unusable |
| G058 | 186L | 2025-12-24 10:00 | 2026-02-06 14:00 | 44.2 | battery dead |

## parts\_book\_aug2026.xlsx

[Open the file](inputs/parts_book_aug2026.xlsx) · Excel workbook, 10 KB

**Sheet: Power**

| part | what it is | each \$ | notes from maker / us | weight |
|---|---|---|---|---|
| C-1 | PWM controller, LED screen (what we have) | 0 | load terminals cut off at 11.5 V; lead-acid | 0.5 lb |
| C-2 | PWM controller, no screen, 10 A | 27 | lead-acid only; load terminals cut off at 11.5 V, back on at 12.6 V | 0.3 lb |
| C-3 | MPPT controller, 10 A, Bluetooth off | 64 | lead-acid or LiFePO4; maker claims 15% more harvest from a 20 W panel | 0.9 lb |
| P-20 | 20 W panel, 16.7 x 13.8 in (what we have) | 0 |   | 3.9 lb |
| P-40 | 40 W panel, 26.4 x 16.1 in | 72 | tan frame available | 7.1 lb |
| A-18 | 12 V 18 Ah AGM (what we have) | 46 | from river supplies on the fall trip | 12.1 lb; box 3.6 lb |
| A-35 | 12 V 35 Ah AGM | 84 | needs the A-35 box | 23.4 lb |
| BX-35 | Box for A-35, tan, vented, 13.5 x 9 in | 52 |   | 5.2 lb |
| L-20 | 12.8 V 20 Ah LiFePO4 | 158 | charge 0 to 45 C, discharge -20 to 60 C; BMS covers over/under voltage, over-current, short circuit; use with C-3 | 5.6 lb |
| R-1 | Rail kit: 18 AWG lead cut to 0.5 m, gold pins, 2,200 uF polymer cap at the camera end | 19 | the one on the bench in July | 0.2 lb |

**Sheet: Timers and cards**

| part | what it is | each \$ | notes from maker / us |
|---|---|---|---|
| T-1 | Relay timer board | 38 | 1 schedule; switched output on for 5 s, fixed; shutter closure; clock inside for the schedule only |
| T-2 | Camera controller board | 129 | 8 schedules by date; switched output 5 A with soft start, on-time 1 to 120 s; shutter closure any delay; own clock, +/- 1 min a year; writes a line to its own microSD for every shot |
| T-3 | Camera controller with satellite check-in | 398 | as T-2 plus a daily status message by satellite; 3.9 mA asleep; \$14.95 a month each |
| SD-128 | 128 GB SD, wide-temperature | 24 |   |
| SD-256 | 256 GB SD, wide-temperature | 41 |   |

**Sheet: Lenses and bodies**

| lens | focus ring | on our shelf | each \$ (used, graded) |
|---|---|---|---|
| EF 24mm f/2.8 IS USM | geared to the glass | 0 | 395 |
| EF-S 24mm f/2.8 STM | by wire | 1 | 110 |
| EF 28mm f/1.8 USM | geared to the glass | 1 | 340 |
| EF 35mm f/2 IS USM | geared to the glass | 2 | 385 |
| EF 40mm f/2.8 STM | by wire | 0 | 125 |
| EF 50mm f/1.8 STM | by wire | 2 | 95 |
| EF 50mm f/1.4 USM | geared to the glass | 2 | 265 |
| EF 85mm f/1.8 USM | geared to the glass | 0 | 310 |
| EF 100mm f/2 USM | geared to the glass | 0 | 335 |
| EOS Rebel T7 body |   | 0 | 389 |

**Sheet: Box and window**

| part | what it is | each \$ | notes from maker / us |
|---|---|---|---|
| V-1 | Screw-in vent plug, ePTFE membrane, 12 mm | 9 | splash rated |
| D-1 | Desiccant can, rechargeable | 6 |   |
| W-1 | Silicone, clear, tube | 8 | what the crew carries |
| H-1 | Window heater ring, 12 V, 2.4 W | 44 | thermostat: on below 5 C, off above 8 C |
| S-1 | Sun shield for battery box, tan, stands off 1 in | 18 | fits ground and hanging boxes |

**Sheet: Shop time**

| job | hours |   |
|---|---|---|
| Build one swap plate (controller, timer, rail kit, vent, harness), wire, overnight cold run, label | 2.5 |   |
| Mount a lens, focus at station distance, tape | 0.5 |   |
| Change a body and set it up | 0.5 |   |
| Fit out an A-35 box | 0.5 |   |
| Change to 40 W panel and bracket | 1 |   |
| Fit L-20 battery and set charger | 0.75 |   |
| Fit window heater | 0.75 |   |
| Card swap or timer settings (crew does it at the station) | 0 |   |
| week of | Scott, bench hours | Sean, bench hours |
| Aug 24 | 8 | 3 |
| Aug 31 | 8 | 3 |
| Sep 8 | 7 | 3 |
| Sep 14 | 9 | 3 |
| Sep 21 | 8 | 3 |
| Sep 28 | 8 | 3 |
| Oct 5 | packing, trucks load Thu Oct 8 | packing |
| Prices are delivered with tax in, checked Aug 5. Everything is in stock or a week out. |   |   |

## permit\_conditions\_cameras\_2026-28.pdf

[Open the file](inputs/permit_conditions_cameras_2026-28.pdf) · PDF, 3 KB

```
Permit conditions that touch the camera stations, 2026-28
Our own digest of the renewed research permit. Julie Perez, permits and logistics, July 14, 2026.
Numbering is ours. The full permit is in the binder by the radio.
1
Twenty-eight stations at the locations on the 2019 list. No new locations and no shifting of
existing ones.
2
One camera per station.
3
No more than two enclosures per station (camera box and battery box). Battery box footprint up
to 1.0 sq ft.
4
Solar panel: total exposed face up to 2.0 sq ft per station, matte frame, set where it can't be seen
from mid-river if there's a choice.
5
Existing anchors and brackets only. No drilling, no new bolts, no masts.
6
No transmitters of any kind at a station. That includes satellite, cell, and Wi-Fi left running.
7
Tan or brown, matte. No shiny metal, no lights that show at night.
8
Batteries sealed and non-spillable, in a closed box with a tray.
9
Servicing only on the two scheduled river trips, October and April. No side trips and no helicopter
except for a safety emergency.
10
Any change to what can be seen from outside, or to battery type or size, goes on an amended
equipment list. The park wants that list 30 days before the launch that carries it.
Trip dates. Fall trip launches Saturday, October 10, 2026, off the river October 25. Spring trip launches
Saturday, April 10, 2027, off April 25. Stations are serviced top to bottom, so each one goes 26 weeks
between visits, the same as the last two years.
The conditions on panel size and transmitters are the ones the park walked our stations for last year.
They measured. Please don't plan on a variance.
```

## station\_register.xlsx

[Open the file](inputs/station_register.xlsx) · Excel workbook, 11 KB

**Sheet: Stations**

| station (river mile + side) | reach | camera to middle of bar, m (rangefinder, along the line of sight) | camera height above bar surface, m | bar width to cover, m (across the view) | lens fitted | body no. | shutter count, April 2026 visit | battery box mount | notes |
|---|---|---|---|---|---|---|---|---|---|
| 004L | Marble Canyon | 78 | 9 | 46 | EF 28mm f/1.8 USM | T7-003 | 41230 | ground |   |
| 010R | Marble Canyon | 124 | 14 | 41 | EF 28mm f/1.8 USM | T7-016 | 52870 | ground |   |
| 017R | Marble Canyon | 141 | 17 | 44 | EF 50mm f/1.8 STM | T7-029 | 36410 | ground |   |
| 023L | Marble Canyon | 96 | 11 | 45 | EF 35mm f/2 IS USM | T7-042 | 81200 | ground |   |
| 026R | Marble Canyon | 132 | 14.5 | 45 | EF 35mm f/2 IS USM | T7-008 | 47090 | ground |   |
| 031L | Marble Canyon | 118 | 12 | 38 | EF 50mm f/1.4 USM | T7-021 | 97480 | ground | Body came off the 5-minute job |
| 037L | Marble Canyon | 112 | 9 | 53 | EF 28mm f/1.8 USM | T7-034 | 60150 | ground | Can see the eddy and both ends of bar |
| 046R | Marble Canyon | 187 | 18.5 | 38 | EF 50mm f/1.4 USM | T7-047 | 33760 | ground |   |
| 052L | Marble Canyon | 71 | 7.5 | 43 | EF 28mm f/1.8 USM | T7-013 | 58320 | ground |   |
| 058R | Marble Canyon | 88 | 9.5 | 42 | EF 35mm f/2 IS USM | T7-026 | 78640 | ground |   |
| 069L | Furnace Flats | 58 | 6 | 41 | EF-S 24mm f/2.8 STM | T7-039 | 44980 | ground |   |
| 079R | Upper Granite Gorge | 93 | 10 | 43 | EF 28mm f/1.8 USM | T7-005 | 39540 | ground |   |
| 085L | Upper Granite Gorge | 136 | 15.5 | 44 | EF 50mm f/1.4 USM | T7-018 | 76300 | hanging | Hangs off the two old USGS-era bolts |
| 089R | Upper Granite Gorge | 171 | 16 | 34 | EF 35mm f/2 IS USM | T7-031 | 28810 | ground |   |
| 096L | Upper Granite Gorge | 101 | 11.5 | 46 | EF 35mm f/2 IS USM | T7-044 | 92900 | ground | Body came off the 5-minute job |
| 102L | Upper Granite Gorge | 129 | 14.5 | 44 | EF 50mm f/1.8 STM | T7-010 | 50660 | ground |   |
| 109R | Upper Granite Gorge | 152 | 12 | 49 | EF 50mm f/1.4 USM | T7-023 | 66940 | hanging | Same bracket as 085L |
| 117L | Upper Granite Gorge | 74 | 8 | 42 | EF 28mm f/1.8 USM | T7-036 | 31820 | ground | South-facing, no wall to speak of |
| 126R | Middle / Muav | 119 | 13.5 | 42 | EF-S 24mm f/2.8 STM | T7-049 | 47330 | ground |   |
| 139L | Middle / Muav | 90 | 10 | 45 | EF 35mm f/2 IS USM | T7-015 | 90310 | ground |   |
| 148R | Middle / Muav | 138 | 16.5 | 41 | EF 50mm f/1.4 USM | T7-028 | 88950 | ground |   |
| 159L | Middle / Muav | 214 | 19.5 | 37 | EF 50mm f/1.4 USM | T7-041 | 55480 | ground | Long shot across river |
| 171R | Western | 127 | 13.5 | 39 | EF 50mm f/1.4 USM | T7-007 | 43170 | ground |   |
| 186L | Western | 84 | 6.5 | 50 | EF-S 24mm f/2.8 STM | T7-020 | 62020 | ground |   |
| 197R | Western | 92 | 10.5 | 45 | EF 35mm f/2 IS USM | T7-033 | 49400 | ground |   |
| 205L | Western | 133 | 15.5 | 45 | EF 50mm f/1.8 STM | T7-046 | 38260 | ground | Easy stop, 5 min from boat |
| 211R | Western | 69 | 7.5 | 40 | EF 28mm f/1.8 USM | T7-012 | 56710 | ground |   |
| 223L | Western | 99 | 11.5 | 47 | EF 35mm f/2 IS USM | T7-025 | 34890 | ground |   |

**Sheet: Sun hours**

| Average peak sun hours per day on the panel, by month. Horizon photos at each station (J. Black, 2025) run through the shading model. Diffuse light is in there. |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| station | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |
| 004L | 1.89 | 2.42 | 3.51 | 4.45 | 5.52 | 6.01 | 4.98 | 4.79 | 4.18 | 3.42 | 2.18 | 1.63 |
| 010R | 1.71 | 2.26 | 3.27 | 4.06 | 5.14 | 5.37 | 4.47 | 4.24 | 4.08 | 2.93 | 2 | 1.43 |
| 017R | 1.7 | 2.39 | 3.38 | 4.39 | 4.78 | 5.34 | 4.6 | 4.38 | 4.15 | 2.97 | 2.04 | 1.4 |
| 023L | 0.35 | 0.76 | 1.74 | 3.28 | 4.53 | 4.87 | 4.66 | 4.07 | 2.87 | 1.67 | 0.64 | 0.31 |
| 026R | 1.81 | 2.46 | 3.42 | 4.34 | 5.16 | 5.37 | 4.69 | 4.59 | 4.2 | 3.12 | 2.07 | 1.51 |
| 031L | 2.01 | 2.55 | 3.66 | 4.81 | 5.98 | 5.84 | 5.4 | 5.37 | 4.6 | 3.36 | 2.21 | 1.7 |
| 037L | 0.33 | 0.66 | 1.58 | 2.9 | 4.11 | 4.57 | 3.96 | 3.6 | 2.69 | 1.49 | 0.56 | 0.27 |
| 046R | 2.04 | 2.85 | 4.01 | 4.95 | 5.82 | 6.28 | 5.44 | 5.14 | 4.99 | 3.59 | 2.36 | 1.74 |
| 052L | 0.36 | 0.73 | 1.68 | 3.08 | 4.63 | 4.77 | 4.35 | 4.01 | 3.09 | 1.57 | 0.64 | 0.31 |
| 058R | 1.96 | 2.53 | 3.55 | 5.1 | 5.83 | 6.11 | 5.54 | 5.35 | 4.77 | 3.6 | 2.3 | 1.68 |
| 069L | 2.03 | 2.71 | 3.8 | 5.08 | 5.83 | 6.49 | 5.38 | 5.03 | 4.52 | 3.49 | 2.42 | 1.65 |
| 079R | 0.39 | 0.75 | 1.7 | 3.2 | 4.32 | 5.17 | 4.38 | 4.21 | 2.89 | 1.61 | 0.65 | 0.34 |
| 085L | 0.01 | 0.01 | 0.24 | 1.62 | 3.22 | 3.91 | 3.53 | 2.86 | 1.65 | 0.24 | 0.01 | 0.01 |
| 089R | 0.01 | 0.01 | 0.25 | 1.67 | 3.51 | 4.04 | 3.77 | 2.83 | 1.62 | 0.26 | 0.02 | 0 |
| 096L | 0.39 | 0.8 | 1.92 | 3.41 | 4.85 | 5.11 | 4.84 | 4.45 | 3.25 | 1.68 | 0.65 | 0.35 |
| 102L | 0.02 | 0.02 | 0.2 | 1.29 | 2.67 | 3.3 | 2.95 | 2.32 | 1.36 | 0.21 | 0.02 | 0.01 |
| 109R | 0.01 | 0.03 | 0.2 | 1.38 | 2.88 | 3.62 | 3.06 | 2.5 | 1.38 | 0.22 | 0.02 | 0 |
| 117L | 2.11 | 2.95 | 3.87 | 4.97 | 5.93 | 5.67 | 5.13 | 5.02 | 4.45 | 3.56 | 2.53 | 1.9 |
| 126R | 0.33 | 0.67 | 1.47 | 2.71 | 3.68 | 4.32 | 3.94 | 3.34 | 2.68 | 1.47 | 0.56 | 0.28 |
| 139L | 0 | 0.01 | 0.22 | 1.51 | 3.07 | 3.81 | 3.58 | 2.69 | 1.42 | 0.23 | 0.03 | 0.01 |
| 148R | 0.31 | 0.65 | 1.44 | 2.83 | 3.78 | 4.01 | 3.81 | 3.53 | 2.61 | 1.38 | 0.54 | 0.28 |
| 159L | 0.01 | 0.02 | 0.24 | 1.53 | 3.3 | 4.12 | 3.62 | 3.04 | 1.66 | 0.25 | 0.02 | 0.02 |
| 171R | 2.37 | 2.98 | 4.08 | 5.06 | 6.25 | 6.19 | 5.57 | 5.1 | 4.6 | 3.99 | 2.74 | 1.99 |
| 186L | 0.41 | 0.77 | 1.95 | 3.29 | 4.96 | 5.09 | 4.9 | 4.26 | 3.22 | 1.76 | 0.65 | 0.35 |
| 197R | 2.3 | 2.99 | 3.65 | 5.06 | 5.8 | 6.12 | 5.35 | 4.91 | 4.62 | 3.83 | 2.51 | 1.94 |
| 205L | 2.06 | 2.52 | 3.46 | 4.48 | 5.31 | 5.17 | 4.64 | 4.66 | 3.99 | 3.21 | 2.39 | 1.72 |
| 211R | 2.63 | 3.14 | 4.49 | 5.88 | 6.46 | 6.6 | 6.35 | 5.93 | 5.09 | 4.33 | 3.11 | 2.16 |
| 223L | 2.27 | 2.94 | 4.23 | 5.14 | 6.27 | 6.41 | 5.82 | 5.36 | 4.82 | 4.13 | 2.77 | 1.98 |

**Sheet: How it's built**

- MARK II STATION, AS BUILT (2019, wiring sheet MK2-E1)
- Body: Canon EOS Rebel T7, 6000 x 4000 pixels, sensor 22.3 x 14.9 mm, landscape, manual focus taped, f/8
- Power: 20 W panel (16.7 x 13.8 in), C-1 controller, 18 Ah AGM, B-1 converter to DC coupler
- Timer: stand-alone intervalometer on 2 AAA cells, hourly 07:00 to 17:00 (11 frames a day), large JPEG
- Hanging stations: battery box hangs on the old bracket, rated 20 lb all-up. Ground stations: box sits on rock, no weight limit to speak of.
- Fall trip puts a fresh 18 Ah AGM in every station. That comes out of river supplies, not the equipment award.
- We pull a body at 100,000 on the shutter, before it goes back out if it won't last to the next trip.
- Bar surfaces are close enough to flat and level for planning.

## visit\_log\_2024-26.xlsx

[Open the file](inputs/visit_log_2024-26.xlsx) · Excel workbook, 11 KB

**Sheet: Visits**

| date | time | station | crew | battery V on arrival (meter) | camera shooting on arrival? | window | work done | remarks |
|---|---|---|---|---|---|---|---|---|
| 2024-10-12 | 08:45 | 004L | AB/JB | 12.6 | Y | clear | fresh 18 Ah (fall swap); new card | mouse nest under box, cleared |
| 2024-10-13 | 08:25 | 010R | AB/JB | 12.6 | Y | clear | fresh 18 Ah (fall swap); new card | all good |
| 2024-10-13 | 13:35 | 017R | AB/JB | 12.9 | Y | clear | fresh 18 Ah (fall swap); new card | box tight, card swapped |
| 2024-10-14 | 09:00 | 023L | AB | 12.8 | Y | clear | fresh 18 Ah (fall swap); new card | trimmed willow in front of box |
| 2024-10-14 | 10:35 | 026R | JB/AB | 12.8 | Y | clear | fresh 18 Ah (fall swap); new card; siliconed lid and window all round | pulled card, all good. Sealed it up good |
| 2024-10-14 | 12:55 | 031L | AB | 13 | Y | clear | fresh 18 Ah (fall swap); new card | re-aimed a hair to match the print |
| 2024-10-14 | 14:30 | 037L | JB | 13.1 | Y | clear | fresh 18 Ah (fall swap); new card | mouse nest under box, cleared |
| 2024-10-15 | 09:00 | 046R | AB | 12.8 | Y | clear | fresh 18 Ah (fall swap); new card; siliconed lid and window all round | pulled card, all good. Sealed it up good |
| 2024-10-15 | 12:05 | 052L | JB/AB | 12.9 | Y | clear | fresh 18 Ah (fall swap); new card | trimmed willow in front of box |
| 2024-10-16 | 11:30 | 058R | AB/JB | 12.7 | Y | clear | fresh 18 Ah (fall swap); new card; siliconed lid and window all round | mouse nest under box, cleared. Sealed it up good |
| 2024-10-17 | 08:35 | 069L | AB | 13.2 | Y | clear | fresh 18 Ah (fall swap); new card; siliconed lid and window all round | good light, quick stop. Sealed it up good |
| 2024-10-17 | 12:15 | 079R | AB | 13.1 | Y | clear | fresh 18 Ah (fall swap); new card | dust on glass, wiped |
| 2024-10-18 | 08:30 | 085L | JB | 13.2 | Y | clear | fresh 18 Ah (fall swap); new card | nothing to report |
| 2024-10-18 | 11:50 | 089R | JB | 13.2 | Y | clear | fresh 18 Ah (fall swap); new card | trimmed willow in front of box |
| 2024-10-18 | 14:35 | 096L | AB/JB | 12.7 | Y | clear | fresh 18 Ah (fall swap); new card | wiped panel |
| 2024-10-19 | 10:55 | 102L | AB/JB | 13 | Y | clear | fresh 18 Ah (fall swap); new card; siliconed lid and window all round | box tight, card swapped. Sealed it up good |
| 2024-10-19 | 12:50 | 109R | AB/JB | 12.9 | Y | clear | fresh 18 Ah (fall swap); new card | box tight, card swapped |
| 2024-10-20 | 10:50 | 117L | AB | 13 | Y | clear | fresh 18 Ah (fall swap); new card | nothing to report |
| 2024-10-20 | 13:35 | 126R | AB | 13 | Y | clear | fresh 18 Ah (fall swap); new card | good light, quick stop |
| 2024-10-21 | 12:20 | 139L | AB/JB | 12.8 | Y | clear | fresh 18 Ah (fall swap); new card | wiped panel |
| 2024-10-22 | 10:25 | 148R | JB/AB | 12.7 | Y | clear | fresh 18 Ah (fall swap); new card | pulled card, all good |
| 2024-10-23 | 09:00 | 159L | JB | 13.1 | Y | clear | fresh 18 Ah (fall swap); new card | good light, quick stop |
| 2024-10-23 | 12:15 | 171R | JB | 13 | Y | clear | fresh 18 Ah (fall swap); new card | pulled card, all good |
| 2024-10-24 | 14:45 | 186L | AB/JB | 13.2 | Y | clear | fresh 18 Ah (fall swap); new card | nothing to report |
| 2024-10-25 | 13:40 | 197R | JB/AB | 13 | Y | clear | fresh 18 Ah (fall swap); new card | wiped panel |
| 2024-10-26 | 10:30 | 205L | JB/AB | 12.7 | Y | clear | fresh 18 Ah (fall swap); new card | wiped panel |
| 2024-10-26 | 12:05 | 211R | AB/JB | 13.1 | Y | clear | fresh 18 Ah (fall swap); new card | box tight, card swapped |
| 2024-10-27 | 13:20 | 223L | JB | 12.9 | Y | clear | fresh 18 Ah (fall swap); new card | nothing to report |
| 2025-04-12 | 08:40 | 004L | JB | 13.2 | Y | clear | new card | mouse nest under box, cleared |
| 2025-04-13 | 10:10 | 010R | JB | 12.9 | N | clear | swapped battery; new card | dead on arrival, new battery and it took off |
| 2025-04-13 | 12:30 | 017R | JB | 13.1 | N | clear | swapped battery; new card | not shooting, put fresh battery in, fine after |
| 2025-04-14 | 08:10 | 023L | JB | 13.2 | Y | clear | new card | re-aimed a hair to match the print |
| 2025-04-14 | 11:00 | 026R | AB | 12.9 | N | clear | swapped battery; new card | dead on arrival, new battery and it took off |
| 2025-04-14 | 12:50 | 031L | JB | 13 | N | clear | swapped battery; new card | not shooting, put fresh battery in, fine after |
| 2025-04-14 | 14:30 | 037L | AB | 12.9 | Y | clear | new card | box tight, card swapped |
| 2025-04-15 | 09:25 | 046R | JB | 12.7 | N | droplets inside glass | swapped battery; new desiccant; new card | not shooting, put fresh battery in, fine after. Wet inside again, wiped it out |
| 2025-04-15 | 12:45 | 052L | JB/AB | 12.9 | Y | clear | new card | trimmed willow in front of box |
| 2025-04-16 | 11:15 | 058R | JB | 12.8 | N | clear | swapped battery; new card | not shooting, put fresh battery in, fine after |
| 2025-04-17 | 10:50 | 069L | JB | 13.2 | Y | droplets inside glass | new desiccant; new card | dust on glass, wiped. Water beads on INSIDE of window |
| 2025-04-17 | 13:50 | 079R | JB/AB | 12.9 | Y | clear | new card | all good |
| 2025-04-18 | 09:00 | 085L | AB/JB | 13.1 | Y | clear | new card | trimmed willow in front of box |
| 2025-04-18 | 12:00 | 089R | JB | 13.1 | Y | clear | new card | re-aimed a hair to match the print |
| 2025-04-18 | 14:50 | 096L | JB | 13 | Y | clear | new card | box tight, card swapped |
| 2025-04-19 | 10:40 | 102L | AB/JB | 12.9 | Y | droplets inside glass | new desiccant; new card | trimmed willow in front of box. Wet inside again, wiped it out |
| 2025-04-19 | 12:55 | 109R | AB/JB | 12.6 | Y | clear | new card | mouse nest under box, cleared |
| 2025-04-20 | 08:45 | 117L | AB | 12.7 | Y | clear | new card | wiped panel |
| 2025-04-20 | 14:30 | 126R | AB | 12.7 | Y | clear | new card | trimmed willow in front of box |
| 2025-04-21 | 14:20 | 139L | AB | 12.7 | Y | clear | new card | pulled card, all good |
| 2025-04-22 | 09:15 | 148R | AB/JB | 13.1 | Y | clear | new card | mouse nest under box, cleared |
| 2025-04-23 | 08:30 | 159L | JB | 12.8 | Y | clear | new card | mouse nest under box, cleared |
| 2025-04-23 | 12:50 | 171R | JB | 13 | Y | clear | new card | pulled card, all good |
| 2025-04-24 | 13:40 | 186L | JB/AB | 13.2 | Y | clear | new card | trimmed willow in front of box |
| 2025-04-25 | 08:50 | 197R | JB | 13 | Y | clear | new card | all good |
| 2025-04-26 | 08:35 | 205L | JB | 13.1 | Y | clear | new card | dust on glass, wiped |
| 2025-04-26 | 13:45 | 211R | AB | 13.1 | Y | clear | new card | pulled card, all good |
| 2025-04-27 | 08:30 | 223L | AB/JB | 13 | Y | clear | new card | box tight, card swapped |
| 2025-10-11 | 09:10 | 004L | AB/JB | 12.8 | Y | clear | fresh 18 Ah (fall swap); new card; siliconed lid and window all round | re-aimed a hair to match the print. Sealed it up good |
| 2025-10-12 | 10:15 | 010R | JB | 12.6 | Y | clear | fresh 18 Ah (fall swap); new card | trimmed willow in front of box |
| 2025-10-12 | 13:00 | 017R | AB | 12.9 | Y | clear | fresh 18 Ah (fall swap); new card | dust on glass, wiped |

… (53 more rows in the original file)
