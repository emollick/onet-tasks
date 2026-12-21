Kathryn,

The Kessler Run workbook is done, with Thursday's forecast loaded. As forecast, Thursday's rain would have flooded the work area.

**Thursday 10/22 (1.55 in, normal ground)**
- Flow passes the duty pumps (21.8 cfs) about 5:20 PM.
- It peaks near 51 cfs at 7:15 PM and drops back under about 10:40 PM.
- It would take only about 1.15 in, with the same timing, to beat the pumps.
- The forecast was saved Tuesday at 6:20 AM, so check for a newer one.
- If that rain falls, the ground counts as wet until mid-afternoon Tuesday 10/27. Joe should start Monday on the wet row.

**Trigger rain (inches), steady rain**

| Ground | 1 hr | 3 hr | 6 hr | 12 hr |
|---|---|---|---|---|
| Normal | 0.85 | 0.85 | 0.95 | 1.10 |
| Wet | 0.50 | 0.50 | 0.60 | 0.70 |

These are best estimates with no safety margin. In 1-hour rains, and most 3-hour rains, the pumps are beat within two hours of the first drop. Joe has to pull out on the forecast for those; they are the black boxes on his sheet. All hours on it count from the start of rain.

**Held-back storms**

| Storm | Peak, measured / model (cfs) | Pumps beat, measured / model (hr) | Back under, measured / model (hr) |
|---|---|---|---|
| 9/27, wet | 157 / 129 | 2.6 / 2.8 | 6.3 / 6.1 |
| 10/8, normal | 65 / 61 | 2.9 / 2.9 | 5.6 / 5.4 |

- **Wet side is weaker:** it rests on two fitted storms and ran 17% low on the 9/27 peak. Matching 9/27 would lower the wet triggers by a bit under 0.1 in. I did not adjust for it.
- **Whole record:** given measured rain, the model called flood or no flood correctly on all 21 storms of 0.10 in or more.

**Judgment calls**
- **Curve numbers:** the fit gave 78 normal and 87.5 wet. Land cover gives 76 and 88.
- **Lag:** 0.82 hr fitted, against 1.18 from the SCS equation. I put the difference down to the storm sewers.
- **Rating:** I left out the 9/17 measurement because leaves on the riffle held the gauge 0.07 ft high. I shifted that stretch of record to match; no flood storm falls in it.
- **High flows:** above 85 cfs the rating rests on the 8/19 slope-area measurement alone. That does not affect the triggers, but the biggest peaks on Joe's sheet are rough.
- **Season:** the fit is all July to October storms. Recheck it after the first November storm.

For Friday, I added a "Friday check" tab with Thursday's forecast saved separately, so it stays put if Joe runs another. Paste in the gauge heights and gauge rain, and it shows forecast error apart from model error. Have Opal clear the riffle first.

I checked the workbook in LibreOffice, not Excel, so print Joe's "Trailer sheet" tab once before it goes up.

The file is `output/Kessler_Run_rain_to_flow_model.xlsx`.
