# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RE\_12V\_box.eml

[Open the file](inputs/RE_12V_box.eml) · email, 1 KB

```
From: Raymond Larson <rlarson@simsbayouproteins.com>
To: Ashley Ross <aross@simsbayouproteins.com>
Cc: Stephen Sandoval <ssandoval@simsbayouproteins.com>
Date: Fri, 10 Apr 2026 15:42:07 -0500
Subject: RE: 12 V box for the eight-chamber rig

Ashley,

Same box as the pilot. The supply says 12.5 A on the label but the breaker in
front of it lets go a little over 10.5, so call 10.5 A total the ceiling, pumps
of both kinds together. I ran it at 10.4 for an afternoon last week and it was
fine and not even warm. The Pi and relay board have their own little supply,
don't count those.

Please don't plan on a bigger one or a second one. It's potted, it's on the wet
side, and it took the city inspector six weeks to come look at it. If we touch
it we're into July.

Pumps start soft so you don't need to leave room for a surge.

Raymond

> On Fri, Apr 10, 2026 at 11:15 AM Ashley Ross wrote:
> Raymond, going from four chambers to eight. How much can I pull from the
> 12 V box in the wet lab, and is there room to swap the supply if I need more?
```

## SBP-26-03\_protocol\_draft3.docx

[Open the file](inputs/SBP-26-03_protocol_draft3.docx) · Word document, 38 KB

#### SBP-26-03: cost of digesting SB-40 feed in juvenile red drum

Protocol, draft 3. Charlotte Parker, 9 April 2026. Not yet signed.

##### 1. Why we are doing this

Two redfish growers on the coast want to know whether fish on our bacterial protein spend more oxygen digesting it than fish on menhaden meal. After a meal a fish's oxygen use climbs, peaks within hours and falls back over about a day. The area of that hump above the resting rate is the specific dynamic action (SDA). We want the SDA of one meal of each feed, in mg of oxygen and as a share of the energy in the meal. We also want the resting rate itself, since the growers will put it in their aeration sums.

##### 2. Fish and feeds

Red drum (Sciaenops ocellatus) from Tank 4, hatched in house. Fish for each run are drawn at random from the whole tank on the Friday before and weighed. No fish is used twice. They stay on the present ration until then.

| **Feed** | **Protein source**                                  | **Crude protein** | **Gross energy, dry** |
|----------|-----------------------------------------------------|-------------------|-----------------------|
| Control  | Menhaden meal                                       | 44 %              | 19.6 kJ/g             |
| SB-40    | 40 % of the menhaden protein replaced with SBP meal | 44 %              | 19.4 kJ/g             |

One meal is 1.5 % of body weight, dry basis, tube-fed as a slurry. Fish are fasted 48 h before they go in.

##### 3. Runs

Four runs of eight fish, four on each feed, chamber assignment by coin toss. Load dates are Monday 8, 15, 22 and 29 June 2026.

| **When**            | **What**                                                                        |
|---------------------|---------------------------------------------------------------------------------|
| Monday 12:30        | Rig on, chambers empty                                                          |
| Monday 14:00        | Fish in                                                                         |
| Tuesday 10:00       | Net each fish out, tube-feed, return it. About three minutes out of the chamber |
| Wednesday 16:00     | Fish out                                                                        |
| Thursday and Friday | Rig free for cleaning; next fish weighed                                        |

Bath at 28 °C and the same salinity as the tanks, dim light, curtain closed.

##### 4. What the respirometer has to do

| **No.** | **Requirement**                                                                                                       | **Reason**                                                                                                                  |
|---------|-----------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------|
| 4.1     | Oxygen in a chamber with a fish in it stays at or above 80 % air saturation at all times, peak after feeding included | Lower than that and the fish may hold its feeding response down. It is also in our animal care approval, so I can't move it |
| 4.2     | One resting reading on any fish in the run has a standard error of 5 % or better                                      | So a quiet spell can be told from a busy one                                                                                |
| 4.3     | A reading every 10 minutes. I can live with 12                                                                        | The peak after feeding is sharp in some fish                                                                                |
| 4.4     | All eight chambers hold fish                                                                                          | Four a side is already thin                                                                                                 |
| 4.5     | One chamber size and one set of timings for all eight                                                                 | Keeps the chambers comparable                                                                                               |
| 4.6     | Readings with R² below 0.98 are thrown out                                                                            | Usual quality rule; we used it in pilot 3                                                                                   |
| 4.7     | No correction for bacteria in the water                                                                               | The blank chamber in pilot 3 ran flat                                                                                       |

##### 5. Working up the numbers

Resting rate, peak and SDA for each fish from the same program, run the same way on every fish. The feeds are compared on SDA per kJ eaten with body weight as a covariate. I will write the statistics section once I know what the rig can do.

Open: whether we keep the tube-feeding or let them eat in the chamber. Control fish in Tank 2 took pellets dropped one at a time within a minute or two, so either would work for me.

## controller\_notes.txt

[Open the file](inputs/controller_notes.txt) · text, 2 KB

```
RIG CONTROLLER NOTES                                   rig_ctl 0.9.2, S. Sandoval, updated 9 Apr 2026

What it is
  Raspberry Pi and an 8-relay board in the wet-lab 12 V box. One relay per channel. A relay runs
  that channel's flush pump and nothing else. Recirculation pumps sit on the always-on bus.
  The optode meter is separate. It logs to whatever PC it is plugged into.

Settings file (JSON)
  rig               name, goes into the log header
  log_interval_s    what the meter is set to, recorded for reference
  channels          list of 1 to 8 entries, each with:
    id              chamber number
    relay           1-8, no duplicates
    meter, port     which optode meter and which of its ports
    water_volume_l  water in the closed chamber and its loop, fish not subtracted
    flush_s         relay on
    wait_s          relay off, readings ignored
    measure_s       relay off, readings used
    start_offset_s  delay before the channel's first flush, counted from program start
  Whole seconds only. Extra keys are ignored, so add notes or fish weights if useful.

How it runs
  Each channel loops flush, wait, measure on its own, forever, starting at its offset. Channels
  don't know about each other. The program does not look at total current.
  On stop or power loss all relays open, flush pumps off.
  For the pilot all four channels were set the same and the log wrote them as "1-4".

Log
  FLUSH_ON / FLUSH_OFF with the Pi's own time. The Pi has no clock battery and isn't on the
  network in the wet lab, so somebody sets the time by hand at boot.

Relay board
  Each relay has a second contact we don't use. It can switch 12 V to a signal wire.
```

## pilot3\_bench\_log.docx

[Open the file](inputs/pilot3_bench_log.docx) · Word document, 37 KB

#### Pilot run 3 bench log

Four-chamber prototype, 31 March to 2 April 2026. Kept by Yuki George, typed up 3 April. Times are laptop time unless it says otherwise.

##### Build

- Four 127 mm ID acrylic chambers, sunk in the bath. Filled each one from the graduated cylinder before plumbing it: 5.24, 5.27, 5.25 and 5.24 L.

- Recirculation loop on each: R-6 pump, two hoses and the tee that holds the optode and Pt100. Loop holds 0.36 L, measured by draining loop 2. All four are cut to the same lengths.

- Flush pumps are P-1, one per chamber, 1/2 in hose and barbs. Water leaves by a standpipe whose lip sits 5 cm above the bath surface.

- Flow check on chamber 1 with everything connected, catching the water at the standpipe lip in the 5 L jug: 71, 72 and 71 s to fill. Chamber 3 the same, 71 s.

- Pumps, loops and standpipes were soaked in bleach on 27 March and rinsed. Chambers wiped down.

##### Run

| **When**         | **Entry**                                                                                                                                                          |
|------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Tue 31 Mar 11:40 | Optodes two-point calibrated in the bath water, ports 1 to 4. Zero in sulfite, 100 % in air-bubbled bath water.                                                    |
| Tue 12:20        | Controller booted, time set by hand. Laptop 12:20:00, controller 12:20:38.                                                                                         |
| Tue 12:30        | Logging. All chambers empty.                                                                                                                                       |
| Tue 14:00        | Fish in. Ch1 148.2 g, Ch2 64.1 g, Ch3 92.6 g, all Tank 2 fish fasted since Sunday. Ch4 stays empty as the blank. All three netted in under three minutes.          |
| Tue 17:15        | Ch1 settled. Ch3 still turning round.                                                                                                                              |
| Wed 1 Apr 08:20  | All quiet. Curtain had come open at the bottom, clipped it.                                                                                                        |
| Wed 09:48        | Clock check. Laptop 09:48:00, controller 09:49:17.                                                                                                                 |
| Wed 10:00        | Netted out and tube-fed. Ch1 2.22 g dry control feed, Ch3 1.39 g. Ch2 given the same handling with an empty tube. Back in by 10:03. No feed lost that I could see. |
| Wed 16:30        | Faeces in Ch1, a little in Ch3.                                                                                                                                    |
| Thu 2 Apr 08:15  | More in Ch1, stringy. Walls of Ch1 and Ch3 feel slick above the pump inlet. Ch4 clean.                                                                             |
| Thu 16:00        | Fish out, reweighed within 1 g. Lids back on and left it all running, did not clean anything.                                                                      |
| Thu 17:15        | Stopped logging.                                                                                                                                                   |
| Thu 17:20        | Laptop 17:20:00, controller 17:22:14.                                                                                                                              |
| Thu 17:45        | Optodes back in air-bubbled bath water. Read 99.6, 100.2, 96.1 and 100.1. In sulfite all four read 0.0 or 0.1.                                                     |

##### Afterthoughts

Port 3 has the oldest cap. It was in pilots 1 and 2 as well.

The log has two short gaps where the laptop tried to sleep. Fixed in settings now.

## pilot3\_controller\_log.csv

[Open the file](inputs/pilot3_controller_log.csv) · CSV table, 15 KB

| date | time | event | channel | note |
|---|---|---|---|---|
| 2026-03-31 | 12:20:38 | BOOT |   | rig\_ctl 0.9.2 config=rig\_config\_pilot.json |
| 2026-03-31 | 12:30:38 | FLUSH\_ON | 1-4 |   |
| 2026-03-31 | 12:33:38 | FLUSH\_OFF | 1-4 |   |
| 2026-03-31 | 12:37:55 | BATH\_T |   | 28.01 |
| 2026-03-31 | 12:45:38 | FLUSH\_ON | 1-4 |   |
| 2026-03-31 | 12:48:39 | FLUSH\_OFF | 1-4 |   |
| 2026-03-31 | 13:00:39 | FLUSH\_ON | 1-4 |   |
| 2026-03-31 | 13:03:39 | FLUSH\_OFF | 1-4 |   |
| 2026-03-31 | 13:15:39 | FLUSH\_ON | 1-4 |   |
| 2026-03-31 | 13:18:39 | FLUSH\_OFF | 1-4 |   |
| 2026-03-31 | 13:30:40 | FLUSH\_ON | 1-4 |   |
| 2026-03-31 | 13:33:40 | FLUSH\_OFF | 1-4 |   |
| 2026-03-31 | 13:45:40 | FLUSH\_ON | 1-4 |   |
| 2026-03-31 | 13:48:40 | FLUSH\_OFF | 1-4 |   |
| 2026-03-31 | 14:00:41 | FLUSH\_ON | 1-4 |   |
| 2026-03-31 | 14:03:41 | FLUSH\_OFF | 1-4 |   |
| 2026-03-31 | 14:15:41 | FLUSH\_ON | 1-4 |   |
| 2026-03-31 | 14:18:41 | FLUSH\_OFF | 1-4 |   |
| 2026-03-31 | 14:30:42 | FLUSH\_ON | 1-4 |   |
| 2026-03-31 | 14:33:42 | FLUSH\_OFF | 1-4 |   |
| 2026-03-31 | 14:45:42 | FLUSH\_ON | 1-4 |   |
| 2026-03-31 | 14:48:42 | FLUSH\_OFF | 1-4 |   |
| 2026-03-31 | 15:00:43 | FLUSH\_ON | 1-4 |   |
| 2026-03-31 | 15:03:43 | FLUSH\_OFF | 1-4 |   |
| 2026-03-31 | 15:15:43 | FLUSH\_ON | 1-4 |   |
| 2026-03-31 | 15:18:43 | FLUSH\_OFF | 1-4 |   |
| 2026-03-31 | 15:30:43 | FLUSH\_ON | 1-4 |   |
| 2026-03-31 | 15:33:44 | FLUSH\_OFF | 1-4 |   |
| 2026-03-31 | 15:45:44 | FLUSH\_ON | 1-4 |   |
| 2026-03-31 | 15:48:44 | FLUSH\_OFF | 1-4 |   |
| 2026-03-31 | 16:00:44 | FLUSH\_ON | 1-4 |   |
| 2026-03-31 | 16:03:44 | FLUSH\_OFF | 1-4 |   |
| 2026-03-31 | 16:15:45 | FLUSH\_ON | 1-4 |   |
| 2026-03-31 | 16:18:45 | FLUSH\_OFF | 1-4 |   |
| 2026-03-31 | 16:30:45 | FLUSH\_ON | 1-4 |   |
| 2026-03-31 | 16:33:45 | FLUSH\_OFF | 1-4 |   |
| 2026-03-31 | 16:38:03 | BATH\_T |   | 28.16 |
| 2026-03-31 | 16:45:46 | FLUSH\_ON | 1-4 |   |
| 2026-03-31 | 16:48:46 | FLUSH\_OFF | 1-4 |   |
| 2026-03-31 | 17:00:46 | FLUSH\_ON | 1-4 |   |
| 2026-03-31 | 17:03:46 | FLUSH\_OFF | 1-4 |   |
| 2026-03-31 | 17:15:47 | FLUSH\_ON | 1-4 |   |
| 2026-03-31 | 17:18:47 | FLUSH\_OFF | 1-4 |   |
| 2026-03-31 | 17:30:47 | FLUSH\_ON | 1-4 |   |
| 2026-03-31 | 17:33:47 | FLUSH\_OFF | 1-4 |   |
| 2026-03-31 | 17:45:48 | FLUSH\_ON | 1-4 |   |
| 2026-03-31 | 17:48:48 | FLUSH\_OFF | 1-4 |   |
| 2026-03-31 | 18:00:48 | FLUSH\_ON | 1-4 |   |
| 2026-03-31 | 18:03:48 | FLUSH\_OFF | 1-4 |   |
| 2026-03-31 | 18:15:48 | FLUSH\_ON | 1-4 |   |
| 2026-03-31 | 18:18:49 | FLUSH\_OFF | 1-4 |   |
| 2026-03-31 | 18:30:49 | FLUSH\_ON | 1-4 |   |
| 2026-03-31 | 18:33:49 | FLUSH\_OFF | 1-4 |   |
| 2026-03-31 | 18:45:49 | FLUSH\_ON | 1-4 |   |
| 2026-03-31 | 18:48:49 | FLUSH\_OFF | 1-4 |   |
| 2026-03-31 | 19:00:50 | FLUSH\_ON | 1-4 |   |
| 2026-03-31 | 19:03:50 | FLUSH\_OFF | 1-4 |   |
| 2026-03-31 | 19:15:50 | FLUSH\_ON | 1-4 |   |
| 2026-03-31 | 19:18:50 | FLUSH\_OFF | 1-4 |   |

… (380 more rows in the original file)

## pilot3\_optode\_log.csv

[Open the file](inputs/pilot3_optode_log.csv) · CSV table, 2.5 MB

| # OxyTrace OT-4 export  fw 3.18  s/n OT4-20731 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| # channels 1-4: % air saturation (T-compensated | per-port Pt100) |   |   |   |   |   |   |   |   |
| # aux\_in: not connected |   |   |   |   |   |   |   |   |   |
| # clock: host PC |   |   |   |   |   |   |   |   |   |
| # file: run3\_0331.otl |   |   |   |   |   |   |   |   |   |
| date | time | o2\_ch1\_pct | o2\_ch2\_pct | o2\_ch3\_pct | o2\_ch4\_pct | temp\_ch1\_C | temp\_ch2\_C | temp\_ch3\_C | temp\_ch4\_C |
| 2026-03-31 | 12:30:00 | 98.89 | 98.59 | 98.61 | 98.31 | 27.96 | 27.97 | 27.97 | 27.96 |
| 2026-03-31 | 12:30:05 | 98.74 | 98.57 | 98.42 | 98.72 | 27.97 | 27.98 | 27.97 | 27.96 |
| 2026-03-31 | 12:30:10 | 98.77 | 98.67 | 98.55 | 98.75 | 27.97 | 27.96 | 27.97 | 27.97 |
| 2026-03-31 | 12:30:15 | 98.53 | 98.58 | 98.81 | 98.65 | 27.97 | 27.97 | 27.96 | 27.97 |
| 2026-03-31 | 12:30:20 | 99.02 | 98.61 | 98.89 | 98.56 | 27.97 | 27.98 | 27.98 | 27.96 |
| 2026-03-31 | 12:30:25 | 98.95 | 98.71 | 99.05 | 98.64 | 27.97 | 27.95 | 27.97 | 27.97 |
| 2026-03-31 | 12:30:30 | 98.53 | 98.78 | 98.59 | 98.95 | 27.96 | 27.99 | 27.96 | 27.98 |
| 2026-03-31 | 12:30:35 | 98.89 | 98.84 | 98.64 | 98.35 | 27.98 | 27.97 | 27.96 | 27.98 |
| 2026-03-31 | 12:30:40 | 98.81 | 98.72 | 98.91 | 98.85 | 27.96 | 27.98 | 27.98 | 27.97 |
| 2026-03-31 | 12:30:45 | 98.22 | 98.88 | 98.89 | 98.61 | 27.98 | 27.98 | 27.98 | 27.98 |
| 2026-03-31 | 12:30:50 | 98.52 | 98.76 | 98.98 | 98.71 | 27.98 | 27.98 | 27.96 | 27.98 |
| 2026-03-31 | 12:30:55 | 98.97 | 98.77 | 98.88 | 98.95 | 27.98 | 27.98 | 27.98 | 27.97 |
| 2026-03-31 | 12:31:00 | 99.02 | 98.82 | 98.83 | 98.96 | 27.98 | 27.98 | 27.98 | 27.98 |
| 2026-03-31 | 12:31:05 | 98.94 | 98.67 | 98.86 | 98.70 | 27.96 | 27.97 | 27.96 | 27.96 |
| 2026-03-31 | 12:31:10 | 98.77 | 98.87 | 99.19 | 98.62 | 27.96 | 27.98 | 27.98 | 27.98 |
| 2026-03-31 | 12:31:15 | 98.88 | 98.45 | 98.67 | 98.76 | 27.98 | 27.98 | 27.98 | 27.99 |
| 2026-03-31 | 12:31:20 | 98.73 | 99.04 | 98.89 | 98.52 | 27.99 | 27.98 | 27.99 | 27.98 |
| 2026-03-31 | 12:31:25 | 98.67 | 98.85 | 98.44 | 98.79 | 27.99 | 27.97 | 27.98 | 27.98 |
| 2026-03-31 | 12:31:30 | 98.70 | 98.56 | 99.05 | 98.90 | 27.99 | 27.99 | 27.98 | 27.98 |
| 2026-03-31 | 12:31:35 | 99.09 | 98.45 | 98.81 | 98.79 | 27.97 | 27.98 | 27.98 | 27.98 |
| 2026-03-31 | 12:31:40 | 98.77 | 98.92 | 99.02 | 98.74 | 28.00 | 27.99 | 27.99 | 27.98 |
| 2026-03-31 | 12:31:45 | 98.55 | 99.12 | 98.69 | 98.84 | 27.98 | 27.99 | 27.99 | 27.97 |
| 2026-03-31 | 12:31:50 | 98.88 | 98.50 | 98.76 | 98.62 | 27.98 | 27.97 | 27.98 | 27.99 |
| 2026-03-31 | 12:31:55 | 98.93 | 98.67 | 98.81 | 98.72 | 27.98 | 27.99 | 27.99 | 27.98 |
| 2026-03-31 | 12:32:00 | 98.67 | 99.05 | 98.57 | 98.82 | 27.98 | 27.98 | 27.99 | 27.98 |
| 2026-03-31 | 12:32:05 | 98.73 | 98.88 | 98.86 | 98.64 | 27.99 | 27.98 | 27.98 | 27.99 |
| 2026-03-31 | 12:32:10 | 98.88 | 98.75 | 98.99 | 98.88 | 28.00 | 27.98 | 28.00 | 27.99 |
| 2026-03-31 | 12:32:15 | 98.52 | 98.77 | 98.44 | 99.07 | 28.00 | 27.99 | 27.98 | 28.00 |
| 2026-03-31 | 12:32:20 | 98.84 | 98.67 | 98.65 | 98.58 | 28.00 | 28.00 | 27.98 | 27.99 |
| 2026-03-31 | 12:32:25 | 98.84 | 98.85 | 98.61 | 98.37 | 27.99 | 27.99 | 27.99 | 27.99 |
| 2026-03-31 | 12:32:30 | 98.61 | 98.61 | 98.58 | 98.89 | 27.98 | 27.98 | 28.00 | 27.99 |
| 2026-03-31 | 12:32:35 | 98.45 | 98.50 | 98.73 | 98.80 | 27.98 | 27.98 | 27.99 | 27.98 |
| 2026-03-31 | 12:32:40 | 98.74 | 98.57 | 98.87 | 98.78 | 28.00 | 28.00 | 27.99 | 27.99 |
| 2026-03-31 | 12:32:45 | 98.54 | 99.01 | 98.47 | 98.64 | 27.98 | 27.98 | 28.00 | 28.00 |
| 2026-03-31 | 12:32:50 | 99.01 | 98.72 | 98.69 | 98.64 | 27.98 | 27.99 | 27.99 | 28.00 |
| 2026-03-31 | 12:32:55 | 98.74 | 98.92 | 98.81 | 99.16 | 28.00 | 27.99 | 27.99 | 27.97 |
| 2026-03-31 | 12:33:00 | 98.82 | 99.02 | 98.79 | 98.66 | 28.01 | 27.99 | 28.00 | 27.99 |
| 2026-03-31 | 12:33:05 | 98.80 | 98.62 | 98.63 | 98.95 | 27.99 | 28.00 | 28.01 | 27.99 |
| 2026-03-31 | 12:33:10 | 98.64 | 98.52 | 98.92 | 98.61 | 27.98 | 27.99 | 27.99 | 27.99 |
| 2026-03-31 | 12:33:15 | 98.75 | 98.99 | 99.18 | 98.58 | 27.99 | 27.99 | 28.00 | 27.99 |
| 2026-03-31 | 12:33:20 | 98.75 | 99.00 | 98.68 | 98.58 | 28.01 | 28.00 | 28.00 | 28.00 |
| 2026-03-31 | 12:33:25 | 98.80 | 98.86 | 98.77 | 98.62 | 28.00 | 27.98 | 28.02 | 27.99 |
| 2026-03-31 | 12:33:30 | 98.90 | 98.95 | 98.66 | 98.94 | 28.00 | 28.00 | 28.01 | 28.01 |
| 2026-03-31 | 12:33:35 | 98.57 | 98.88 | 98.84 | 98.79 | 28.01 | 28.01 | 28.00 | 28.01 |
| 2026-03-31 | 12:33:40 | 98.70 | 98.95 | 98.63 | 98.89 | 28.01 | 28.02 | 28.01 | 27.99 |
| 2026-03-31 | 12:33:45 | 99.11 | 98.65 | 98.54 | 99.29 | 28.00 | 28.00 | 28.01 | 28.00 |
| 2026-03-31 | 12:33:50 | 98.81 | 98.95 | 98.70 | 98.96 | 28.02 | 27.99 | 28.01 | 28.01 |
| 2026-03-31 | 12:33:55 | 98.77 | 99.01 | 98.58 | 99.16 | 28.02 | 28.02 | 28.01 | 28.01 |
| 2026-03-31 | 12:34:00 | 98.96 | 98.91 | 98.81 | 98.71 | 28.00 | 28.01 | 28.02 | 28.02 |
| 2026-03-31 | 12:34:05 | 98.58 | 98.47 | 98.92 | 98.64 | 28.02 | 28.01 | 28.00 | 28.02 |
| 2026-03-31 | 12:34:10 | 98.52 | 99.05 | 99.26 | 98.97 | 28.01 | 28.01 | 28.02 | 28.01 |
| 2026-03-31 | 12:34:15 | 98.91 | 99.08 | 98.76 | 99.11 | 28.00 | 28.03 | 28.03 | 28.00 |
| 2026-03-31 | 12:34:20 | 98.91 | 98.55 | 98.94 | 98.99 | 28.01 | 28.02 | 28.01 | 28.02 |
| 2026-03-31 | 12:34:25 | 98.57 | 98.69 | 98.45 | 98.48 | 28.03 | 28.02 | 28.03 | 28.01 |

… (37,927 more rows in the original file)

## pilot3\_quick\_look.xlsx

[Open the file](inputs/pilot3_quick_look.xlsx) · Excel workbook, 34 KB

**Sheet: Summary**

| Pilot run 3 quick look |   |   |   |
|---|---|---|---|
| YG, 6 Apr. Rough numbers for the meeting. |   |   |   |
|   | Ch1 fed | Ch2 sham | Ch3 fed |
| Fish (g) | 148.2 | 64.1 | 92.6 |
| Chamber water (L) | 5.25 | 5.25 | 5.25 |
| DO at 100 % (mg/L) | 7.83 | 7.83 | 7.83 |
| Feed given (g dry) | 2.22 | 0 | 1.39 |
| Resting rate (mg O2/h) | 23.9734 | 12.1058 | 16.17 |
| Resting rate (mg O2/kg/h) | 161.764 | 188.858 | 174.623 |
| Highest reading after feeding (mg O2/h) | 78.2087 | 31.7802 | 49.0355 |
| SDA (mg O2) | 760.24 |   | 453.744 |
| SDA as % of feed energy | 0.2376 |   | 0.2265 |
| Readings kept / total | 130 / 199 | 97 / 199 | 130 / 199 |
| How I did it |   |   |   |
| Took each reading from 60 s after FLUSH\_OFF in the controller log, 9.5 min long, straight line through the optode %. |   |   |   |
| Kept a reading if R2 was 0.98 or better (from the protocol). Gaps filled straight across from the neighbours for the SDA sum. |   |   |   |
| Resting = mean of the five lowest kept readings. |   |   |   |
| Ch4 is the blank. Its slope averages about zero, slightly up if anything, so no background taken off. |   |   |   |
| Flush: 3 min at 8 L/min = 24 L, more than four chamber volumes, so each reading starts fresh. |   |   |   |
| A lot of the second night dropped out on R2. Fish moving about? |   |   |   |

**Sheet: Readings**

|   |   |   |   |   |   |   |   |   |   |   |   | grey italic = filled |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Reading | Mid-time (laptop) | Ch1 slope %/min | Ch2 slope | Ch3 slope | Ch4 slope | Ch1 R2 | Ch2 R2 | Ch3 R2 | Ch1 MO2 mg/h | Ch2 MO2 | Ch3 MO2 | Ch1 filled | Ch2 filled | Ch3 filled |
| 1 | 2026-03-31 12:39 | 0.0112 | 0.0085 | 0.0091 | 0.0292 | 0.028 | 0.0131 | 0.0137 |   |   |   |   |   |   |
| 2 | 2026-03-31 12:54 | 0.0024 | 0.014 | 0.0027 | 0.018 | 0.0013 | 0.0399 | 0.0013 |   |   |   |   |   |   |
| 3 | 2026-03-31 13:09 | 0.0103 | 0.005 | 0.0094 | 0.0194 | 0.0208 | 0.0047 | 0.0189 |   |   |   |   |   |   |
| 4 | 2026-03-31 13:24 | -0.0056 | -0.0027 | -0.0009 | 0.0228 | 0.0055 | 0.0011 | 0.0001 |   |   |   |   |   |   |
| 5 | 2026-03-31 13:39 | 0.0099 | 0.0115 | 0.0031 | 0.0226 | 0.0166 | 0.019 | 0.0018 |   |   |   |   |   |   |
| 6 | 2026-03-31 13:54 | 0.0039 | 0.0008 | 0.0106 | 0.0096 | 0.0027 | 0.0001 | 0.0206 |   |   |   |   |   |   |
| 7 | 2026-03-31 14:09 | -2.7273 | -1.4312 | -1.8809 | 0.0069 | 0.9992 | 0.9977 | 0.9986 | 67.2675 | 35.2998 | 46.3915 | 67.2675 | 35.2998 | 46.3915 |
| 8 | 2026-03-31 14:24 | -2.6139 | -1.4357 | -1.857 | 0.0088 | 0.999 | 0.9977 | 0.9983 | 64.4705 | 35.4108 | 45.802 | 64.4705 | 35.4108 | 45.802 |
| 9 | 2026-03-31 14:39 | -2.5661 | -1.2849 | -1.7274 | 0.0241 | 0.9992 | 0.9963 | 0.998 | 63.2916 | 31.6914 | 42.6055 | 63.2916 | 31.6914 | 42.6055 |
| 10 | 2026-03-31 14:54 | -2.4066 | -1.219 | -1.6271 | 0.0037 | 0.9987 | 0.9965 | 0.9974 | 59.3576 | 30.066 | 40.1316 | 59.3576 | 30.066 | 40.1316 |
| 11 | 2026-03-31 15:09 | -2.2566 | -1.1376 | -1.5867 | 0.0174 | 0.9985 | 0.9968 | 0.9977 | 55.6579 | 28.0583 | 39.1352 | 55.6579 | 28.0583 | 39.1352 |
| 12 | 2026-03-31 15:24 | -2.1634 | -1.0755 | -1.5016 | 0.0199 | 0.9987 | 0.9948 | 0.9974 | 53.3592 | 26.5267 | 37.0362 | 53.3592 | 26.5267 | 37.0362 |
| 13 | 2026-03-31 15:39 | -2.0601 | -1.089 | -1.3977 | 0.0093 | 0.9986 | 0.9967 | 0.9964 | 50.8113 | 26.8596 | 34.4736 | 50.8113 | 26.8596 | 34.4736 |
| 14 | 2026-03-31 15:54 | -1.9736 | -1.0217 | -1.3752 | 0.0132 | 0.9984 | 0.9945 | 0.9972 | 48.6779 | 25.1997 | 33.9186 | 48.6779 | 25.1997 | 33.9186 |
| 15 | 2026-03-31 16:09 | -1.8885 | -0.9619 | -1.3305 | 0.0093 | 0.9981 | 0.9952 | 0.9968 | 46.5789 | 23.7248 | 32.8161 | 46.5789 | 23.7248 | 32.8161 |
| 16 | 2026-03-31 16:24 | -1.8106 | -0.9101 | -1.255 | 0.0158 | 0.9981 | 0.9933 | 0.9961 | 44.6575 | 22.4472 | 30.9539 | 44.6575 | 22.4472 | 30.9539 |
| 17 | 2026-03-31 16:39 | -1.7533 | -0.8754 | -1.2076 | 0.0045 | 0.9977 | 0.994 | 0.9958 | 43.2443 | 21.5913 | 29.7849 | 43.2443 | 21.5913 | 29.7849 |
| 18 | 2026-03-31 16:54 | -1.7116 | -0.8554 | -1.1478 | 0.0081 | 0.9977 | 0.9932 | 0.9966 | 42.2158 | 21.098 | 28.3099 | 42.2158 | 21.098 | 28.3099 |
| 19 | 2026-03-31 17:09 | -1.7501 | -0.8401 | -1.1224 | 0.0198 | 0.9986 | 0.9932 | 0.996 | 43.1653 | 20.7206 | 27.6834 | 43.1653 | 20.7206 | 27.6834 |
| 20 | 2026-03-31 17:24 | -1.6562 | -0.9017 | -1.0618 | 0.0059 | 0.9978 | 0.9939 | 0.9952 | 40.8493 | 22.24 | 26.1888 | 40.8493 | 22.24 | 26.1888 |
| 21 | 2026-03-31 17:39 | -1.5474 | -0.9001 | -1.0859 | 0.0107 | 0.9985 | 0.9937 | 0.9956 | 38.1658 | 22.2005 | 26.7832 | 38.1658 | 22.2005 | 26.7832 |
| 22 | 2026-03-31 17:54 | -1.4835 | -0.792 | -1.13 | 0.0022 | 0.9969 | 0.9914 | 0.9957 | 36.5898 | 19.5343 | 27.8709 | 36.5898 | 19.5343 | 27.8709 |
| 23 | 2026-03-31 18:09 | -1.426 | -0.7097 | -1.0087 | 0.0146 | 0.9971 | 0.9899 | 0.9952 | 35.1716 | 17.5044 | 24.8791 | 35.1716 | 17.5044 | 24.8791 |
| 24 | 2026-03-31 18:24 | -1.4106 | -0.691 | -0.958 | 0.0111 | 0.9976 | 0.988 | 0.9951 | 34.7917 | 17.0432 | 23.6286 | 34.7917 | 17.0432 | 23.6286 |
| 25 | 2026-03-31 18:39 | -1.3894 | -0.6899 | -0.936 | 0.0203 | 0.9968 | 0.9915 | 0.994 | 34.2689 | 17.016 | 23.086 | 34.2689 | 17.016 | 23.086 |
| 26 | 2026-03-31 18:54 | -1.3813 | -0.6712 | -0.9511 | 0.0131 | 0.9977 | 0.9875 | 0.9933 | 34.0691 | 16.5548 | 23.4584 | 34.0691 | 16.5548 | 23.4584 |
| 27 | 2026-03-31 19:09 | -1.543 | -0.6487 | -1.1117 | 0.0116 | 0.9982 | 0.9886 | 0.9957 | 38.0573 | 15.9999 | 27.4195 | 38.0573 | 15.9999 | 27.4195 |
| 28 | 2026-03-31 19:24 | -1.5285 | -0.631 | -1.0092 | 0.0077 | 0.9971 | 0.9844 | 0.9937 | 37.6997 | 15.5633 | 24.8914 | 37.6997 | 15.5633 | 24.8914 |
| 29 | 2026-03-31 19:39 | -1.3431 | -0.6368 | -0.9551 | 0.0063 | 0.9972 | 0.9832 | 0.9935 | 33.1269 | 15.7064 | 23.5571 | 33.1269 | 15.7064 | 23.5571 |
| 30 | 2026-03-31 19:54 | -1.3483 | -0.6465 | -0.853 | 0.0118 | 0.9978 | 0.9864 | 0.9926 | 33.2551 | 15.9456 | 21.0388 | 33.2551 | 15.9456 | 21.0388 |
| 31 | 2026-03-31 20:09 | -1.3493 | -0.6155 | -0.8312 | 0.0077 | 0.9973 | 0.9846 | 0.993 | 33.2798 | 15.181 | 20.5011 | 33.2798 | 15.181 | 20.5011 |
| 32 | 2026-03-31 20:24 | -1.3712 | -0.5865 | -0.8429 | 0.0085 | 0.9954 | 0.9891 | 0.9932 | 33.82 | 14.4657 | 20.7897 | 33.82 | 14.4657 | 20.7897 |
| 33 | 2026-03-31 20:39 | -1.1908 | -0.6037 | -0.81 | 0.0095 | 0.9964 | 0.9852 | 0.9913 | 29.3705 | 14.89 | 19.9782 | 29.3705 | 14.89 | 19.9782 |
| 34 | 2026-03-31 20:54 | -1.1769 | -0.5966 | -0.8626 | 0.0212 | 0.9951 | 0.9872 | 0.9925 | 29.0277 | 14.7148 | 21.2756 | 29.0277 | 14.7148 | 21.2756 |
| 35 | 2026-03-31 21:09 | -1.2494 | -0.5719 | -0.9064 | 0.0197 | 0.9956 | 0.9865 | 0.9935 | 30.8158 | 14.1056 | 22.3559 | 30.8158 | 14.1056 | 22.3559 |
| 36 | 2026-03-31 21:24 | -1.3987 | -0.554 | -0.7972 | 0.027 | 0.9964 | 0.9813 | 0.989 | 34.4982 | 13.6641 | 19.6625 | 34.4982 | 13.6641 | 19.6625 |
| 37 | 2026-03-31 21:39 | -1.1869 | -0.5603 | -0.7703 | 0.0014 | 0.9953 | 0.9786 | 0.9907 | 29.2743 |   | 18.9991 | 29.2743 | 13.7 | 18.9991 |
| 38 | 2026-03-31 21:54 | -1.2019 | -0.5553 | -0.7311 | 0.0177 | 0.9962 | 0.9804 | 0.9919 | 29.6443 | 13.6962 | 18.0322 | 29.6443 | 13.6962 | 18.0322 |
| 39 | 2026-03-31 22:09 | -1.1176 | -0.5523 | -0.7244 | 0.0183 | 0.9965 | 0.9832 | 0.9916 | 27.565 | 13.6222 | 17.867 | 27.565 | 13.6222 | 17.867 |
| 40 | 2026-03-31 22:24 | -1.0827 | -0.5345 | -0.7273 | 0.0074 | 0.9949 | 0.9834 | 0.9907 | 26.7043 | 13.1832 | 17.9385 | 26.7043 | 13.1832 | 17.9385 |
| 41 | 2026-03-31 22:39 | -1.0788 | -0.5477 | -0.7215 | 0.012 | 0.9961 | 0.9846 | 0.99 | 26.6081 | 13.5087 | 17.7954 | 26.6081 | 13.5087 | 17.7954 |
| 42 | 2026-03-31 22:54 | -1.0819 | -0.5394 | -0.7209 | 0.0074 | 0.9962 | 0.9842 | 0.99 | 26.6845 | 13.304 | 17.7806 | 26.6845 | 13.304 | 17.7806 |
| 43 | 2026-03-31 23:09 | -1.1214 | -0.5416 | -0.7181 | 0.0253 | 0.9953 | 0.9826 | 0.9898 | 27.6588 | 13.3583 | 17.7116 | 27.6588 | 13.3583 | 17.7116 |
| 44 | 2026-03-31 23:24 | -1.0845 | -0.6581 | -0.7655 | 0.0102 | 0.9958 | 0.9881 | 0.9875 | 26.7487 | 16.2317 | 18.8807 | 26.7487 | 16.2317 | 18.8807 |
| 45 | 2026-03-31 23:39 | -1.0539 | -0.5378 | -0.7216 | 0.0109 | 0.9955 | 0.9832 | 0.9913 | 25.9939 | 13.2646 | 17.7979 | 25.9939 | 13.2646 | 17.7979 |
| 46 | 2026-03-31 23:54 | -1.0693 | -0.5326 | -0.7122 | 0.0091 | 0.9953 | 0.9792 | 0.9908 | 26.3737 |   | 17.5661 | 26.3737 | 13 | 17.5661 |
| 47 | 2026-04-01 00:09 | -1.0528 | -0.5199 | -0.7124 | 0.0106 | 0.9958 | 0.9831 | 0.9892 | 25.9668 | 12.8231 | 17.571 | 25.9668 | 12.8231 | 17.571 |
| 48 | 2026-04-01 00:24 | -1.0516 | -0.5066 | -0.7035 | 0.0067 | 0.9966 | 0.9809 | 0.9887 | 25.9372 | 12.495 | 17.3515 | 25.9372 | 12.495 | 17.3515 |
| 49 | 2026-04-01 00:39 | -1.0659 | -0.5019 | -0.6947 | 0.001 | 0.9951 | 0.9792 | 0.9915 | 26.2899 |   | 17.1344 | 26.2899 | 12.6 | 17.1344 |
| 50 | 2026-04-01 00:54 | -1.2304 | -0.5067 | -0.7215 | 0.0143 | 0.9963 | 0.9773 | 0.9888 | 30.3472 |   | 17.7954 | 30.3472 | 12.7 | 17.7954 |
| 51 | 2026-04-01 01:09 | -1.052 | -0.517 | -0.6861 | 0.0193 | 0.9959 | 0.9801 | 0.9907 | 25.9471 | 12.7515 | 16.9223 | 25.9471 | 12.7515 | 16.9223 |
| 52 | 2026-04-01 01:24 | -1.0224 | -0.5179 | -0.6763 | 0.012 | 0.9952 | 0.9801 | 0.9865 | 25.217 | 12.7737 | 16.6806 | 25.217 | 12.7737 | 16.6806 |
| 53 | 2026-04-01 01:39 | -1.0631 | -0.5041 | -0.682 | 0.0151 | 0.9959 | 0.9841 | 0.99 | 26.2208 | 12.4334 | 16.8212 | 26.2208 | 12.4334 | 16.8212 |
| 54 | 2026-04-01 01:54 | -1.0345 | -0.5472 | -0.7313 | -0.0039 | 0.9958 | 0.9814 | 0.9883 | 25.5154 | 13.4964 | 18.0371 | 25.5154 | 13.4964 | 18.0371 |
| 55 | 2026-04-01 02:09 | -1.0003 | -0.4982 | -0.7013 | 0.0084 | 0.9957 | 0.9783 | 0.9865 | 24.6719 |   | 17.2972 | 24.6719 | 13.2 | 17.2972 |
| 56 | 2026-04-01 02:24 | -1.0087 | -0.4989 | -0.6785 | 0.0155 | 0.9951 | 0.9778 | 0.9888 | 24.8791 |   | 16.7349 | 24.8791 | 13 | 16.7349 |
| 57 | 2026-04-01 02:39 | -1.0061 | -0.5145 | -0.6832 | 0.0009 | 0.9951 | 0.9838 | 0.9886 | 24.815 | 12.6899 | 16.8508 | 24.815 | 12.6899 | 16.8508 |
| 58 | 2026-04-01 02:54 | -0.9884 | -0.4912 | -0.6878 | 0.0057 | 0.9939 | 0.9784 | 0.9906 | 24.3784 |   | 16.9642 | 24.3784 | 12.5 | 16.9642 |

… (153 more rows in the original file)

## quote\_Q-26-0417\_parts.pdf

[Open the file](inputs/quote_Q-26-0417_parts.pdf) · PDF, 65 KB

```
--- page 1 of 2 ---
Bayou City Aquatic Supply, 6114 Hempstead Rd, Houston TX
Quote Q-26-0417   page 1
Bayou City Aquatic Supply
Quote Q-26-0417 for Sims Bayou Proteins, attention Ashley Ross. 8 April 2026, good for 30 days. Prices each,
before tax.
Respirometry chambers
Clear acrylic tube, gasketed end plates, 1/2 in barbs for flush and recirculation. Water volume is the chamber alone,
full to the plates.
Part
Inside diameter
Inside length
Water volume
Price
Lead time
C-90
90 mm
300 mm
1.91 L
$118
stock
C-115
115 mm
325 mm
3.37 L
$142
stock
C-140
140 mm
400 mm
6.16 L
$189
3 weeks
C-190
190 mm
500 mm
14.18 L
$306
5 weeks
Feed port with plug, fitted to any lid: $38. Lets a pellet be dropped in with the flush running.
Recirculation pumps, 12 V submersible
For the loop that keeps the chamber stirred and moves water past the probe. The loop built for your pilot (0.36 L) fits
all four chambers.
Part
Flow in your pilot loop
Current
Price
Remarks
R-6
4.5 L/min
0.50 A
$46
You have four. Motor is cooled by the
water it pumps
R-3
1.2 L/min
0.25 A
$31
Motor is cooled by the water it pumps

--- page 2 of 2 ---
Bayou City Aquatic Supply, 6114 Hempstead Rd, Houston TX
Quote Q-26-0417   page 2
Flush pumps, 12 V submersible, soft start
Part
Rated flow, open outlet
Maximum head
Current running
Price
Remarks
P-1
8 L/min
1.2 m
1.0 A
$29
You have four
P-2
17 L/min
2.6 m
1.5 A
$54
stock
P-3
25 L/min
4.0 m
3.0 A
$97
stock
Head in metres at each flow
L/min
0
2
4
5
6
7
8
10
12
15
20
P-1
1.20
1.10
0.86
0.69
0.49
0.26
0.00
P-2
2.60
2.54
2.41
2.31
2.20
2.07
1.93
1.60
1.21
0.52
P-3
4.00
3.96
3.85
3.78
3.69
3.60
3.49
3.23
2.93
2.41
1.32
Current is nearly constant along the curve. Curves are for seawater at 25 C.
Optode meter
OxyTrace OT-4, same as the one you have (OT4-20731). Quoted: one more, serial OT4-21188, $3,950, two weeks.
Four fresh caps $64 each.
Item
OT-4
Optical ports
4
Temperature
4 Pt100 inputs, one paired to each port. Resolution 0.01 C, accuracy 0.1 C
Output
% air saturation, corrected for the paired temperature. Salinity is not applied; convert
to mg/L in your own software
Noise near 100 %
0.2 % air saturation, 1 s.d., one record
Shortest record interval
5 s with four ports in use, 2 s with one
Response
63 % in under 8 s in moving water
Cap life
about 300 h at 5 s before the span drifts by more than 2 %
Aux input
one, digital, 3 to 24 V. Its state is written on every record
Clock
the PC it is plugged into
Returns within 14 days if unused. Acrylic is made to order in the 140 and 190 sizes and can't come back.
```

## rig\_config\_pilot.json

[Open the file](inputs/rig_config_pilot.json) · JSON data, 1 KB

```
{
  "rig": "pilot3",
  "log_interval_s": 5,
  "channels": [
    {
      "id": 1,
      "relay": 1,
      "meter": "OT4-20731",
      "port": 1,
      "water_volume_l": 5.25,
      "flush_s": 180,
      "wait_s": 60,
      "measure_s": 660,
      "start_offset_s": 0
    },
    {
      "id": 2,
      "relay": 2,
      "meter": "OT4-20731",
      "port": 2,
      "water_volume_l": 5.25,
      "flush_s": 180,
      "wait_s": 60,
      "measure_s": 660,
      "start_offset_s": 0
    },
    {
      "id": 3,
      "relay": 3,
      "meter": "OT4-20731",
      "port": 3,
      "water_volume_l": 5.25,
      "flush_s": 180,
      "wait_s": 60,
      "measure_s": 660,
      "start_offset_s": 0
    },
    {
      "id": 4,
      "relay": 4,
      "meter": "OT4-20731",
      "port": 4,
      "water_volume_l": 5.25,
      "flush_s": 180,
      "wait_s": 60,
      "measure_s": 660,
      "start_offset_s": 0
    }
  ]
}
```

## tank4\_weigh\_ins.xlsx

[Open the file](inputs/tank4_weigh_ins.xlsx) · Excel workbook, 7 KB

**Sheet: Tank 4**

| Tank 4 - red drum weigh-in sheet |   |   |   |   |   |
|---|---|---|---|---|---|
| Weighed wet on the Ohaus, MS-222 sedated, fasted 24 h. TL to the mm. Ration since February: 1.6 % body weight/day, control pellet. Tank held at 28 C. |   |   |   |   |   |
| PIT (last 5) | 10 Mar 2026 wt (g) | 10 Mar TL (mm) | 10 Apr 2026 wt (g) | 10 Apr TL (mm) | Notes |
| 70307 | 72.1 | 197 | 93.1 | 208 |   |
| 15505 | 78 | 197 | 101.1 | 215 |   |
| 70006 | 48.2 | 168 | 63.7 | 184 |   |
| 19597 | 52.8 | 171 | 67.9 | 187 |   |
| 96229 | 59.1 | 178 | 76.1 | 196 |   |
| 63305 | 74.9 | 194 | 94.7 | 207 | fin nip, left pec |
| 38907 | 78 | 197 | 98.4 | 215 |   |
| 11631 | 68.1 | 188 | 87.2 | 201 |   |
| 82977 | 66.1 | 184 | 84 | 201 |   |
| 43889 | 60.9 | 177 | 76.4 | 195 |   |
| 89124 | 51.8 | 173 | 64.8 | 186 |   |
| 66231 | 45 | 166 | 57.3 | 179 |   |
| 14801 | 79.5 | 198 | 98.9 | 212 |   |
| 46174 | 82.9 | 203 | 105.2 | 217 |   |
| 34327 | 63.2 | 184 | 82.2 | 200 |   |
| 57692 | 55.8 | 177 | 70.9 | 186 |   |
| 49535 | 68.6 | 189 | 87.9 | 202 |   |
| 18414 | 68.9 | 189 | 89.4 | 204 | scale loss R flank - healed |
| 57058 | 58.1 | 182 | 73 | 191 |   |
| 74878 | 57.3 | 173 | 73.8 | 191 |   |
| 18753 | 62.5 | 187 | 80.9 | 203 |   |
| 91910 | 73.6 | 192 | 93.1 | 214 |   |
| 71002 | 49.1 | 167 | 61.7 | 182 |   |
| 87442 | 68.9 | 186 | 91.3 | 209 |   |
| 77645 | 71.1 | 192 | 88.7 | 203 |   |
| 50444 | 50.6 | 170 | 63.4 | 180 |   |
| 24060 | 81.3 | 200 | 104.1 | 219 |   |
| 78650 | 47.8 | 166 | 60.9 | 179 |   |
| 80695 | 51.4 | 172 | 66.1 | 186 |   |
| 38084 | 56.2 | 171 | 71.9 | 188 |   |
| 67438 | 96.5 | 214 | 120.8 | 230 |   |
| 61358 | 80.8 | 201 | 103.1 | 211 |   |
| 60115 | 53.9 | 176 | 69.9 | 189 |   |
| 59460 | 64.9 | 184 | 85.9 | 201 | re-tagged 10 Apr, was 40118 |
| 29351 | 41.8 | 162 | 53.6 | 175 |   |
| 23891 | 66.5 | 185 | 85.4 | 204 |   |
| 62974 | 52.6 | 172 | 68.9 | 191 |   |
| 89012 | 32.7 | 145 | 41.3 | 158 |   |
| 68759 | 53.5 | 175 | 68.3 | 186 |   |
| 45083 | 58.4 | 179 | 74 | 193 |   |
| 52162 | 74.7 | 193 | 94.6 | 208 |   |
| 16959 | 45.1 | 160 | 56.6 | 176 |   |
| 51117 | 44.3 | 161 | 58.8 | 181 |   |
| 81019 | 45.2 | 164 | 58.9 | 179 |   |
| 38116 | 74.1 | 195 | 93.6 | 209 |   |
| 72127 | 58.8 | 179 | 76.6 | 198 |   |
| 45878 | 54.1 | 174 | 68.1 | 189 |   |
| 92201 | 55 | 175 | 68.2 | 187 |   |
| 49311 | 83.7 | 201 | 103.6 | 217 | cloudy eye, watching |
| 58162 | 52.1 | 172 | 67.5 | 190 |   |
| 88732 | 57.2 | 179 | 73.8 | 194 |   |
| 58875 | 89.4 | 213 | 112.1 | 226 |   |
| 32622 | 41.3 | 159 | 56 | 179 |   |
| 14160 | 63.8 | 185 | 82.4 | 198 |   |
| 84567 | 52.5 | 171 | 68.8 | 188 |   |
| 98459 | 48.1 | 166 | 62.2 | 181 |   |
| 59037 | 55.4 | 177 | 69.7 | 190 |   |

… (9 more rows in the original file)

## water\_log\_mar\_apr.xlsx

[Open the file](inputs/water_log_mar_apr.xlsx) · Excel workbook, 7 KB

**Sheet: Water log**

| Recirc system 2 (Tanks 2, 4 and the respirometer bath share this water) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Date | Time | Where | Temp (C) | Salinity (ppt) | pH | TAN (mg/L) | DO handheld (mg/L) | DO handheld (% sat) | Winkler DO (mg/L) | By | Notes |
| 2026-03-09 | 08:36 | Tank 4 | 27.8 | 27.3 | 7.96 | 0.12 | 6.6 | 98.3 |   | YG |   |
| 2026-03-10 | 08:14 | Tank 4 | 28.1 | 27.3 | 7.84 | 0.08 | 6.72 | 99.2 |   | YG |   |
| 2026-03-11 | 08:36 | Tank 4 | 27.8 | 27.7 | 7.87 | 0.1 | 6.59 | 98.4 |   | YG |   |
| 2026-03-12 | 08:23 | Tank 4 | 28 | 27.8 | 7.94 | 0.05 | 6.57 | 98.1 |   | CP |   |
| 2026-03-13 | 08:43 | Tank 4 | 28 | 27.3 | 7.9 | 0.11 | 6.53 | 97.8 |   | YG |   |
| 2026-03-15 | 08:10 | Tank 4 | 27.9 | 27.5 | 7.84 | 0.17 | 6.61 | 97.7 |   | YG |   |
| 2026-03-16 | 08:30 | Tank 4 | 28 | 26.9 | 7.9 | 0.04 | 6.58 | 97.8 |   | YG |   |
| 2026-03-17 | 08:27 | Tank 4 | 28.1 | 27.5 | 7.85 | 0.11 | 6.52 | 97.8 |   | YG |   |
| 2026-03-18 | 08:14 | Tank 4 | 28.1 | 28.1 | 7.94 | 0.15 | 6.64 | 99.6 |   | CP |   |
| 2026-03-19 | 08:47 | Tank 4 | 28.2 | 27.6 | 7.9 | 0.14 | 6.56 | 98.2 |   | YG |   |
| 2026-03-20 | 08:06 | Tank 4 | 28 | 29.4 | 7.94 | 0.07 | 6.49 | 98.5 |   | CP | low top-up, added 180 L fresh after reading |
| 2026-03-21 | 08:23 | Tank 4 | 28.1 | 27.2 | 7.84 | 0.14 | 6.55 | 98.2 |   | CP |   |
| 2026-03-23 | 08:26 | Tank 4 | 28.1 | 27.2 | 7.9 | 0.1 | 6.57 | 97.8 |   | YG |   |
| 2026-03-24 | 08:21 | Tank 4 | 27.9 | 28.1 | 7.89 | 0.11 | 6.56 | 97.8 |   | CP |   |
| 2026-03-25 | 08:46 | Tank 4 | 27.9 | 27.4 | 7.91 | 0.1 | 6.6 | 98 |   | CP |   |
| 2026-03-26 | 08:54 | Tank 4 | 28.1 | 28.3 | 7.92 | 0.08 | 6.56 | 97.6 |   | CP |   |
| 2026-03-27 | 08:16 | Tank 4 | 27.9 | 27.6 | 7.9 | 0.16 | 6.58 | 98.1 |   | CP | changed carbon |
| 2026-03-30 | 08:07 | Tank 4 | 28.2 | 27.7 | 7.88 | 0.08 | 6.49 | 97.8 |   | CP |   |
| 2026-03-31 | 08:41 | bath | 28.1 | 27.6 | 7.91 | 0.15 | 6.6 | 98.1 | 6.58 | YG | duplicate titrations, mean |
| 2026-04-01 | 08:12 | bath | 28.2 | 27.6 | 7.94 | 0.08 | 6.59 | 98.7 |   | CP |   |
| 2026-04-02 | 08:48 | bath | 28.1 | 27.7 | 8 | 0.16 | 6.6 | 99.2 | 6.65 | CP | duplicate titrations, mean |
| 2026-04-03 | 08:51 | Tank 4 | 28 | 28.1 | 7.87 | 0.18 | 6.49 | 97.5 |   | YG |   |
| 2026-04-06 | 08:06 | Tank 4 | 28 | 27.5 | 7.91 | 0.16 | 6.62 | 98.2 |   | CP | handheld probe cap replaced |
| 2026-04-07 | 08:46 | Tank 4 | 27.9 | 27.3 | 7.87 | 0.05 | 6.71 | 98.5 |   | YG |   |
| 2026-04-08 | 08:07 | Tank 4 | 27.9 | 27.9 | 7.78 | 0.1 | 6.62 | 98.9 |   | CP |   |
| 2026-04-09 | 08:53 | Tank 4 | 28 | 27.8 | 7.99 | 0.21 | 6.57 | 98.3 |   | YG |   |
| 2026-04-10 | 08:34 | Tank 4 | 28.3 | 27.3 | 7.9 | 0.14 | 6.59 | 97.9 |   | CP |   |
| 2026-04-12 | 08:25 | Tank 4 | 27.9 | 27.7 | 7.99 | 0.12 | 6.58 | 98.7 |   | YG |   |
| 2026-04-13 | 08:28 | Tank 4 | 28.2 | 27.2 | 7.87 | 0.12 | 6.63 | 98.1 |   | YG |   |
