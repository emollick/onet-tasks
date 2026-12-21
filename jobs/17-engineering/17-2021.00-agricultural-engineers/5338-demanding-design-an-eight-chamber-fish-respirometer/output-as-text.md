# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## june\_run\_sheet\_template.json

[Open the file](output/june_run_sheet_template.json) · JSON data, 2 KB

```
{
 "run": "june_run1",
 "settings_file": "rig_config_june.json",
 "optode_logs": [
  "june1_OT4-20731.csv",
  "june1_OT4-21188.csv"
 ],
 "controller_log": "june1_controller_log.csv",
 "fish_in": "2026-06-08 14:00:00",
 "fed": "2026-06-09 10:00:00",
 "fish_out": "2026-06-11 08:00:00",
 "salinity_ppt": null,
 "pressure_kpa": 101.325,
 "oxycalorific_kj_per_g": 13.6,
 "settling_h": 6,
 "min_settle_s": 0,
 "aux_column": "aux_in",
 "meters": {
  "OT4-20731": {
   "aux_channel": 1,
   "clock_checks": [
    {
     "meter_pc": "2026-06-08 12:20:00",
     "controller": "2026-06-08 12:20:00"
    }
   ]
  },
  "OT4-21188": {
   "aux_channel": 5,
   "clock_checks": [
    {
     "meter_pc": "2026-06-08 12:20:00",
     "controller": "2026-06-08 12:20:00"
    }
   ]
  }
 },
 "probe_checks": {
  "calibrated": "2026-06-08 11:40:00",
  "rechecked": "2026-06-11 10:15:00"
 },
 "chambers": {
  "1": {
   "fish_id": "",
   "treatment": "",
   "weight_g": null,
   "feed_g_dry": null,
   "feed_kj_per_g": null,
   "fed": "2026-06-09 10:00:00",
   "recheck_100_pct": null
  },
  "2": {
   "fish_id": "",
   "treatment": "",
   "weight_g": null,
   "feed_g_dry": null,
   "feed_kj_per_g": null,
   "fed": "2026-06-09 10:00:00",
   "recheck_100_pct": null
  },
  "3": {
   "fish_id": "",
   "treatment": "",
   "weight_g": null,
   "feed_g_dry": null,
   "feed_kj_per_g": null,
   "fed": "2026-06-09 10:00:00",
   "recheck_100_pct": null
  },
  "4": {
   "fish_id": "",
   "treatment": "",
   "weight_g": null,
   "feed_g_dry": null,
   "feed_kj_per_g": null,
   "fed": "2026-06-09 10:00:00",
   "recheck_100_pct": null
  },
  "5": {
   "fish_id": "",
   "treatment": "",
   "weight_g": null,
   "feed_g_dry": null,
   "feed_kj_per_g": null,
   "fed": "2026-06-09 10:05:00",
   "recheck_100_pct": null
  },
  "6": {
   "fish_id": "",
   "treatment": "",
   "weight_g": null,
   "feed_g_dry": null,
   "feed_kj_per_g": null,
   "fed": "2026-06-09 10:05:00",
   "recheck_100_pct": null
  },
  "7": {
   "fish_id": "",
   "treatment": "",
   "weight_g": null,
   "feed_g_dry": null,
   "feed_kj_per_g": null,
   "fed": "2026-06-09 10:05:00",
   "recheck_100_pct": null
  },
  "8": {
   "fish_id": "",
   "treatment": "",
   "weight_g": null,
   "feed_g_dry": null,
   "feed_kj_per_g": null,
   "fed": "2026-06-09 10:05:00",
   "recheck_100_pct": null
  }
 },
 "notes": "Fill every null. feed_kj_per_g is 19.6 for control, 19.4 for SB-40. treatment 'sham' switches on the handling correction; leave it out when fish eat in the chamber. Volumes come from the settings file."
}
```

## memo\_june\_respirometer.docx

[Open the file](output/memo_june_respirometer.docx) · Word document, 40 KB

**Memo**

**To:** Charlotte Parker, Keisha Carroll **From:** Ashley Ross **Date:** April 21, 2026  
**Copy:** Stephen Sandoval, Joan Marshall, Yuki George, Raymond Larson  
**Subject:** June respirometer: parts, settings, and changes to SBP-26-03 draft 3

**The eight-chamber rig can run your June trial, Charlotte, if draft 3 changes in the six places listed below.** The change that matters most is fish weight. Tank 4 is 41 to 121 g today, but at the present ration it will be about 64 to 189 g on June 5 and 76 to 223 g on June 26. No chamber on the quote can take that whole range. The one I picked takes fish of 75 to 120 g.

**Pilot 3’s SDA is about 12.5 % of the meal’s energy, not the 23 to 24 % in the quick look.** Pilot 3 also broke your 80 % oxygen floor in all three chambers with fish.

##### What to order on Wednesday, April 22

| **Part**                         | **Qty** | **Cost**    | **Note**                                                                                      |
|----------------------------------|---------|-------------|-----------------------------------------------------------------------------------------------|
| C-140 chamber, with feed port    | 8 + 8   | \$1,816     | Here May 13. Made to order, no returns                                                        |
| P-2 flush pump                   | 9       | \$486       | One spare. The P-1s we have give only 4.2 L/min through our hoses, not 8                      |
| R-6 recirculation pump           | 5       | \$230       | We have four; one spare. The R-3 is too weak to mix this chamber                              |
| OT-4 meter (OT4-21188)           | 1       | \$3,950     | Here May 6. Ask whether caps are included                                                     |
| Optode caps                      | 4       | \$256       | Fresh set for the old meter. Port 3 drifted 4 % in pilot 3. Rated 300 h; June needs about 280 |
| **Total before tax and freight** |         | **\$6,738** | Quote expires May 8                                                                           |

Joan: the quote has no hose, barbs, tees or standpipes. The pilot set covers four chambers, so we need four more, cut to the same lengths.

Why this chamber: the fish will have outgrown the C-115 by June. The C-190 would take heavier fish, but by my estimate our pump mixes it too slowly and readings would come out more than 10 % high.

##### How it will run

Every chamber repeats a 10-minute cycle: flush 210 s, wait 130 s, measure 260 s. Chambers 1–4 flush together and 5–8 flush five minutes later. That draws 10.0 A at most against Raymond’s 10.5 A. All eight flushing at once would draw 16 A and trip the breaker, so nobody should change one channel’s timing alone.

| **Your requirement**                      | **75 g fish** | **120 g fish** | **Limit**         |
|-------------------------------------------|---------------|----------------|-------------------|
| 4.1 Lowest oxygen, % air saturation       | 86            | 81             | 80 or more        |
| 4.2 Standard error of one resting reading | 4.9 %         | 3.3 %          | 5 % or less       |
| 4.3 Minutes between readings              | 10            | 10             | 10, or 12 at most |

Requirements 4.4 and 4.5 are met as written: all eight chambers hold fish, with one size and one set of timings.

##### What to change in draft 3

| **Section**                        | **Change it to**                                                                                                                                   | **Why**                                                                                                                                                                                                                                                                                                                    |
|------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2\. Fish drawn from the whole tank | “Fish come from the 33 that weighed 76.6 g or less on April 10, lightest kept for the last run. Each weighs 75 to 120 g on its loading Friday.”    | Bigger fish break the 80 % floor (it is reached at 131 g); smaller ones miss the 5 % error. The 33 leave **one spare**. Tags and runs are on the workbook’s Fish sheet. Weigh again in mid-May. If fewer than 33 are on course, cut the ration for the whole tank.                                                         |
| 3 and 5. Tube-feeding              | “Fish eat pellets dropped through the feed port while the flush runs. Uneaten pellets are counted and taken off the meal.”                         | Netting alone took the sham fish to 2.6 times resting and added about a quarter to the pilot SDA. June has no sham fish to correct for that. Test that they take SB-40 in May, on fish too big for the trial. If they refuse, talk to me first: with tubes the top weight drops to about 107 g and only about 20 fish fit. |
| 3\. Fish out Wednesday 16:00       | “Fish out Thursday 08:00. Lids back on and rig left running, uncleaned, until 09:45. Then probe check, then bleach everything, chambers included.” | Both fed fish were still about 10 % above resting at 30 hours. This gives 46. Please check your animal care approval covers the extra night.                                                                                                                                                                               |
| 3\. Coin toss                      | “Two fish on each feed in chambers 1–4 and two in 5–8, drawn by lot.”                                                                              | Each half shares a meter and a flush time. This keeps those from mixing with feed.                                                                                                                                                                                                                                         |
| 4.6 R² below 0.98                  | “A reading is dropped if its scatter is over 0.5 % air saturation or a quarter of its records are missing.”                                        | R² falls when a fish is calm. A resting reading that meets 4.2 can have an R² of 0.90, so this rule would drop nearly all of them.                                                                                                                                                                                         |
| 4.7 No correction for bacteria     | “Each chamber is measured empty before and after every run, and that oxygen use is taken off.”                                                     | It reached 15 to 17 % of resting in the fed chambers. The blank looked flat because pump heat hid it, and it stayed cleaner than chambers with fish.                                                                                                                                                                       |

##### What pilot 3 says about the three fish

|                                                  | **Ch 1, fed** | **Ch 2, sham** | **Ch 3, fed** |
|--------------------------------------------------|---------------|----------------|---------------|
| Weight, g                                        | 148.2         | 64.1           | 92.6          |
| Resting rate, mg O₂/h (per kg)                   | 21.0 (142)    | 10.9 (170)     | 14.2 (154)    |
| Peak after the meal, mg O₂/h, handling taken off | 53.6          | –              | 33.7          |
| SDA over 30 h, mg O₂ (range)                     | 398 (374–421) | –              | 253 (237–268) |
| SDA, % of meal energy (quick look)               | 12.5 (23.8)   | –              | 12.6 (22.7)   |
| Lowest oxygen, % (hours below 80 %)              | 55 (9.6)      | 78 (under 0.1) | 68 (2.7)      |

The quick look was high for three main reasons. The controller clock drifted to 134 s fast, so second-night readings ran into the next flush, failed R², and were filled in at an evening value. It used the oxygen content of fresh water (7.83 mg/L) where our salt water holds 6.70. It also left in the bacteria and the handling. The workbook shows each step.

##### How far to trust it

**Resting rates** are the firmest numbers: other ways of picking them move them by about 5 %. **SDA** is good to about 6 % on method, but it misses the end of the meal, perhaps another 23 to 32 mg (which would make it 13 to 14 %). The handling correction rests on one sham fish. Oxygen below 80 % may have held the peak and SDA down, and I can’t correct for that. Two fed fish tell us nothing about how much fish differ, so don’t size the trial from them. Charlotte, the oxygen breach may need reporting under your approval; that is your call.

**The June predictions** rest on three pilot fish and on two assumptions: Tank 4 keeps growing at 0.8 % a day, and the bigger chamber mixes in proportion to its volume. On a made-up June run with known answers, the data program gave resting rates within 2 % and SDA 0 to 7 % high. About 2 % of that is mixing, and it is the same for both feeds.

**Also assumed:** the bath stays at 97.5 % or better with eight fish in it; 13.6 kJ per gram of oxygen, as Yuki used; bacteria grew steadily between the two empty readings; each gram of fish takes up 1 mL.

##### Before June 8

- **Dry run, week of May 18.** Check that each flush fills the 5 L jug in about 44 s, that the supply reads 10.0 A, and that the trace is straight after the wait. Put each chamber’s filled volume in the settings file.

- **Stephen:** please wire the spare contacts on relays 1 and 5 to the two meters’ aux inputs. That marks each flush on the meter’s own clock and ends the drift problem.

- **Stephen:** if the controller stops, the flushes stop. A resting 120 g fish would go below 80 % in about 20 minutes. We need an alarm or someone on watch overnight.

## pilot3\_checks.txt

[Open the file](output/pilot3_checks.txt) · text, 1 KB

```
Clock, meter OT4-20731: 3 clock checks. Controller ahead by 38 s at the start, 134 s at the end.
Chamber 1: oxygen turns up within 5 s of t = -5 s on the corrected flush clock (199 flushes)
Chamber 2: oxygen turns up within 5 s of t = -5 s on the corrected flush clock (199 flushes)
Chamber 3: probe read 96.1 % in 100 % water afterwards; span corrected. Replace the cap.
Chamber 3: oxygen turns up within 5 s of t = -5 s on the corrected flush clock (199 flushes)
Chamber 1: 211 closed periods, 0 dropped
Chamber 2: 211 closed periods, 0 dropped
Chamber 3: 211 closed periods, 0 dropped
Chamber 4: 211 closed periods, 0 dropped
WARNING chamber 1: not back to resting when the fish came out; SDA is cut short
WARNING chamber 1: oxygen fell below 80 % in 124 of 200 closed periods, lowest 55 %
WARNING chamber 2: oxygen fell below 80 % in 4 of 200 closed periods, lowest 78 %
WARNING chamber 3: not back to resting when the fish came out; SDA is cut short
WARNING chamber 3: oxygen fell below 80 % in 51 of 200 closed periods, lowest 68 %
Handling, from sham fish in chamber 2: excess = 1.68 x resting at feeding, 1/e time 2.6 h
SDA if background exponential: ch1 399 mg, ch3 251 mg
SDA if resting = lowest tenth: ch1 404 mg, ch3 251 mg
SDA if resting = median: ch1 374 mg, ch3 242 mg
SDA if integrated to fish out: ch1 398 mg, ch3 253 mg
SDA if handling 25 % smaller: ch1 421 mg, ch3 268 mg
SDA if handling 25 % larger: ch1 376 mg, ch3 237 mg
```

## pilot3\_readings.csv

[Open the file](output/pilot3_readings.csv) · CSV table, 67 KB

| chamber | reading | mid\_time | fish\_in\_chamber | temp\_c | records | total\_mg\_h | background\_mg\_h | fish\_mg\_h | se\_mg\_h | scatter\_pct\_sat | r2 | lowest\_o2\_pct | dropped |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2026-03-31 12:40:12 | False | 28.1 | 113 | 0.065 | 0.294 |   | 0.136 | 0.174 | 0.002 | 98.6 |   |
| 1 | 2 | 2026-03-31 12:55:12 | False | 28.2 | 112 | 0.368 | 0.294 |   | 0.149 | 0.189 | 0.0526 | 98.7 |   |
| 1 | 3 | 2026-03-31 13:10:12 | False | 28.23 | 113 | 0.299 | 0.294 |   | 0.155 | 0.199 | 0.0325 | 98.6 |   |
| 1 | 4 | 2026-03-31 13:25:12 | False | 28.19 | 113 | 0.46 | 0.301 |   | 0.162 | 0.209 | 0.0674 | 98.6 |   |
| 1 | 5 | 2026-03-31 13:40:12 | False | 28.1 | 113 | 0.267 | 0.315 |   | 0.166 | 0.213 | 0.0228 | 98.6 |   |
| 1 | 6 | 2026-03-31 13:55:12 | False | 28.03 | 113 | 0.305 | 0.329 |   | 0.164 | 0.21 | 0.0304 | 98.6 |   |
| 1 | 7 | 2026-03-31 14:10:12 | True | 28.02 | 113 | 60.228 | 0.343 | 59.885 | 0.162 | 0.213 | 0.9992 | 63.1 |   |
| 1 | 8 | 2026-03-31 14:25:12 | True | 28.09 | 114 | 57.28 | 0.357 | 56.923 | 0.153 | 0.205 | 0.9992 | 60.9 |   |
| 1 | 9 | 2026-03-31 14:40:12 | True | 28.19 | 113 | 56.084 | 0.371 | 55.713 | 0.139 | 0.183 | 0.9993 | 61.9 |   |
| 1 | 10 | 2026-03-31 14:55:12 | True | 28.26 | 114 | 52.333 | 0.385 | 51.948 | 0.163 | 0.219 | 0.9989 | 63.8 |   |
| 1 | 11 | 2026-03-31 15:10:12 | True | 28.26 | 112 | 49.034 | 0.399 | 48.635 | 0.166 | 0.217 | 0.9987 | 65.8 |   |
| 1 | 12 | 2026-03-31 15:25:12 | True | 28.2 | 113 | 47.431 | 0.413 | 47.018 | 0.148 | 0.195 | 0.9989 | 67.2 |   |
| 1 | 13 | 2026-03-31 15:40:12 | True | 28.11 | 112 | 45.134 | 0.427 | 44.707 | 0.146 | 0.19 | 0.9989 | 68.5 |   |
| 1 | 14 | 2026-03-31 15:55:12 | True | 28.06 | 113 | 43.073 | 0.441 | 42.632 | 0.164 | 0.216 | 0.9984 | 70.2 |   |
| 1 | 15 | 2026-03-31 16:10:12 | True | 28.09 | 113 | 41.468 | 0.455 | 41.013 | 0.161 | 0.213 | 0.9983 | 71.3 |   |
| 1 | 16 | 2026-03-31 16:25:12 | True | 28.18 | 113 | 39.646 | 0.469 | 39.177 | 0.156 | 0.206 | 0.9983 | 72.3 |   |
| 1 | 17 | 2026-03-31 16:40:12 | True | 28.27 | 113 | 38.519 | 0.483 | 38.037 | 0.169 | 0.223 | 0.9979 | 73.3 |   |
| 1 | 18 | 2026-03-31 16:55:12 | True | 28.32 | 113 | 37.513 | 0.497 | 37.016 | 0.165 | 0.218 | 0.9979 | 73.5 |   |
| 1 | 19 | 2026-03-31 17:10:12 | True | 28.29 | 114 | 38.511 | 0.511 | 38.0 | 0.135 | 0.182 | 0.9986 | 73.7 |   |
| 1 | 20 | 2026-03-31 17:25:12 | True | 28.21 | 113 | 36.249 | 0.525 | 35.724 | 0.145 | 0.192 | 0.9982 | 74.5 |   |
| 1 | 21 | 2026-03-31 17:40:12 | True | 28.13 | 114 | 34.156 | 0.539 | 33.617 | 0.129 | 0.172 | 0.9984 | 76.3 |   |
| 1 | 22 | 2026-03-31 17:55:12 | True | 28.12 | 112 | 32.661 | 0.553 | 32.109 | 0.165 | 0.215 | 0.9972 | 76.9 |   |
| 1 | 23 | 2026-03-31 18:10:12 | True | 28.17 | 113 | 31.556 | 0.567 | 30.989 | 0.161 | 0.213 | 0.9971 | 78.0 |   |
| 1 | 24 | 2026-03-31 18:25:12 | True | 28.27 | 112 | 31.145 | 0.581 | 30.564 | 0.147 | 0.192 | 0.9976 | 78.3 |   |
| 1 | 25 | 2026-03-31 18:40:12 | True | 28.35 | 113 | 30.564 | 0.595 | 29.969 | 0.158 | 0.209 | 0.997 | 78.4 |   |
| 1 | 26 | 2026-03-31 18:55:12 | True | 28.36 | 113 | 30.587 | 0.609 | 29.978 | 0.141 | 0.186 | 0.9977 | 78.6 |   |
| 1 | 27 | 2026-03-31 19:10:12 | True | 28.31 | 113 | 34.218 | 0.623 | 33.595 | 0.139 | 0.184 | 0.9982 | 77.1 |   |
| 1 | 28 | 2026-03-31 19:25:12 | True | 28.22 | 113 | 33.494 | 0.637 | 32.857 | 0.162 | 0.214 | 0.9974 | 76.4 |   |
| 1 | 29 | 2026-03-31 19:40:12 | True | 28.16 | 113 | 29.702 | 0.651 | 29.051 | 0.14 | 0.185 | 0.9975 | 78.7 |   |
| 1 | 30 | 2026-03-31 19:55:12 | True | 28.17 | 114 | 29.966 | 0.665 | 29.301 | 0.135 | 0.181 | 0.9977 | 79.0 |   |
| 1 | 31 | 2026-03-31 20:10:12 | True | 28.24 | 113 | 29.956 | 0.679 | 29.277 | 0.148 | 0.196 | 0.9973 | 79.3 |   |
| 1 | 32 | 2026-03-31 20:25:12 | True | 28.34 | 114 | 29.692 | 0.693 | 28.999 | 0.164 | 0.22 | 0.9966 | 78.1 |   |
| 1 | 33 | 2026-03-31 20:40:12 | True | 28.4 | 112 | 26.366 | 0.707 | 25.659 | 0.156 | 0.203 | 0.9962 | 80.8 |   |
| 1 | 34 | 2026-03-31 20:55:12 | True | 28.38 | 113 | 26.044 | 0.721 | 25.323 | 0.168 | 0.223 | 0.9954 | 81.4 |   |
| 1 | 35 | 2026-03-31 21:10:12 | True | 28.3 | 112 | 28.012 | 0.735 | 27.277 | 0.181 | 0.237 | 0.9954 | 80.4 |   |
| 1 | 36 | 2026-03-31 21:25:12 | True | 28.21 | 113 | 30.507 | 0.749 | 29.757 | 0.163 | 0.216 | 0.9968 | 78.3 |   |
| 1 | 37 | 2026-03-31 21:40:12 | True | 28.18 | 113 | 26.303 | 0.763 | 25.54 | 0.163 | 0.215 | 0.9958 | 81.4 |   |
| 1 | 38 | 2026-03-31 21:55:12 | True | 28.21 | 113 | 26.573 | 0.777 | 25.796 | 0.147 | 0.194 | 0.9966 | 81.0 |   |
| 1 | 39 | 2026-03-31 22:10:12 | True | 28.3 | 113 | 24.716 | 0.791 | 23.925 | 0.139 | 0.183 | 0.9965 | 82.2 |   |
| 1 | 40 | 2026-03-31 22:25:12 | True | 28.39 | 113 | 24.06 | 0.805 | 23.255 | 0.159 | 0.211 | 0.9951 | 82.6 |   |
| 1 | 41 | 2026-03-31 22:40:12 | True | 28.41 | 114 | 23.939 | 0.819 | 23.12 | 0.137 | 0.184 | 0.9963 | 82.6 |   |
| 1 | 42 | 2026-03-31 22:55:12 | True | 28.36 | 113 | 23.842 | 0.833 | 23.009 | 0.142 | 0.188 | 0.9961 | 82.8 |   |
| 1 | 43 | 2026-03-31 23:10:12 | True | 28.27 | 114 | 25.064 | 0.847 | 24.217 | 0.159 | 0.213 | 0.9955 | 82.2 |   |
| 1 | 44 | 2026-03-31 23:25:12 | True | 28.19 | 112 | 24.24 | 0.861 | 23.379 | 0.151 | 0.197 | 0.9958 | 82.3 |   |
| 1 | 45 | 2026-03-31 23:40:12 | True | 28.18 | 113 | 23.508 | 0.875 | 22.633 | 0.149 | 0.197 | 0.9955 | 82.5 |   |
| 1 | 46 | 2026-03-31 23:55:12 | True | 28.24 | 112 | 23.56 | 0.889 | 22.671 | 0.155 | 0.202 | 0.9953 | 82.9 |   |
| 1 | 47 | 2026-04-01 00:10:12 | True | 28.33 | 113 | 23.284 | 0.903 | 22.381 | 0.139 | 0.184 | 0.996 | 82.9 |   |
| 1 | 48 | 2026-04-01 00:25:12 | True | 28.39 | 113 | 23.401 | 0.917 | 22.484 | 0.128 | 0.17 | 0.9967 | 83.0 |   |
| 1 | 49 | 2026-04-01 00:40:12 | True | 28.39 | 113 | 23.588 | 0.931 | 22.657 | 0.159 | 0.211 | 0.995 | 82.8 |   |
| 1 | 50 | 2026-04-01 00:55:12 | True | 28.31 | 113 | 27.27 | 0.945 | 26.325 | 0.16 | 0.212 | 0.9962 | 81.1 |   |
| 1 | 51 | 2026-04-01 01:10:12 | True | 28.22 | 113 | 23.422 | 0.959 | 22.463 | 0.143 | 0.189 | 0.9959 | 82.5 |   |
| 1 | 52 | 2026-04-01 01:25:12 | True | 28.16 | 114 | 22.907 | 0.973 | 21.934 | 0.143 | 0.191 | 0.9957 | 83.0 |   |
| 1 | 53 | 2026-04-01 01:40:12 | True | 28.17 | 113 | 23.675 | 0.987 | 22.688 | 0.142 | 0.188 | 0.996 | 82.9 |   |
| 1 | 54 | 2026-04-01 01:55:12 | True | 28.25 | 114 | 23.017 | 1.001 | 22.016 | 0.135 | 0.18 | 0.9962 | 82.9 |   |
| 1 | 55 | 2026-04-01 02:10:12 | True | 28.33 | 112 | 22.24 | 1.015 | 21.224 | 0.139 | 0.182 | 0.9957 | 83.6 |   |
| 1 | 56 | 2026-04-01 02:25:12 | True | 28.37 | 113 | 22.521 | 1.029 | 21.492 | 0.152 | 0.202 | 0.9949 | 83.2 |   |
| 1 | 57 | 2026-04-01 02:40:12 | True | 28.33 | 112 | 22.44 | 1.043 | 21.397 | 0.152 | 0.199 | 0.995 | 83.2 |   |
| 1 | 58 | 2026-04-01 02:55:12 | True | 28.23 | 113 | 22.064 | 1.057 | 21.006 | 0.159 | 0.211 | 0.9942 | 83.5 |   |
| 1 | 59 | 2026-04-01 03:10:12 | True | 28.14 | 113 | 21.888 | 1.071 | 20.817 | 0.159 | 0.21 | 0.9941 | 83.7 |   |

… (785 more rows in the original file)

## pilot3\_results.csv

[Open the file](output/pilot3_results.csv) · CSV table, 1 KB

| run | chamber | fish\_id | treatment | weight\_g | feed\_g\_dry | meal\_kj | resting\_mg\_h | resting\_mg\_kg\_h | peak\_mg\_h | peak\_mg\_kg\_h | peak\_x\_resting | peak\_h\_after\_feeding | peak\_before\_handling\_taken\_off\_mg\_h | sda\_mg\_o2 | sda\_low\_mg\_o2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pilot3 | 1 | T2-ch1 | control feed | 148.2 | 2.22 | 43.51 | 21.0 | 142.0 | 53.6 | 362.0 | 2.55 | 3.7 | 62.8 | 398.0 | 374.0 |
| pilot3 | 2 | T2-ch2 | sham | 64.1 | 0.0 |   | 10.9 | 170.0 | 26.4 | 412.0 | 2.43 | 0.4 | 26.4 |   |   |
| pilot3 | 3 | T2-ch3 | control feed | 92.6 | 1.39 | 27.24 | 14.2 | 154.0 | 33.7 | 364.0 | 2.37 | 4.2 | 41.2 | 253.0 | 237.0 |

… (more columns in the original file)

## pilot3\_run\_sheet.json

[Open the file](output/pilot3_run_sheet.json) · JSON data, 2 KB

```
{
  "run": "pilot3",
  "settings_file": "../inputs/rig_config_pilot.json",
  "optode_logs": ["../inputs/pilot3_optode_log.csv"],
  "controller_log": "../inputs/pilot3_controller_log.csv",
  "fish_in": "2026-03-31 14:00:00",
  "fed": "2026-04-01 10:00:00",
  "fish_out": "2026-04-02 16:00:00",
  "salinity_ppt": 27.65,
  "pressure_kpa": 101.325,
  "oxycalorific_kj_per_g": 13.6,
  "settling_h": 6,
  "min_settle_s": 150,
  "clock_checks": [
    {"meter_pc": "2026-03-31 12:20:00", "controller": "2026-03-31 12:20:38"},
    {"meter_pc": "2026-04-01 09:48:00", "controller": "2026-04-01 09:49:17"},
    {"meter_pc": "2026-04-02 17:20:00", "controller": "2026-04-02 17:22:14"}
  ],
  "probe_checks": {"calibrated": "2026-03-31 11:40:00", "rechecked": "2026-04-02 17:45:00"},
  "chambers": {
    "1": {"fish_id": "T2-ch1", "treatment": "control feed", "weight_g": 148.2, "feed_g_dry": 2.22, "feed_kj_per_g": 19.6, "water_volume_l": 5.60, "recheck_100_pct": 99.6},
    "2": {"fish_id": "T2-ch2", "treatment": "sham", "weight_g": 64.1, "feed_g_dry": 0, "feed_kj_per_g": 0, "water_volume_l": 5.63, "recheck_100_pct": 100.2},
    "3": {"fish_id": "T2-ch3", "treatment": "control feed", "weight_g": 92.6, "feed_g_dry": 1.39, "feed_kj_per_g": 19.6, "water_volume_l": 5.61, "recheck_100_pct": 96.1},
    "4": {"fish_id": "", "treatment": "blank", "weight_g": 0, "water_volume_l": 5.60, "recheck_100_pct": 100.1}
  },
  "notes": "Volumes are Yuki's filled volumes plus the 0.36 L loop. The pilot settings file says 5.25 for all four and leaves the loop out. min_settle_s is longer than the pilot's 60 s wait because the trace is still bending for about two minutes after the flush stops."
}
```

## respirometer.py

[Open the file](output/respirometer.py) · Python code, 23 KB

```
#!/usr/bin/env python3
"""
respirometer.py - raw respirometer logs to oxygen use, resting rate, peak and SDA.

    python respirometer.py RUN_SHEET.json [--out FOLDER] [--plot]

Everything about a run (which logs, which settings file, fish weights, meals,
clock checks, probe checks) is in the run sheet; nothing about a run is coded
here, so every fish is worked up the same way. pilot3_run_sheet.json is a
filled-in example, june_run_sheet_template.json is the blank for June.

Writes  <run>_results.csv    one row per fish
        <run>_readings.csv   one row per chamber per closed period
        <run>_checks.txt     what was corrected, what was thrown out, warnings
        <run>_traces.png     with --plot

Method, in order
 1  Meter time is the master clock. Controller times are moved onto it from the
    aux-input flush marks if the meter recorded them, otherwise from the clock
    checks on the run sheet.
 2  Probe span is corrected from 100 % at calibration to the reading in
    air-bubbled water after the run, in a straight line through time.
 3  % air saturation -> mg/L, record by record, with that record's temperature
    and the run's salinity (Benson & Krause, as in APHA 4500-O).
 4  One straight line per closed period, from `settle` seconds after FLUSH_OFF
    to 5 s before the next FLUSH_ON.
    Rate = -slope x (chamber + loop water - fish).
 5  Background = the same thing measured in the same chamber with no fish, before
    and after the run, joined by a straight line through time.
 6  Resting rate = 20th percentile of the readings between settling in and feeding.
 7  Handling: if a sham fish was run, an exponential is fitted to its excess after
    handling and taken off the other fish in proportion to resting rate.
 8  Peak = highest mean of 3 readings in a row. SDA = area above resting from
    feeding until the 5-reading mean is back within 5 % of resting, or fish out.
 9  Readings are dropped for missing records or scatter about the line.
    R2 is reported and never used: it falls with the slope, so an R2 limit
    throws away calm, small fish first.
"""
import argparse, json, re, sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import curve_fit

GUARD_S = 5             # stop this long before the next flush
MIN_FRACTION = 0.75     # of the records a reading should have
MAX_RESID_PCT = 0.50    # % air sat scatter about the line; the probe's own noise is 0.2
REST_QUANTILE = 0.20
PEAK_N, END_N, END_TOL = 3, 5, 0.05


def do_saturation(temp_c, sal, kpa=101.325):
    """mg/L at 100 % air saturation."""
    t = np.asarray(temp_c, float) + 273.15
    ln_c = (-139.34411 + 1.575701e5/t - 6.642308e7/t**2 + 1.243800e10/t**3 - 8.621949e11/t**4
            - sal*(1.7674e-2 - 10.754/t + 2140.7/t**2))
    p = kpa/101.325
    pwv = np.exp(11.8571 - 3840.70/t - 216961/t**2)
    return np.exp(ln_c)*p*(1 - pwv/p)/(1 - pwv)


def expand(ch):
    """'1-4' -> [1,2,3,4];  '5' -> [5];  '1,3' -> [1,3]"""
    out = []
    for part in re.split(r'[;, ]+', str(ch).strip()):
        m = re.fullmatch(r'(\d+)-(\d+)', part)
        if m:
            out += range(int(m[1]), int(m[2]) + 1)
        elif re.fullmatch(r'\d+(\.0)?', part):
            out.append(int(float(part)))
    return out


def read_optode(path):
    serial = None
    with open(path) as f:
        for line in f:
            if not line.startswith('#'):
                break
            m = re.search(r's/n\s+(\S+)', line)
            serial = m[1] if m else serial
    d = pd.read_csv(path, comment='#', na_values=['---', ''])
    d['t'] = pd.to_datetime(d['date'] + ' ' + d['time'])
    return serial, d.sort_values('t').drop_duplicates('t').reset_index(drop=True)


def read_controller(path):
    c = pd.read_csv(path, dtype=str, keep_default_na=False)
    c['t'] = pd.to_datetime(c['date'] + ' ' + c['time'])
    return c


def sec(t, t0):
    return (pd.Timestamp(t) - t0).total_seconds()


class Run:
    def __init__(self, sheet_path):
        self.dir = Path(sheet_path).resolve().parent
        self.s = json.load(open(sheet_path))
        self.notes = []
        blank = [k for k in ('salinity_ppt', 'fish_in', 'fed', 'fish_out') if not self.s.get(k)]
        blank += [f'chamber {c}: {k}' for c, v in self.s['chambers'].items() for k in ('weight_g', 'feed_g_dry') if k in v and v[k] is None]
        if blank:
            sys.exit('Run sheet not filled in: ' + ', '.join(blank) + '\n(an empty chamber has weight_g 0)')
        self.settings = json.load(open(self.path(self.s['settings_file'])))
        self.ctl = read_controller(self.path(self.s['controller_log']))
        self.meters = {}
        for f in self.s['optode_logs']:
            serial, d = read_optode(self.path(f))
            if serial in self.meters:
                sys.exit(f'two logs from meter {serial}; join them first')
            self.meters[serial] = d
        self.t0 = min(d.t.iloc[0] for d in self.meters.values())
        for d in self.meters.values():
            d['s'] = (d.t - self.t0).dt.total_seconds()
        self.chan = {c['id']: c for c in self.settings['channels']}
        self.info = {int(k): v for k, v in self.s['chambers'].items()}

    def path(self, p):
        p = Path(p)
        return p if p.is_absolute() else self.dir/p

    def say(self, *a):
        self.notes.append(' '.join(str(x) for x in a))

    def when(self, what, ch=None):
        """'fish_in', 'fed' or 'fish_out' in seconds; a chamber's own entry beats the run's"""
        return sec(self.info.get(ch, {}).get(what) or self.s[what], self.t0)

    # ---- clock ------------------------------------------------------------
    def offset_fn(self, serial):
        """controller minus meter clock, seconds, as a function of controller time"""
        m = self.s.get('meters', {}).get(serial, {})
        chk = m.get('clock_checks') or self.s.get('clock_checks') or []
        pts = [(sec(c['controller'], self.t0), sec(c['controller'], self.t0) - sec(c['meter_pc'], self.t0)) for c in chk]
        if not pts:
            sys.exit(f'no clock check for meter {serial}: need at least one on the run sheet')
        source = f'{len(pts)} clock checks'
        d, aux_ch = self.meters[serial], m.get('aux_channel')
        col = self.s.get('aux_column', 'aux_in')
        if aux_ch and col in d:
            on = pd.to_numeric(d[col], errors='coerce').fillna(0).values > 0.5
            edges = d.s.values[1:][on[1:] & ~on[:-1]]
            ev = np.array([sec(t, self.t0) for t, c, e in zip(self.ctl.t, self.ctl.channel, self.ctl.event)
                           if e == 'FLUSH_ON' and aux_ch in expand(c)])
            base, got = np.array(sorted(pts)), []
            for x in ev:
                off = got[-1][1] if got else np.interp(x, base[:, 0], base[:, 1])
                if len(edges):
                    j = np.argmin(abs(edges - (x - off)))
                    if abs(edges[j] - (x - off)) < 60:
                        got.append((x, x - edges[j]))
            if len(got) >= 3:
                pts, source = got, f'{len(got)} aux flush marks (channel {aux_ch})'
            else:
                self.say(f'WARNING meter {serial}: aux column present but flush marks not matched, used clock checks')
        p = np.array(sorted(pts), float)
        if len(p) == 1:
            self.say(f'WARNING meter {serial}: one clock check only, drift cannot be removed')
            fn = lambda x: np.full_like(np.asarray(x, float), p[0, 1])
        else:
            k = np.polyfit(p[:, 0], p[:, 1], 1) if source.startswith(f'{len(p)} aux') else None
            lo = (p[1, 1]-p[0, 1])/(p[1, 0]-p[0, 0]); hi = (p[-1, 1]-p[-2, 1])/(p[-1, 0]-p[-2, 0])
            def fn(x):
                x = np.asarray(x, float)
                if k is not None:                       # 5 s record step: smooth with a line
                    return np.polyval(k, x)
                y = np.interp(x, p[:, 0], p[:, 1])
                y = np.where(x < p[0, 0], p[0, 1] + lo*(x-p[0, 0]), y)
                return np.where(x > p[-1, 0], p[-1, 1] + hi*(x-p[-1, 0]), y)
        self.say(f'Clock, meter {serial}: {source}. Controller ahead by {fn(p[0,0]):.0f} s at the start, {fn(p[-1,0]):.0f} s at the end.')
        return fn

    # ---- one chamber ------------------------------------------------------
    def series(self, ch):
        c, info = self.chan[ch], self.info[ch]
        d, port = self.meters[c['meter']], c['port']
        pct, temp = d[f'o2_ch{port}_pct'].values.astype(float), d[f'temp_ch{port}_C'].values.astype(float)
        cal = self.s['probe_checks']
        t1 = sec(cal['calibrated'], self.t0); t2 = sec(cal['rechecked'], self.t0)
        after = info.get('recheck_100_pct')
        if not after:
            self.say(f'WARNING chamber {ch}: no 100 % check after the run, span drift not corrected'); after = 100.0
        span = 1 + (after/100 - 1)*np.clip((d.s.values - t1)/(t2 - t1), 0, 1)
        if abs(after - 100) > 2:
            self.say(f'Chamber {ch}: probe read {after} % in 100 % water afterwards; span corrected. Replace the cap.')
        pct = pct/span
        return d.s.values, pct, temp, pct/100*do_saturation(temp, self.s['salinity_ppt'], self.s.get('pressure_kpa', 101.325))

    def readings(self):
        offs = {m: self.offset_fn(m) for m in self.meters}
        rows = []
        for ch, info in self.info.items():
            c = self.chan[ch]
            s, pct, temp, mgl = self.series(ch)
            ev = [(sec(t, self.t0), e) for t, q, e in zip(self.ctl.t, self.ctl.channel, self.ctl.event)
                  if e in ('FLUSH_ON', 'FLUSH_OFF') and ch in expand(q)]
            x = np.array([e[0] for e in ev]); x = x - offs[c['meter']](x)
            ev = list(zip(x, [e[1] for e in ev]))
            vol0 = info.get('water_volume_l', c['water_volume_l'])
            kg = (info.get('weight_g') or 0)/1000
            tin, tout = (self.when('fish_in', ch), self.when('fish_out', ch)) if kg else (None, None)
            settle = max(c['wait_s'], self.s.get('min_settle_s', 0))
            step = np.median(np.diff(s))
            k = 0
            for (a, ea), (b, eb) in zip(ev, ev[1:]):
                if ea != 'FLUSH_OFF' or eb != 'FLUSH_ON':
                    continue
                k += 1
                lo, hi = a + settle, b - GUARD_S
                fish = bool(kg) and lo >= tin and hi <= tout + 60
                cut = bool(kg) and not fish and (lo < tin < hi or lo < tout < hi)
                m = (s >= lo) & (s <= hi) & np.isfinite(mgl)
                n, want = int(m.sum()), (hi - lo)/step
                row = dict(chamber=ch, reading=k, mid_s=(lo+hi)/2, fish=fish, n=n)
                why = ''
                if want < 10 or n < max(10, MIN_FRACTION*want):
                    why = 'too few records'
                elif cut:
                    why = 'fish moved in or out'
                if n >= 10:
                    h = s[m]/3600
                    X = np.vstack([np.ones(n), h - h.mean()]).T
                    y = mgl[m]
                    b_, *_ = np.linalg.lstsq(X, y, rcond=None)
                    r = y - X @ b_
                    sd = np.sqrt((r @ r)/(n - 2))
                    vol = vol0 - (kg if fish else 0)           # fish taken as 1 kg/L
                    cs = do_saturation(temp[m].mean(), self.s['salinity_ppt'])
                    sd_pct = 100*sd/cs
                    if not why and sd_pct > MAX_RESID_PCT:
                        why = 'scatter about the line'
                    inwin = (s >= a) & (s <= b)
                    row.update(temp_c=temp[m].mean(), o2_low_pct=pd.Series(pct[inwin]).rolling(3, center=True).mean().min(),
                               rate=-b_[1]*vol, se=sd/np.sqrt(((h-h.mean())**2).sum())*vol, scatter_pct=sd_pct,
                               r2=1 - (r @ r)/((y-y.mean())**2).sum())
                row['dropped'] = why
                rows.append(row)
            # oxygen should turn upward where the corrected clock says the flush starts
            rel, val = [], []
            for q, e in ev:
                m = (s > q - 90) & (s < q + 90) & np.isfinite(pct)
                if e == 'FLUSH_ON' and kg and tin + 600 < q < tout - 600 and m.sum() > 25:
                    rel.append(np.round((s[m] - q)/step)*step); val.append(pct[m] - pct[m].mean())
            if rel:
                mean = pd.Series(np.concatenate(val)).groupby(np.concatenate(rel)).mean()
                turn = float(mean.idxmin())
                self.say(f'Chamber {ch}: oxygen turns up within {step:.0f} s of t = {turn:+.0f} s on the corrected flush clock ({len(rel)} flushes)')
                if abs(turn) > 15:
                    self.say(f'WARNING chamber {ch}: flush marks and oxygen trace do not line up; check the clock')
        self.r = pd.DataFrame(rows)
        self.r['mid_time'] = self.t0 + pd.to_timedelta(self.r.mid_s.round(), unit='s')
        for ch, g in self.r.groupby('chamber'):
            b = g[g.dropped != '']
            self.say(f'Chamber {ch}: {len(g)} closed periods, {len(b)} dropped'
                     + (': ' + ', '.join(f'{v} {k}' for k, v in b.dropped.value_counts().items()) if len(b) else ''))

    # ---- background -------------------------------------------------------
    def background(self, shape='linear'):
        """mg/h in each chamber with no fish, at each reading's time"""
        out = pd.Series(np.nan, index=self.r.index)
        self.bg = {}
        for ch, g in self.r.groupby('chamber'):
            if not self.info[ch].get('weight_g'):
                continue
            e = g[(~g.fish) & (g.dropped == '')]
            tin, tout = self.when('fish_in', ch), self.when('fish_out', ch)
            pre, post = e[e.mid_s < tin], e[e.mid_s > tout]
            if len(pre) < 3 or len(post) < 3:
                self.say(f'WARNING chamber {ch}: {len(pre)} empty readings before and {len(post)} after; background is weak')
            if len(pre) == 0 and len(post) == 0:
                out[g.index] = 0; self.bg[ch] = (np.nan, np.nan); continue
            b1 = pre.rate.mean() if len(pre) else np.nan
            b2 = post.rate.mean() if len(post) else np.nan
            self.bg[ch] = (b1, b2)
            b1, b2 = (b2 if np.isnan(b1) else b1), (b1 if np.isnan(b2) else b2)
            t1 = pre.mid_s.mean() if len(pre) else tin
            t2 = post.mid_s.mean() if len(post) else tout
            f = np.clip((g.mid_s - t1)/(t2 - t1), 0, 1)
            if shape == 'exponential' and b1 > 0 and b2 > 0:
                out[g.index] = b1*(b2/b1)**f
            elif shape == 'none':
                out[g.index] = 0
            else:
                out[g.index] = b1 + (b2 - b1)*f
        return out

    # ---- fish -------------------------------------------------------------
    def rest(self, ch, g, how='q20'):
        w0 = self.when('fish_in', ch) + 3600*self.s.get('settling_h', 6)
        v = g[(g.mid_s > w0) & (g.mid_s < self.when('fed', ch))].net.values
        if how == 'low10':                                   # mean of the lowest tenth
            return np.sort(v)[:max(3, int(round(0.1*len(v))))].mean()
        if how == 'median':
            return np.median(v)
        return np.quantile(v, REST_QUANTILE)

    def work_up(self, bg='linear', rest='q20', handling=True, hand_scale=1.0, to_end=False):
        r = self.r.copy()
        r['bg'] = self.background(bg)
        r['net'] = r.rate - r.bg
        good = r[r.fish & (r.dropped == '')]
        fish = {ch: g for ch, g in good.groupby('chamber')}
        rmr = {ch: self.rest(ch, g, rest) for ch, g in fish.items()}
        sham = next((ch for ch in fish if self.info[ch].get('treatment') == 'sham'), None)
        A = tau = 0.0
        if sham:
            g = fish[sham]; fed = self.when('fed', sham); g = g[g.mid_s > fed]
            x, y = (g.mid_s.values - fed)/3600, g.net.values/rmr[sham] - 1
            # soft_l1: brief bursts of activity should not steer the decay
            (A, tau), _ = curve_fit(lambda t, a, k: a*np.exp(-t/k), x, y, p0=(1.5, 2), loss='soft_l1', f_scale=0.05, method='trf')
        self.hand = (sham, A, tau)
        out = {}
        for ch, g in fish.items():
            fed, tout = self.when('fed', ch), self.when('fish_out', ch)
            g = g[g.mid_s > fed]
            h = (g.mid_s.values - fed)/3600
            take = A*np.exp(-h/tau)*rmr[ch]*hand_scale if (sham and handling and ch != sham) else np.zeros(len(h))
            net = g.net.values - take
            ser = pd.Series(net)
            pk = ser.rolling(PEAK_N, center=True).mean()
            gross = pd.Series(g.net.values).rolling(PEAK_N, center=True).mean()
            i = int(pk.idxmax())
            near = ser.rolling(END_N, center=True).mean()
            back = [j for j in range(i, len(h)) if near[j] <= rmr[ch]*(1+END_TOL)]
            done = bool(back) and not to_end
            j = back[0] if done else len(h) - 1
            hh = np.r_[0, h[:j+1]]; ex = np.r_[net[0], net[:j+1]] - rmr[ch]
            if not done:
                hh = np.r_[hh, (tout-fed)/3600]; ex = np.r_[ex, ex[-1]]
            tail = 0.0
            if not done:                       # what was still to come, if the decline carried on as it was going
                late = h > h[-1] - 12
                try:
                    (a0, k0), _ = curve_fit(lambda x, a, k: a*np.exp(-(x-hh[-1])/k), h[late], net[late]-rmr[ch],
                                            p0=(0.1*rmr[ch], 8), loss='soft_l1', f_scale=0.05*rmr[ch], method='trf', bounds=([0, 1], [np.inf, 48]))
                    tail = a0*k0
                except RuntimeError:
                    tail = np.nan
            out[ch] = dict(rest=rmr[ch], peak=pk[i], peak_h=h[i], peak_gross=gross.max(), peak_single=g.net.max(),
                           sda=float(np.trapezoid(ex, hh)), sda_h=hh[-1], done=done, tail=float(tail))
        self.work = r
        return out

    def results(self):
        base = self.work_up()
        keep = self.work.copy(); hand = self.hand; rows = []
        variants = {'background exponential': dict(bg='exponential'), 'resting = lowest tenth': dict(rest='low10'),
                    'resting = median': dict(rest='median'), 'integrated to fish out': dict(to_end=True)}
        if hand[0]:
            variants |= {'handling 25 % smaller': dict(hand_scale=.75), 'handling 25 % larger': dict(hand_scale=1.25)}
        alt = {k: self.work_up(**v) for k, v in variants.items()}
        raw = self.work_up(handling=False)
        self.work, self.hand = keep, hand
        self.alt, self.raw, self.base = alt, raw, base
        ox = self.s.get('oxycalorific_kj_per_g', 13.6)
        for ch, b in base.items():
            i = self.info[ch]; kg = i['weight_g']/1000
            kj = (i.get('feed_g_dry') or 0)*(i.get('feed_kj_per_g') or 0)
            g = keep[(keep.chamber == ch) & keep.fish]
            pre, post = self.bg[ch]; tail = b['tail']
            row = dict(run=self.s['run'], chamber=ch, fish_id=i.get('fish_id', ''), treatment=i.get('treatment', ''),
                       weight_g=i['weight_g'], feed_g_dry=i.get('feed_g_dry'), meal_kj=round(kj, 2) if kj else None,
                       resting_mg_h=round(b['rest'], 1), resting_mg_kg_h=round(b['rest']/kg, 0),
                       peak_mg_h=round(b['peak'], 1), peak_mg_kg_h=round(b['peak']/kg, 0), peak_x_resting=round(b['peak']/b['rest'], 2),
                       peak_h_after_feeding=round(b['peak_h'], 1), peak_before_handling_taken_off_mg_h=round(b['peak_gross'], 1))
            if kj:
                v = [a[ch]['sda'] for a in alt.values()] + [b['sda']]
                row.update(sda_mg_o2=round(b['sda']), sda_low_mg_o2=round(min(v)), sda_high_mg_o2=round(max(v)),
                           sda_pct_of_meal_energy=round(b['sda']*ox/1000/kj*100, 1),
                           sda_pct_low=round(min(v)*ox/1000/kj*100, 1), sda_pct_high=round(max(v)*ox/1000/kj*100, 1),

… (the rest is in the original file)
```

## respirometer\_design.xlsx

[Open the file](output/respirometer_design.xlsx) · Excel workbook, 65 KB

**Sheet: Design**

| Eight-chamber respirometer: design |   |   |   |   |
|---|---|---|---|---|
| Yellow cells can be changed. Everything else recalculates. |   |   |   |   |
| Choose |   |   |   |   |
| Chamber | C-140 | C-90, C-115, C-140 or C-190 |   |   |
| Flush pump | P-2 | P-1, P-2 or P-3 |   |   |
| Recirculation pump | R-6 | R-6 or R-3 |   |   |
| Flush, s | 210 |   |   |   |
| Wait, s | 130 |   |   |   |
| Measure, s | 260 |   |   |   |
| Groups taking turns to flush | 2 | 2 = chambers 1-4, then 5-8, half a cycle apart |   |   |
| Feeding | in chamber | "in chamber" = pellets through the port. "tube" = netted out and tube-fed |   |   |
| Fish weight to try, g | 100 | Any weight on the loading day |   |   |
| Result | Your fish | Lightest allowed | Heaviest allowed | Must be |
| Fish weight, g | 100 | 75 | 120 |   |
| Lowest oxygen, % air saturation | 83.2399 | 85.9785 | 81.1403 | At least 80 % (protocol 4.1) |
| Standard error of one resting reading, % | 3.8557 | 4.8562 | 3.3291 | No more than 5 % (4.2) |
| Reading is high by, because of slow mixing, % | 1.6905 | 1.7185 | 1.6684 | No more than 2 % (my limit) |
| Minutes between readings | 10 | 10 | 10 | 10 wanted, 12 at most (4.3) |
| Most current at any moment, A | 10 | 10 | 10 | No more than 10.5 A (Raymond, 10 April) |
| Resting oxygen use, mg/h | 15.3111 | 12.204 | 17.6779 | From pilot 3, scaled for weight |
| Highest oxygen use planned for, mg/h | 48.5207 | 39.3239 | 55.5267 | Including bacteria in the chamber |
| Old water left after a flush, % | 0.0241 | 0.0244 | 0.0238 | Pilot 3 left about 10 % |
| R² of a perfect resting reading | 0.9321 | 0.8964 | 0.9485 | Below 0.98 even when nothing is wrong: see note |
| Verdict | OK | OK | OK |   |
| Weight the design can take, g |   |   |   |   |
| Lightest fish that still reads to the SE limit | 72.274 |   |   |   |
| Heaviest fish that stays above the floor, fed in the chamber | 131.124 |   |   |   |
| Heaviest fish that stays above the floor, tube-fed | 117.194 |   |   |   |
| Limits used for June (lightest, heaviest) | 75 | 120 |   | Inside the calculated range so one hungry fish does not break the floor |
| Notes |   |   |   |   |
| Order of working: Inputs, Parts, Flushing, Working, 12 V load. Options compares what else was possible. Fish counts who fits. Pilot 3 checks the model against the March run. |   |   |   |   |
| The R² line is why protocol 4.6 has to change. With 51 records, a reading with a 5 % standard error has an R² near 0.89. A 0.98 rule would throw out nearly every resting reading. |   |   |   |   |
| Any change to flush, wait or measure must also go into all eight channels of rig\_config\_june.json. |   |   |   |   |

**Sheet: Order**

| Order for Wednesday 22 April |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Bayou City Aquatic Supply, quote Q-26-0417. Before tax and freight. |   |   |   |   |   |   |
| Part | What | Qty | Each, \$ | Total, \$ | Arrives | Why this many |
| C-140 | Chamber, 140 x 400 mm, 6.16 L | 8 | 189 | 1512 | 2026-05-13 | One size for all eight. Made to order: cannot be returned |
| Feed port | Feed port with plug, fitted to the C-140 lid | 8 | 38 | 304 | 2026-05-13 | So the fish can eat without being netted |
| P-2 | Flush pump, 1.5 A | 9 | 54 | 486 | 2026-04-22 | Eight and a spare. The four P-1s are too weak |
| R-6 | Recirculation pump, 0.50 A | 5 | 46 | 230 | 2026-04-22 | You have four. Four more and a spare |
| OT4-21188 | OxyTrace OT-4 meter, four ports | 1 | 3950 | 3950 | 2026-05-06 | Eight chambers need eight ports. Ask the supplier to confirm it comes with caps |
| Caps | Fresh optode cap | 4 | 64 | 256 | 2026-04-22 | For all four ports of the old meter. Port 3 drifted 4 % in pilot 3. Keep the other three old caps as spares |
| Total |   |   |   | 6738 |   |   |
| Stock items show the order date. Lead times are the supplier's; the quote gives none for caps or feed ports, so ports are assumed to come with the chambers. |   |   |   |   |   |   |
| Not on this quote: hose, barbs, tees and standpipes for four more loops. The pilot set covers four chambers. Cut the new ones to the pilot lengths, or the flush flow will change. |   |   |   |   |   |   |

**Sheet: Working**

| Working, one column per fish |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| June extremes are the smallest fish on 5 June and the largest on 26 June, if nobody is screened out |   |   |   |   |   |   |
| Step | Your fish | Lightest allowed | Heaviest allowed | Smallest in June | Largest in June | How |
| Fish weight, g | 100 | 75 | 120 | 64.4611 | 222.803 |   |
| Water in the closed chamber, L | 6.42 | 6.445 | 6.4 | 6.4555 | 6.2972 | Chamber + loop - fish (1 kg is close enough to 1 L) |
| Flush flow, L/min | 6.8368 | 6.8368 | 6.8368 | 6.8368 | 6.8368 | Flushing sheet |
| Minutes between readings | 10 | 10 | 10 | 10 | 10 | Flush + wait + measure |
| Oxygen drop |   |   |   |   |   |   |
| Resting oxygen use, mg/h | 15.3111 | 12.204 | 17.6779 | 10.8307 | 28.7942 | Pilot 3 fit |
| Highest oxygen use planned for, mg/h | 48.5207 | 39.3239 | 55.5267 | 35.2588 | 88.4309 | Resting x highest ratio seen in pilot 3, + bacteria |
| Oxygen falls at, % per min | 1.8765 | 1.5149 | 2.1542 | 1.3561 | 3.4867 | mg/h over water volume over mg/L at saturation |
| Minutes closed | 6.5 | 6.5 | 6.5 | 6.5 | 6.5 | Wait + measure |
| Fall while closed, % | 12.1973 | 9.847 | 14.0021 | 8.8146 | 22.6635 |   |
| Old water left after the flush | 0.0241 | 0.0244 | 0.0238 | 0.0246 | 0.0224 | Well-mixed chamber |
| Pulled down by the fish during the flush, % | 1.7621 | 1.4281 | 2.0165 | 1.2805 | 3.2115 | Steady level with the flush running |
| Start of reading is below the bath by, % | 2.0628 | 1.6745 | 2.3576 | 1.5024 | 3.7302 | Repeating cycle: what is carried over each time |
| Lowest oxygen, % air saturation | 83.2399 | 85.9785 | 81.1403 | 87.1829 | 71.1064 | Bath - start deficit - fall |
| How good one resting reading is |   |   |   |   |   |   |
| Records in the straight line | 51 | 51 | 51 | 51 | 51 |   |
| Standard error of the slope, % per min | 0.0228 | 0.0228 | 0.0228 | 0.0228 | 0.0228 | Straight line through evenly spaced records with independent noise. Pilot 3 noise is independent from record to record |
| Resting slope, % per min | 0.5921 | 0.4702 | 0.6858 | 0.4166 | 1.1353 |   |
| Standard error of one resting reading, % | 3.8557 | 4.8562 | 3.3291 | 5.4809 | 2.011 |   |
| R² to expect | 0.9321 | 0.8964 | 0.9485 | 0.8717 | 0.9806 | R² depends on slope: a calm small fish scores low with nothing wrong |
| Mixing after the flush |   |   |   |   |   |   |
| Settling time 1/e, min | 0.8988 | 0.9023 | 0.896 | 0.9038 | 0.8816 | Pilot value scaled by time to pump the chamber round once. Assumed, to be checked in the dry run |
| Trace starts above the true level by, % | 0.6509 | 0.5197 | 0.7506 | 0.4615 | 1.2146 | In pilot 3 the probe read bath water at the end of the flush, so the gap equals the start deficit |
| Reading is high by, % | 1.6905 | 1.7185 | 1.6684 | 1.7303 | 1.5573 | Slope a straight line picks up from what is left of the bend |
| Warming by the recirculation pump |   |   |   |   |   |   |
| Rise while closed, °C | 0.0891 | 0.0888 | 0.0894 | 0.0886 | 0.0909 | All pump power ends in the water. Pilot 3 rose 0.016 °C per min; this formula gives the same for the pilot |
| That hides oxygen use of, mg/h | 0.5388 | 0.5388 | 0.5388 | 0.5388 | 0.5388 | Warmer water holds less, so % goes up on its own. respirometer.py removes it by working in mg/L |
| The same for every weight |   |   |   |   |   |   |
| Fish weight, g | Water, L | Highest use, mg/h | Lowest oxygen, % | SE at rest, % |   |   |
| 40 | 6.48 | 25.207 | 90.1463 | 8.0146 |   |   |
| 50 | 6.47 | 29.4401 | 88.9009 | 6.7113 |   |   |
| 60 | 6.46 | 33.4964 | 87.704 | 5.8037 |   |   |
| 70 | 6.45 | 37.4115 | 86.5456 | 5.1316 |   |   |
| 80 | 6.44 | 41.2096 | 85.4186 | 4.6117 |   |   |
| 90 | 6.43 | 44.9082 | 84.318 | 4.1962 |   |   |
| 100 | 6.42 | 48.5207 | 83.2399 | 3.8557 |   |   |
| 110 | 6.41 | 52.0574 | 82.1815 | 3.571 |   |   |
| 120 | 6.4 | 55.5267 | 81.1403 | 3.3291 |   |   |
| 130 | 6.39 | 58.9352 | 80.1144 | 3.1206 |   |   |
| 140 | 6.38 | 62.2886 | 79.1022 | 2.9389 |   |   |
| 150 | 6.37 | 65.5917 | 78.1023 | 2.7789 |   |   |
| 160 | 6.36 | 68.8485 | 77.1136 | 2.6369 |   |   |
| 170 | 6.35 | 72.0625 | 76.1351 | 2.5099 |   |   |
| 180 | 6.34 | 75.2367 | 75.1659 | 2.3955 |   |   |
| 190 | 6.33 | 78.3737 | 74.2052 | 2.2919 |   |   |
| 200 | 6.32 | 81.476 | 73.2525 | 2.1976 |   |   |
| 210 | 6.31 | 84.5457 | 72.307 | 2.1113 |   |   |
| 220 | 6.3 | 87.5845 | 71.3683 | 2.0321 |   |   |
| 230 | 6.29 | 90.5943 | 70.4358 | 1.959 |   |   |
| Heaviest fish that just touches the floor, solved by repeating |   |   |   |   |   |   |
| Pass | In chamber, g | Tube-fed, g |   |   |   |   |
| 0 | 100 | 100 |   |   |   |   |
| 1 | 131.806 | 117.529 |   |   |   |   |
| 2 | 131.109 | 117.187 |   |   |   |   |
| 3 | 131.124 | 117.194 |   |   |   |   |
| 4 | 131.124 | 117.194 |   |   |   |   |
| 5 | 131.124 | 117.194 |   |   |   |   |

(2 charts on this sheet)

**Sheet: Flushing**

| Flushing: what each pump really delivers through our hoses |   |   |   |   |
|---|---|---|---|---|
| The 8 L/min on the label is for an open outlet. The jug test says 4.2. |   |   |   |   |
| Pilot flow with P-1, L/min | 4.2105 |   |   | 5 L divided by the time to fill it |
| P-1 head at that flow, m | 0.8242 |   |   | Read off the pump table between 4 and 5 L/min |
| Lost in hoses, fittings and chamber, m | 0.7742 |   |   | Head less the 5 cm lift to the standpipe lip |
| Loss factor k, m per (L/min)² | 0.0437 |   |   | Loss rises with flow squared. Same hoses, fittings and standpipes for June |
| Where each pump curve meets h = lip + k x flow² |   |   |   |   |
| Between table flows, L/min | P-1 | P-2 | P-3 |   |
| 0 to 2 |   |   |   | Each cell solves the crossing inside one step of the pump table; only one step has an answer |
| 2 to 4 |   |   |   |   |
| 4 to 5 | 4.2105 |   |   |   |
| 5 to 6 |   |   |   |   |
| 6 to 7 |   | 6.8368 |   |   |
| 7 to 8 |   |   |   |   |
| 8 to 10 |   |   | 8.7489 |   |
| 10 to 12 |   |   |   |   |
| 12 to 15 |   |   |   |   |
| 15 to 20 |   |   |   |   |
| Flow in our plumbing, L/min | 4.2105 | 6.8368 | 8.7489 |   |
| Check on the pilot |   |   |   |   |
| Water through in a 3 min flush, L | 12.6316 |   |   | Quick look assumed 24 L |
| Chamber volumes | 2.2967 |   |   | Quick look assumed more than four |
| Old water left | 0.1006 |   |   | Well-mixed chamber: exp(-volumes). Pilot traces agree: start levels within 10 % of this in all three chambers |

**Sheet: 12 V load**

| 12 V load through one cycle |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Flush pumps run in turns. The controller does not watch the total, so the offsets have to be right. |   |   |   |   |   |   |   |   |   |   |
| Recirculation pumps, always on, A | 4 |   |   |   |   |   |   |   |   |   |
| One flush pump, A | 1.5 |   |   |   |   |   |   |   |   |   |
| Cycle, s | 600 |   |   |   |   |   |   |   |   |   |
| Offset between groups, s | 300 |   |   |   |   |   |   |   |   |   |
| Clear time between one group and the next, s | 90 |   |   |   |   |   |   |   |   |   |
| Most current at any moment, A | 10 |   |   |   |   |   |   |   |   |   |
| Room under the limit, A | 0.5 |   |   |   |   |   |   |   |   |   |
| If every offset were zero, A | 16 | Would trip the breaker |   |   |   |   |   |   |   |   |
| Start offset, s | 0 | 0 | 0 | 0 | 300 | 300 | 300 | 300 |   |   |
| Seconds into the cycle | Ch 1 | Ch 2 | Ch 3 | Ch 4 | Ch 5 | Ch 6 | Ch 7 | Ch 8 | Flush pumps on | Total, A |
| 1 = flushing |   |   |   |   |   |   |   |   |   |   |
| 0 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 4 | 10 |
| 15 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 4 | 10 |
| 30 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 4 | 10 |
| 45 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 4 | 10 |
| 60 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 4 | 10 |
| 75 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 4 | 10 |
| 90 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 4 | 10 |
| 105 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 4 | 10 |
| 120 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 4 | 10 |
| 135 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 4 | 10 |
| 150 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 4 | 10 |
| 165 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 4 | 10 |
| 180 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 4 | 10 |
| 195 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 4 | 10 |
| 210 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| 225 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| 240 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| 255 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| 270 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| 285 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| 300 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 4 | 10 |
| 315 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 4 | 10 |
| 330 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 4 | 10 |
| 345 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 4 | 10 |
| 360 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 4 | 10 |
| 375 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 4 | 10 |
| 390 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 4 | 10 |
| 405 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 4 | 10 |
| 420 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 4 | 10 |
| 435 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 4 | 10 |
| 450 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 4 | 10 |
| 465 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 4 | 10 |
| 480 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 4 | 10 |
| 495 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 4 | 10 |
| 510 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| 525 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| 540 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| 555 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| 570 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| 585 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |

**Sheet: Options**

| What else was possible |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fed in the chamber. Same formulas as Working, solved for the weight at each limit. Rows 5 on can be edited. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Chamber | Flush pump | Recirc. | Flush, s | Wait, s | Measure, s | Groups | Minutes between readings | Most current, A | Mixing error, % | Lightest at SE limit, g | Heaviest at floor, g | Fish that fit, 5 June | Fish that fit, 26 June | Chambers arrive | Verdict |
| C-140 | P-2 | R-6 | 210 | 130 | 260 | 2 | 10 | 10 | 1.6905 | 72.3124 | 131.124 | 38 | 25 | 2026-05-13 | Chosen |
| C-140 | P-2 | R-6 | 330 | 120 | 270 | 2 | 12 | 10 | 1.6807 | 67.2746 | 134.338 | 41 | 26 | 2026-05-13 | A 12 min cycle buys a few grams each way and runs the supply almost flat out. Not worth it |
| C-140 | P-2 | R-3 | 210 | 130 | 260 | 2 | 10 | 8 | 9.3951 | 72.3124 | 131.124 | 38 | 25 | 2026-05-13 | Saves 2 A, but the chamber has not mixed before the reading starts |
| C-140 | P-1 | R-6 | 300 | 150 | 270 | 2 | 12 | 8 | 1.8097 | 67.2746 | 108.073 | 21 | 5 | 2026-05-13 | The pumps on hand. Slower, and the top weight drops by a fifth: too few fish left |
| C-140 | P-3 | R-6 | 150 | 130 | 320 | 4 | 10 | 10 | 1.1239 | 48.5956 | 113.282 | 26 | 8 | 2026-05-13 | Four groups back to back, no gap. One late relay is 16 A |
| C-115 | P-2 | R-6 | 300 | 90 | 210 | 2 | 10 | 10 | 0.4914 | 53.7193 | 93.8953 | 7 | 1 | 2026-04-22 | In stock, but nearly every fish has outgrown it by late June |
| C-115 | P-3 | R-6 | 150 | 90 | 360 | 4 | 10 | 10 | 0.1592 | 19.1188 | 57.7605 | 0 | 0 | 2026-04-22 | Same, worse |
| C-90 | P-2 | R-6 | 300 | 60 | 240 | 2 | 10 | 10 | 0.1141 | 22.1946 | 49.8728 | 0 | 0 | 2026-04-22 | No fish in the tank is small enough |
| C-190 | P-2 | R-6 | 240 | 120 | 360 | 2 | 12 | 10 | 18.2252 | 107.067 | 220.955 | 44 | 58 | 2026-05-27 | Widest weight range on paper, but 14.5 L takes about 2 min (1/e) to mix, so readings run far too high. Also 27 May and no returns |
| C-190 | P-2 | R-6 | 180 | 240 | 300 | 2 | 12 | 10 | 11.4853 | 151.689 | 171.796 | 9 | 12 | 2026-05-27 | Waiting longer for it to mix leaves too little time to measure |
| C-190 | P-3 | R-6 | 180 | 120 | 420 | 4 | 12 | 10 | 14.7476 | 79.7352 | 200.997 | 63 | 61 | 2026-05-27 | Same problem, no gap between groups |
| Red = fails a limit. In K and L, red means no fish weight passes both tests. The heaviest weight is where oxygen just touches the floor, with nothing in hand. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Fish**

| Tank 4 fish, grown on to each loading Friday |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fish are 41 to 121 g now. By the June runs they are not. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Days from 10 April |   |   |   |   | 56 | 63 | 70 | 77 |   |   |   |   |   |   |   |
| Tag | 10 Mar, g | 10 Apr, g | Growth, %/day | Rank, lightest first | 5 June | 12 June | 19 June | 26 June | Put in run | Weight then | Inside limits? | Note | Summary | 5 June | 12 June |
| 89012 | 32.7 | 41.3 | 0.7532 | 1 | 64.4611 | 68.1501 | 72.0502 | 76.1734 | 4 | 76.1734 | yes |   | Lightest, g | 64.4611 | 68.1501 |
| 29351 | 41.8 | 53.6 | 0.8021 | 2 | 83.659 | 88.4466 | 93.5082 | 98.8594 | 4 | 98.8594 | yes |   | Middle fish, g | 119.401 | 126.234 |
| 32622 | 41.3 | 56 | 0.9822 | 3 | 87.4049 | 92.4069 | 97.6951 | 103.286 | 4 | 103.286 | yes |   | Heaviest, g | 188.545 | 199.335 |
| 16959 | 45.1 | 56.6 | 0.7327 | 4 | 88.3414 | 93.397 | 98.7419 | 104.393 | 4 | 104.393 | yes |   | Fish inside the limits | 32 | 25 |
| 66231 | 45 | 57.3 | 0.7795 | 5 | 89.434 | 94.5521 | 99.9631 | 105.684 | 4 | 105.684 | yes |   |   |   |   |
| 51117 | 44.3 | 58.8 | 0.9134 | 6 | 91.7752 | 97.0272 | 102.58 | 108.45 | 4 | 108.45 | yes |   | Fish that will fit in some run | 33 |   |
| 81019 | 45.2 | 58.9 | 0.854 | 7 | 91.9313 | 97.1923 | 102.754 | 108.635 | 4 | 108.635 | yes |   | Fish needed | 32 |   |
| 78650 | 47.8 | 60.9 | 0.7813 | 8 | 95.0529 | 100.493 | 106.243 | 112.323 | 4 | 112.323 | yes |   | Planned fish outside limits | 0 |   |
| 71002 | 49.1 | 61.7 | 0.7369 | 9 | 96.3015 | 101.813 | 107.639 | 113.799 | 3 | 107.639 | yes |   | Mean growth in the two weigh-ins, %/day | 0.7952 |   |
| 98459 | 48.1 | 62.2 | 0.8293 | 10 | 97.0819 | 102.638 | 108.511 | 114.721 | 3 | 108.511 | yes |   |   |   |   |
| 50444 | 50.6 | 63.4 | 0.7275 | 11 | 98.9549 | 104.618 | 110.605 | 116.934 | 3 | 110.605 | yes |   | Lightest eight go last, because they need the time to grow in and the others would outgrow the chamber. Weigh again in mid-May and type the weights over column C (and set the days in row 3 from that date). |   |   |
| 70006 | 48.2 | 63.7 | 0.8994 | 12 | 99.4231 | 105.113 | 111.128 | 117.488 | 3 | 111.128 | yes |   |   |   |   |
| 89124 | 51.8 | 64.8 | 0.7223 | 13 | 101.14 | 106.928 | 113.047 | 119.517 | 3 | 113.047 | yes |   |   |   |   |
| 80695 | 51.4 | 66.1 | 0.8114 | 14 | 103.169 | 109.073 | 115.315 | 121.914 | 3 | 115.315 | yes |   |   |   |   |
| 58162 | 52.1 | 67.5 | 0.8354 | 15 | 105.354 | 111.383 | 117.757 | 124.496 | 3 | 117.757 | yes |   |   |   |   |
| 19597 | 52.8 | 67.9 | 0.8114 | 16 | 105.978 | 112.043 | 118.455 | 125.234 | 3 | 118.455 | yes |   |   |   |   |
| 87778 | 54 | 67.9 | 0.7389 | 17 | 105.978 | 112.043 | 118.455 | 125.234 | 2 | 112.043 | yes |   |   |   |   |
| 45878 | 54.1 | 68.1 | 0.7424 | 18 | 106.291 | 112.373 | 118.804 | 125.603 | 2 | 112.373 | yes |   | Not listed: 46300 (dead 22 March) and 67098 (not found 10 April). |   |   |
| 92201 | 55 | 68.2 | 0.6939 | 19 | 106.447 | 112.538 | 118.979 | 125.788 | 2 | 112.538 | yes |   |   |   |   |
| 68759 | 53.5 | 68.3 | 0.7878 | 20 | 106.603 | 112.703 | 119.153 | 125.972 | 2 | 112.703 | yes |   |   |   |   |
| 84567 | 52.5 | 68.8 | 0.8722 | 21 | 107.383 | 113.528 | 120.025 | 126.894 | 2 | 113.528 | yes |   |   |   |   |
| 62974 | 52.6 | 68.9 | 0.8708 | 22 | 107.539 | 113.694 | 120.2 | 127.079 | 2 | 113.694 | yes |   |   |   |   |
| 59037 | 55.4 | 69.7 | 0.7407 | 23 | 108.788 | 115.014 | 121.596 | 128.554 | 2 | 115.014 | yes |   |   |   |   |
| 60115 | 53.9 | 69.9 | 0.8385 | 24 | 109.1 | 115.344 | 121.945 | 128.923 | 2 | 115.344 | yes |   |   |   |   |
| 57692 | 55.8 | 70.9 | 0.7726 | 25 | 110.661 | 116.994 | 123.689 | 130.767 | 1 | 110.661 | yes |   |   |   |   |
| 38084 | 56.2 | 71.9 | 0.7947 | 26 | 112.222 | 118.644 | 125.434 | 132.612 | 1 | 112.222 | yes |   |   |   |   |
| 57058 | 58.1 | 73 | 0.7364 | 27 | 113.939 | 120.459 | 127.353 | 134.641 | 1 | 113.939 | yes |   |   |   |   |
| 74878 | 57.3 | 73.8 | 0.8163 | 28 | 115.187 | 121.779 | 128.748 | 136.116 | 1 | 115.187 | yes |   |   |   |   |
| 88732 | 57.2 | 73.8 | 0.822 | 29 | 115.187 | 121.779 | 128.748 | 136.116 | 1 | 115.187 | yes |   |   |   |   |
| 45083 | 58.4 | 74 | 0.7637 | 30 | 115.499 | 122.109 | 129.097 | 136.485 | 1 | 115.499 | yes |   |   |   |   |
| 96229 | 59.1 | 76.1 | 0.8155 | 31 | 118.777 | 125.574 | 132.761 | 140.358 | 1 | 118.777 | yes |   |   |   |   |
| 43889 | 60.9 | 76.4 | 0.7315 | 32 | 119.245 | 126.069 | 133.284 | 140.912 | 1 | 119.245 | yes |   |   |   |   |
| 72127 | 58.8 | 76.6 | 0.8531 | 33 | 119.558 | 126.399 | 133.633 | 141.28 | spare | 119.558 | yes |   |   |   |   |
| 44163 | 60 | 78.3 | 0.8587 | 34 | 122.211 | 129.205 | 136.599 | 144.416 | too big |   |   |   |   |   |   |
| 55819 | 62.5 | 79.8 | 0.7882 | 35 | 124.552 | 131.68 | 139.216 | 147.183 | too big |   |   |   |   |   |   |
| 18753 | 62.5 | 80.9 | 0.8324 | 36 | 126.269 | 133.495 | 141.135 | 149.211 | too big |   |   |   |   |   |   |
| 34327 | 63.2 | 82.2 | 0.8479 | 37 | 128.298 | 135.64 | 143.403 | 151.609 | too big |   |   |   |   |   |   |
| 14160 | 63.8 | 82.4 | 0.8253 | 38 | 128.61 | 135.97 | 143.751 | 151.978 | too big |   |   |   |   |   |   |
| 82977 | 66.1 | 84 | 0.7731 | 39 | 131.107 | 138.61 | 146.543 | 154.929 | too big |   |   |   |   |   |   |
| 23891 | 66.5 | 85.4 | 0.8069 | 40 | 133.292 | 140.921 | 148.985 | 157.511 | too big |   |   |   |   |   |   |
| 53399 | 65.9 | 85.8 | 0.8512 | 41 | 133.917 | 141.581 | 149.683 | 158.249 | too big |   |   |   |   |   |   |
| 59460 | 64.9 | 85.9 | 0.9043 | 42 | 134.073 | 141.746 | 149.857 | 158.433 | too big |   |   | re-tagged 10 Apr, was 40118 |   |   |   |
| 11631 | 68.1 | 87.2 | 0.7975 | 43 | 136.102 | 143.891 | 152.125 | 160.831 | too big |   |   |   |   |   |   |
| 49535 | 68.6 | 87.9 | 0.7997 | 44 | 137.195 | 145.046 | 153.346 | 162.122 | too big |   |   |   |   |   |   |
| 77645 | 71.1 | 88.7 | 0.7135 | 45 | 138.443 | 146.366 | 154.742 | 163.598 | too big |   |   |   |   |   |   |
| 18414 | 68.9 | 89.4 | 0.8402 | 46 | 139.536 | 147.521 | 155.963 | 164.889 | too big |   |   | scale loss R flank - healed |   |   |   |
| 87442 | 68.9 | 91.3 | 0.908 | 47 | 142.501 | 150.656 | 159.278 | 168.393 | too big |   |   |   |   |   |   |
| 70307 | 72.1 | 93.1 | 0.8246 | 48 | 145.311 | 153.626 | 162.418 | 171.713 | too big |   |   |   |   |   |   |
| 91910 | 73.6 | 93.1 | 0.7582 | 49 | 145.311 | 153.626 | 162.418 | 171.713 | too big |   |   |   |   |   |   |
| 38116 | 74.1 | 93.6 | 0.7536 | 50 | 146.091 | 154.452 | 163.29 | 172.635 | too big |   |   |   |   |   |   |
| 52162 | 74.7 | 94.6 | 0.7619 | 51 | 147.652 | 156.102 | 165.035 | 174.48 | too big |   |   |   |   |   |   |
| 63305 | 74.9 | 94.7 | 0.7566 | 52 | 147.808 | 156.267 | 165.209 | 174.664 | too big |   |   | fin nip, left pec |   |   |   |
| 32029 | 76.4 | 95.2 | 0.7097 | 53 | 148.588 | 157.092 | 166.082 | 175.586 | too big |   |   |   |   |   |   |
| 38907 | 78 | 98.4 | 0.7495 | 54 | 153.583 | 162.372 | 171.664 | 181.488 | too big |   |   |   |   |   |   |
| 14801 | 79.5 | 98.9 | 0.7044 | 55 | 154.363 | 163.197 | 172.537 | 182.41 | too big |   |   |   |   |   |   |
| 15505 | 78 | 101.1 | 0.8368 | 56 | 157.797 | 166.827 | 176.375 | 186.468 | too big |   |   |   |   |   |   |

… (8 more rows and more columns in the original file)

**Sheet: Pilot 3**

| Pilot 3: results, why they differ from the quick look, and a check on this model |   |   |   |   |
|---|---|---|---|---|
| Results are from respirometer.py; see pilot3\_results.csv |   |   |   |   |
| Result | Ch 1, fed | Ch 2, sham | Ch 3, fed | Quick look said (Ch 1, Ch 2, Ch 3) |
| Fish, g | 148.2 | 64.1 | 92.6 |   |
| Resting, mg O2/h | 21 | 10.9 | 14.2 | 24.0, 12.1, 16.2 |
| Resting, mg O2/kg/h | 142 | 170 | 154 | 162, 189, 175 |
| Peak after feeding, handling taken off, mg O2/h | 53.6 | 26.4 | 33.7 | 78.2, 31.8, 49.0: highest single reading, handling left in |
| SDA, mg O2 | 398 | - | 253 | 760, -, 454 |
| range over reasonable choices, low | 374 | - | 237 |   |
| range over reasonable choices, high | 421 | - | 268 |   |
| SDA, % of meal energy | 12.5 | - | 12.6 | 23.8, -, 22.7 |
| Still above resting when taken out; rough amount missed, mg O2 | 23 | - | 32 | Not looked at |
| Lowest oxygen, % air saturation | 54.6 | 78.1 | 67.8 | Not looked at |
| Closed periods that went under 80 %, of 200 | 124 | 4 | 51 |   |
| From the quick look to these numbers, one correction at a time |   |   |   |   |
| SDA, mg O2, after this step | Ch 1 |   | Ch 3 | What was wrong |
| Quick look | 760 |   | 454 |   |
| Clock put right, no R² rule | 589 |   | 361 | Controller clock ran 38 s ahead at the start and 134 s by the end. Readings slid into the next flush, R² fell, and the whole second night was filled in at 43 and 27 mg/h. It was really about 30 and 20 |
| Salt water, not fresh | 504 |   | 308 | 6.70 mg/L at 27.65 ppt, not 7.83 |
| Temperature of each record | 502 |   | 307 | The pump warms the closed chamber about 0.2 °C, which hides some oxygen use. This is also why the blank looked flat |
| Loop in, fish out of the water volume | 521 |   | 322 | 0.36 L of loop left out, fish not taken off |
| Probe drift | 523 |   | 337 | Port 3 read 96.1 % in 100 % water at the end |
| Bacteria taken off | 490 |   | 315 | 0.3 to 0.4 mg/h before the fish, 3.2 (Ch 1), 1.3 (Ch 2), 2.5 (Ch 3) after. The blank reached only about 0.8 |
| Handling taken off | 398 |   | 253 | The sham fish used 2.6 times resting right after netting and took about 8 h to settle |
| Does the oxygen model on the Working sheet predict pilot 3? |   |   |   |   |
| Pilot rig, P-1, 180 s flush, 720 s closed | Ch 1 | Ch 2 | Ch 3 | How |
| Highest fish + bacteria, mg/h | 69.8 | 32.6 | 45 | Highest single reading of the run |
| Water, L | 5.452 | 5.566 | 5.517 |   |
| Old water left | 0.0986 | 0.1034 | 0.1013 |   |
| Fall while closed, % | 38.145 | 17.4507 | 24.3023 |   |
| Lowest oxygen predicted, % | 52.0674 | 77.1151 | 68.8045 | Bath at 98.5 % |
| Lowest oxygen seen, % | 54.6 | 78.1 | 67.8 | The model assumes the high rate lasts for cycle after cycle, so it should come out level with this or a little lower |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Where each number came from |   |   |   |
| Quantity | Value | Unit | Source |
| Water and air |   |   |   |
| Water temperature | 28 | °C | Protocol section 3; bath ran 27.9 to 28.5 in the chambers during pilot 3 |
| Salinity | 27.6 | ppt | Water log, bath and Tank 4, March to April: typically 27.2 to 28.1 |
| Oxygen at 100 % air saturation | 6.7126 | mg/L | Benson &amp; Krause. The two Winkler titrations in the log give 6.71 (31 March) and 6.70 (2 April). The quick look used 7.83, which is fresh water |
| Bath oxygen at its lowest | 97.5 | % air sat | Blank chamber ran 97.8 to 99.1 in pilot 3; a little lower allowed for eight fish |
| Requirements |   |   |   |
| Oxygen floor | 80 | % air sat | Protocol 4.1. Animal care approval |
| Standard error of one resting reading, limit | 5 | % | Protocol 4.2 |
| Reading interval, limit | 12 | min | Protocol 4.3: 10 wanted, 12 tolerable |
| 12 V current, limit | 10.5 | A | Raymond Larson, 10 April. Ran 10.4 A for an afternoon |
| Mixing error, limit | 2 | % | My choice. It is the same for both feeds, so it does not touch the comparison |
| Number of chambers | 8 |   | Protocol 4.4 |
| Oxygen probe |   |   |   |
| Noise, one record | 0.2 | % air sat | Quote, and the same in the pilot 3 blank |
| Record interval | 5 | s | Quote: shortest with four ports in use |
| Records lost at the end of a reading | 5 | s | respirometer.py stops this long before the next flush |
| Plumbing |   |   |   |
| Loop volume | 0.36 | L | Bench log, drained from loop 2. Same loop fits all four chambers (quote) |
| Standpipe lip above the bath | 0.05 | m | Bench log |
| Pilot: time to fill the 5 L jug | 71.25 | s | Bench log: 71, 72, 71 s (chamber 1), 71 s (chamber 3) |
| Pilot: time for the trace to settle (1/e) | 0.77 | min | Fitted to pilot 3, chambers 1 to 3, R-6 pump: 0.74 to 0.80 |
| Pilot: water in chamber and loop | 5.5 | L | 5.24 to 5.27 L + 0.36 L, less the fish |
| Fish |   |   |   |
| Resting oxygen use: multiplier | 0.4057 | mg/h | Pilot 3, three fish of 64 to 148 g: resting = 0.4057 x weight^0.788 |
| Resting oxygen use: power of weight | 0.7884 |   | Same fit. All three fish lie within 1.4 % of the line |
| Highest reading / resting, fed in the chamber | 2.96 | x | Pilot 3: first reading after the fish went in (2.85, 2.96, 2.94). No single reading after feeding is higher once the netting is taken off |
| Highest reading / resting, tube-fed | 3.24 | x | Pilot 3: highest single reading after tube-feeding (3.24 and 3.07) |
| Bacteria in a dirty chamber | 3.2 | mg/h | Pilot 3, chamber 1 after the fish came out |
| Growth in Tank 4 | 0.795 | % per day | Weigh-ins of 10 March and 10 April, 64 fish, ration unchanged |

**Sheet: Parts**

| Parts, from quote Q-26-0417 of 8 April 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Good for 30 days, so to 8 May. Prices before tax. |   |   |   |   |   |   |   |   |   |   |   |
| Chamber | Inside dia., mm | Inside length, mm | Water, L | Price, \$ | Lead, weeks |   |   |   |   |   |   |
| C-90 | 90 | 300 | 1.91 | 118 | 0 |   |   |   |   |   |   |
| C-115 | 115 | 325 | 3.37 | 142 | 0 |   |   |   |   |   |   |
| C-140 | 140 | 400 | 6.16 | 189 | 3 |   |   |   |   |   |   |
| C-190 | 190 | 500 | 14.18 | 306 | 5 |   |   |   |   |   |   |
| Recirc. pump | Flow, L/min | Current, A | Price, \$ |   |   |   |   |   |   |   |   |
| R-6 | 4.5 | 0.5 | 46 |   |   |   |   |   |   |   |   |
| R-3 | 1.2 | 0.25 | 31 |   |   |   |   |   |   |   |   |
| Flush pump | Current, A | Price, \$ | Flow in our plumbing, L/min |   |   |   |   |   |   |   |   |
| P-1 | 1 | 29 | 4.2105 |   |   |   |   |   |   |   |   |
| P-2 | 1.5 | 54 | 6.8368 |   |   |   |   |   |   |   |   |
| P-3 | 3 | 97 | 8.7489 |   |   |   |   |   |   |   |   |
| Head, m, at | 0 | 2 | 4 | 5 | 6 | 7 | 8 | 10 | 12 | 15 | 20 |
| P-1 | 1.2 | 1.1 | 0.86 | 0.69 | 0.49 | 0.26 | 0 |   |   |   |   |
| P-2 | 2.6 | 2.54 | 2.41 | 2.31 | 2.2 | 2.07 | 1.93 | 1.6 | 1.21 | 0.52 |   |
| P-3 | 4 | 3.96 | 3.85 | 3.78 | 3.69 | 3.6 | 3.49 | 3.23 | 2.93 | 2.41 | 1.32 |
| Flow across the top in L/min |   |   |   |   |   |   |   |   |   |   |   |

## rig\_config\_june.json

[Open the file](output/rig_config_june.json) · JSON data, 3 KB

```
{
  "rig": "sbp-26-03",
  "log_interval_s": 5,
  "notes": {
    "parts": "C-140 chamber, P-2 flush pump, R-6 recirculation pump, pilot loop",
    "cycle": "600 s: 210 flush, 130 wait, 260 measure",
    "groups": "A = 1-4 flush from 0 s, B = 5-8 from 300 s. Start the program on a ten-minute mark of the meter PC and A flushes at :00, :10..., B at :05, :15... 90 s clear between groups. Change one timing and you must change all eight, or the groups drift into each other and trip the breaker.",
    "load": "8 x 0.50 A always on + 4 x 1.5 A = 10.0 A; ceiling 10.5 A. All eight flushing at once would be 16 A.",
    "water_volume_l": "quoted 6.16 L chamber + 0.36 L loop. Replace with each chamber's own filled volume + 0.36 when they arrive.",
    "aux": "spare contact of relay 1 to aux in on OT4-20731, spare contact of relay 5 to aux in on OT4-21188"
  },
  "channels": [
    {
      "id": 1,
      "relay": 1,
      "meter": "OT4-20731",
      "port": 1,
      "water_volume_l": 6.52,
      "flush_s": 210,
      "wait_s": 130,
      "measure_s": 260,
      "start_offset_s": 0,
      "group": "A"
    },
    {
      "id": 2,
      "relay": 2,
      "meter": "OT4-20731",
      "port": 2,
      "water_volume_l": 6.52,
      "flush_s": 210,
      "wait_s": 130,
      "measure_s": 260,
      "start_offset_s": 0,
      "group": "A"
    },
    {
      "id": 3,
      "relay": 3,
      "meter": "OT4-20731",
      "port": 3,
      "water_volume_l": 6.52,
      "flush_s": 210,
      "wait_s": 130,
      "measure_s": 260,
      "start_offset_s": 0,
      "group": "A"
    },
    {
      "id": 4,
      "relay": 4,
      "meter": "OT4-20731",
      "port": 4,
      "water_volume_l": 6.52,
      "flush_s": 210,
      "wait_s": 130,
      "measure_s": 260,
      "start_offset_s": 0,
      "group": "A"
    },
    {
      "id": 5,
      "relay": 5,
      "meter": "OT4-21188",
      "port": 1,
      "water_volume_l": 6.52,
      "flush_s": 210,
      "wait_s": 130,
      "measure_s": 260,
      "start_offset_s": 300,
      "group": "B"
    },
    {
      "id": 6,
      "relay": 6,
      "meter": "OT4-21188",
      "port": 2,
      "water_volume_l": 6.52,
      "flush_s": 210,
      "wait_s": 130,
      "measure_s": 260,
      "start_offset_s": 300,
      "group": "B"
    },
    {
      "id": 7,
      "relay": 7,
      "meter": "OT4-21188",
      "port": 3,
      "water_volume_l": 6.52,
      "flush_s": 210,
      "wait_s": 130,
      "measure_s": 260,
      "start_offset_s": 300,
      "group": "B"
    },
    {
      "id": 8,
      "relay": 8,
      "meter": "OT4-21188",
      "port": 4,
      "water_volume_l": 6.52,
      "flush_s": 210,
      "wait_s": 130,
      "measure_s": 260,
      "start_offset_s": 300,
      "group": "B"
    }
  ]
}
```
