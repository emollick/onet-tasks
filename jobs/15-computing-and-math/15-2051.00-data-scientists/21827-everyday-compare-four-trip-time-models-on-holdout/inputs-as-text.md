# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DS-07\_Comparing\_Trip-Time\_Models\_rev4.docx

[Open the file](inputs/DS-07_Comparing_Trip-Time_Models_rev4.docx) · Word document, 39 KB

This is how we compare trip-time models before one goes into a release. It covers any model that predicts on-board minutes for the scheduler. Svetlana James owns it; send changes to her.

#### 1. What the two predictions are for

Every trip-time model gives two numbers per trip. The P50 is the arrival estimate shown to the rider and the facility. The P90 is the length of time the scheduler holds the vehicle before it will assign the next pickup. A P90 that is too short makes the next rider late. One that is too long leaves a van idle.

#### 2. Trips that count

- Use the full holdout quarter. No model may have been trained or tuned on it.

- Score only trips with qa_flag = OK.

- Compare all models on the same trips. If any model returned no prediction for a trip, leave that trip out for every model.

- Report how many trips were dropped at each step, and each model's scoring rate (share of OK trips for which it returned a prediction).

#### 3. Measures

y is actual minutes and q is the predicted quantile at level t. Pinball loss for one trip is t × (y − q) when y ≥ q, and (1 − t) × (q − y) when y \< q.

| **Measure**             | **Definition**                                                                                                                                        | **Use**    |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| Mean pinball loss (MPL) | Average of the pinball loss at P50 (t = 0.5) and at P90 (t = 0.9), averaged over trips. Minutes; lower is better. Show the P50 and P90 parts as well. | Primary    |
| P90 coverage            | Share of trips with actual ≤ P90. Target 90%.                                                                                                         | Guardrail  |
| MAE, RMSE               | On the P50. Minutes.                                                                                                                                  | Supporting |
| R²                      | On the P50: 1 − SSE / SST, with SST taken about the mean actual of the trips being scored.                                                            | Supporting |
| Bias                    | Mean of P50 minus actual. Negative means the model runs short.                                                                                        | Supporting |
| Spread                  | Mean of P90 minus P50. Minutes.                                                                                                                       | Supporting |

#### 4. Differences between models

Trips on the same day share weather and traffic, so they are not independent. For the difference in MPL between two models, resample service dates with replacement, keep all of a date's trips together, and recompute the trip-weighted mean difference. Use 2,000 resamples and the 2.5th and 97.5th percentiles. Fix the seed and report it. Show each challenger against the champion, and the challengers that pass against each other if there is more than one.

#### 5. Segments

- Mobility: AMB, WC, STR.

- Route miles: under 5, 5 to under 10, 10 to under 20, 20 and over.

- Month, for information only. It is not part of the decision rule.

A mobility or route-mile segment with fewer than 200 scored trips is reported but does not count in the decision rule.

#### 6. Decision rule

A challenger can replace the champion if all three hold:

1.  Its MPL is lower than the champion's and the 95% interval for the difference excludes zero.

2.  Its overall P90 coverage is between 87% and 93%.

3.  Its MPL is not more than 2% above the champion's in any mobility or route-mile segment.

If more than one passes, take the one with the lowest MPL. If the interval for the difference between the best two includes zero, take the one with the lower complexity tier in the registry. If none passes, the champion stays. The rule applies to the models as they were scored. Ideas for reworking one go in the notes for the next cycle.

#### 7. The report

Two to four pages in Word. Product and fleet staff read the first page, so it has to stand without the rest.

- The decision and the reason for it, in plain words, including what changes for riders and schedulers.

- Trips used, and the overall results for all models in one table.

- Differences with intervals, and how each challenger did on each part of the rule.

- Segment results, with one chart of each challenger's MPL change from the champion by segment.

- Notes: limits of the comparison, and anything worth doing before the next one.

## README\_holdout\_export.txt

[Open the file](inputs/README_holdout_export.txt) · text, 1 KB

```
Trip-time holdout export, 2025 Q4
Chidi Miller, 2026-01-09

holdout_trips_2025Q4.csv          one row per trip, 8,612 rows
  trip_id        de-identified trip number
  service_date   2025-10-01 to 2025-12-31 (no Sunday service, closed Dec 25)
  sched_pickup   scheduled pickup, local time
  fleet_id       customer fleet
  purpose        DIAL dialysis, APPT medical appointment, THER therapy, DISCH hospital discharge
  mobility       AMB ambulatory, WC wheelchair, STR stretcher
  orig_zone, dest_zone   Marshline service zones
  route_miles    planned route miles
  actual_min     rider on board to rider off the vehicle, minutes
  qa_flag        OK
                 GPS_GAP  tracker dropped out, time missing or unreliable
                 SHARED   second rider on board for part of the trip
                 VOID     rider never boarded

holdout_predictions_2025Q4.csv    one row per trip per model, 34,448 rows
  trip_id, model_id   join to the trips file and the registry
  p50_min, p90_min    minutes; blank = model returned nothing

model_registry_trip_time.json     registry entries for the four models

Every trip was scored by every model, whatever its qa_flag.
All four were frozen before October 1.

Zones: DTN Downtown, SPR Springfield, RIV Riverside/Avondale, WST Westside,
NWJ Northwest, AIR Airport/Oceanway, OPK Orange Park, SNM San Marco,
ARL Arlington, SSD Southside, BAY Baymeadows, MAN Mandarin,
ICW Intracoastal West, BCH Beaches
```

## holdout\_predictions\_2025Q4.csv

[Open the file](inputs/holdout_predictions_2025Q4.csv) · CSV table, 1.1 MB

| trip\_id | model\_id | p50\_min | p90\_min |
|---|---|---|---|
| T1184203 | tt-lookup-3.2 | 26.4 | 36.6 |
| T1184206 | tt-lookup-3.2 | 21.0 | 29.4 |
| T1184208 | tt-lookup-3.2 | 33.4 | 46.1 |
| T1184211 | tt-lookup-3.2 | 39.1 | 53.8 |
| T1184213 | tt-lookup-3.2 | 16.9 | 23.8 |
| T1184214 | tt-lookup-3.2 | 32.2 | 44.5 |
| T1184217 | tt-lookup-3.2 | 30.0 | 41.5 |
| T1184218 | tt-lookup-3.2 | 28.1 | 38.9 |
| T1184221 | tt-lookup-3.2 | 17.4 | 24.4 |
| T1184223 | tt-lookup-3.2 | 17.5 | 24.6 |
| T1184224 | tt-lookup-3.2 | 30.7 | 42.4 |
| T1184227 | tt-lookup-3.2 | 19.2 | 26.9 |
| T1184228 | tt-lookup-3.2 | 29.3 | 40.6 |
| T1184229 | tt-lookup-3.2 | 25.5 | 35.4 |
| T1184230 | tt-lookup-3.2 | 23.0 | 32.0 |
| T1184232 | tt-lookup-3.2 | 17.2 | 24.2 |
| T1184233 | tt-lookup-3.2 | 28.8 | 39.9 |
| T1184235 | tt-lookup-3.2 | 51.1 | 70.0 |
| T1184238 | tt-lookup-3.2 | 12.0 | 17.1 |
| T1184239 | tt-lookup-3.2 | 28.1 | 38.9 |
| T1184242 | tt-lookup-3.2 | 20.1 | 28.1 |
| T1184245 | tt-lookup-3.2 | 38.8 | 53.4 |
| T1184247 | tt-lookup-3.2 | 12.6 | 18.1 |
| T1184250 | tt-lookup-3.2 | 36.0 | 49.6 |
| T1184253 | tt-lookup-3.2 | 31.7 | 43.8 |
| T1184254 | tt-lookup-3.2 | 13.4 | 19.1 |
| T1184255 | tt-lookup-3.2 | 21.1 | 29.5 |
| T1184256 | tt-lookup-3.2 | 13.4 | 19.1 |
| T1184259 | tt-lookup-3.2 | 26.9 | 37.3 |
| T1184261 | tt-lookup-3.2 | 26.0 | 36.1 |
| T1184264 | tt-lookup-3.2 | 28.1 | 38.9 |
| T1184266 | tt-lookup-3.2 | 41.1 | 56.5 |
| T1184269 | tt-lookup-3.2 | 26.7 | 37.0 |
| T1184271 | tt-lookup-3.2 | 42.5 | 58.4 |
| T1184274 | tt-lookup-3.2 | 34.7 | 47.8 |
| T1184277 | tt-lookup-3.2 | 39.5 | 54.3 |
| T1184278 | tt-lookup-3.2 | 22.5 | 31.3 |
| T1184280 | tt-lookup-3.2 | 37.0 | 51.0 |
| T1184283 | tt-lookup-3.2 | 25.4 | 35.3 |
| T1184284 | tt-lookup-3.2 | 21.5 | 30.0 |
| T1184285 | tt-lookup-3.2 | 27.1 | 37.6 |
| T1184288 | tt-lookup-3.2 | 14.0 | 19.9 |
| T1184290 | tt-lookup-3.2 | 29.4 | 40.7 |
| T1184293 | tt-lookup-3.2 | 29.6 | 41.0 |
| T1184294 | tt-lookup-3.2 | 19.8 | 27.7 |
| T1184297 | tt-lookup-3.2 | 31.3 | 43.3 |
| T1184299 | tt-lookup-3.2 | 36.6 | 50.4 |
| T1184302 | tt-lookup-3.2 | 40.0 | 55.0 |
| T1184305 | tt-lookup-3.2 | 27.7 | 38.4 |
| T1184306 | tt-lookup-3.2 | 24.3 | 33.8 |
| T1184308 | tt-lookup-3.2 | 33.5 | 46.2 |
| T1184310 | tt-lookup-3.2 | 34.2 | 47.2 |
| T1184313 | tt-lookup-3.2 | 21.3 | 29.8 |
| T1184315 | tt-lookup-3.2 | 42.5 | 58.4 |
| T1184317 | tt-lookup-3.2 | 47.7 | 65.4 |
| T1184320 | tt-lookup-3.2 | 14.0 | 19.9 |
| T1184323 | tt-lookup-3.2 | 22.3 | 31.1 |
| T1184326 | tt-lookup-3.2 | 31.2 | 43.1 |
| T1184328 | tt-lookup-3.2 | 17.8 | 25.1 |

… (34,389 more rows in the original file)

## holdout\_trips\_2025Q4.csv

[Open the file](inputs/holdout_trips_2025Q4.csv) · CSV table, 516 KB

| trip\_id | service\_date | sched\_pickup | fleet\_id | purpose | mobility | orig\_zone | dest\_zone | route\_miles | actual\_min | qa\_flag |
|---|---|---|---|---|---|---|---|---|---|---|
| T1184203 | 2025-10-01 | 04:45 | FL-14 | DIAL | AMB | ARL | BCH | 16.2 | 28.6 | OK |
| T1184206 | 2025-10-01 | 04:50 | FL-05 | DIAL | WC | RIV | WST | 7.5 | 21.4 | OK |
| T1184208 | 2025-10-01 | 04:50 | FL-05 | DIAL | WC | AIR | RIV | 15.8 | 37.8 | OK |
| T1184211 | 2025-10-01 | 05:00 | FL-05 | DIAL | WC | SPR | MAN | 20.4 | 38.0 | OK |
| T1184213 | 2025-10-01 | 05:25 | FL-07 | DIAL | AMB | RIV | WST | 6.3 | 13.9 | OK |
| T1184214 | 2025-10-01 | 05:25 | FL-14 | DIAL | WC | SNM | NWJ | 11.4 | 28.6 | OK |
| T1184217 | 2025-10-01 | 05:25 | FL-02 | DIAL | WC | SSD | BCH | 14.2 | 38.3 | OK |
| T1184218 | 2025-10-01 | 05:30 | FL-05 | DIAL | AMB | DTN | ICW | 16.4 | 26.1 | OK |
| T1184221 | 2025-10-01 | 05:35 | FL-02 | DIAL | AMB | NWJ | RIV | 7.8 | 15.9 | OK |
| T1184223 | 2025-10-01 | 05:35 | FL-07 | DIAL | AMB | SSD | SNM | 9.8 | 17.1 | OK |
| T1184224 | 2025-10-01 | 05:35 | FL-11 | DIAL | WC | OPK | SNM | 13.8 | 32.8 | OK |
| T1184227 | 2025-10-01 | 05:40 | FL-02 | THER | AMB | ICW | SSD | 8.1 | 15.2 | OK |
| T1184228 | 2025-10-01 | 05:40 | FL-07 | DIAL | AMB | DTN | BAY | 13.6 | 28.2 | OK |
| T1184229 | 2025-10-01 | 05:40 | FL-05 | DIAL | AMB | RIV | AIR | 19.2 | 33.7 | OK |
| T1184230 | 2025-10-01 | 05:50 | FL-05 | DIAL | WC | ARL | SPR | 7.8 | 23.3 | OK |
| T1184232 | 2025-10-01 | 05:55 | FL-05 | DIAL | AMB | DTN | ARL | 6.7 | 18.7 | OK |
| T1184233 | 2025-10-01 | 06:00 | FL-05 | DIAL | AMB | OPK | RIV | 14.5 | 27.7 | OK |
| T1184235 | 2025-10-01 | 06:05 | FL-07 | DIAL | WC | AIR | WST | 22.0 | 36.7 | OK |
| T1184238 | 2025-10-01 | 06:15 | FL-11 | DIAL | AMB | SPR | SPR | 6.0 | 20.5 | OK |
| T1184239 | 2025-10-01 | 06:15 | FL-14 | THER | WC | SSD | SPR | 12.8 | 34.3 | OK |
| T1184242 | 2025-10-01 | 06:20 | FL-07 | DIAL | AMB | RIV | SPR | 6.5 | 20.7 | OK |
| T1184245 | 2025-10-01 | 06:25 | FL-07 | APPT | AMB | SSD | AIR | 20.1 | 32.9 | OK |
| T1184247 | 2025-10-01 | 06:30 | FL-05 | DIAL | AMB | WST | WST | 3.9 | 17.3 | OK |
| T1184250 | 2025-10-01 | 06:35 | FL-07 | APPT | AMB | OPK | SSD | 17.0 | 40.0 | OK |
| T1184253 | 2025-10-01 | 07:05 | FL-05 | APPT | WC | BAY | ICW | 11.7 | 27.2 | OK |
| T1184254 | 2025-10-01 | 07:45 | FL-05 | APPT | AMB | SSD | SSD | 2.7 | 11.9 | OK |
| T1184255 | 2025-10-01 | 08:15 | FL-14 | APPT | AMB | DTN | ARL | 9.7 | 29.3 | OK |
| T1184256 | 2025-10-01 | 08:55 | FL-02 | APPT | AMB | SSD | SSD | 3.0 | 18.3 | OK |
| T1184259 | 2025-10-01 | 08:55 | FL-02 | THER | AMB | RIV | SPR | 7.0 | 22.0 | OK |
| T1184261 | 2025-10-01 | 08:55 | FL-07 | APPT | AMB | SPR | ARL | 8.6 | 36.1 | SHARED |
| T1184264 | 2025-10-01 | 09:00 | FL-07 | APPT | WC | ARL | SSD | 8.5 | 37.0 | SHARED |
| T1184266 | 2025-10-01 | 09:05 | FL-07 | APPT | WC | SSD | SPR | 11.9 | 32.2 | OK |
| T1184269 | 2025-10-01 | 09:10 | FL-02 | APPT | AMB | SSD | DTN | 10.4 | 20.4 | OK |
| T1184271 | 2025-10-01 | 09:15 | FL-11 | DIAL | AMB | BCH | RIV | 23.8 | 37.6 | OK |
| T1184274 | 2025-10-01 | 09:25 | FL-05 | APPT | WC | MAN | SNM | 12.4 | 33.8 | OK |
| T1184277 | 2025-10-01 | 09:30 | FL-05 | DIAL | WC | SSD | OPK | 16.1 | 39.0 | OK |
| T1184278 | 2025-10-01 | 09:35 | FL-02 | DIAL | AMB | BAY | SNM | 8.5 | 19.6 | OK |
| T1184280 | 2025-10-01 | 09:35 | FL-11 | APPT | WC | MAN | ARL | 16.3 | 32.1 | OK |
| T1184283 | 2025-10-01 | 09:45 | FL-02 | DIAL | WC | SPR | RIV | 6.5 | 23.8 | OK |
| T1184284 | 2025-10-01 | 09:45 | FL-07 | DIAL | AMB | DTN | WST | 9.9 | 18.6 | OK |
| T1184285 | 2025-10-01 | 09:45 | FL-07 | THER | AMB | SPR | SSD | 14.8 | 26.4 | OK |
| T1184288 | 2025-10-01 | 09:55 | FL-11 | DIAL | AMB | ARL | ARL | 1.9 | 10.0 | OK |
| T1184290 | 2025-10-01 | 09:55 | FL-02 | DIAL | AMB | SNM | NWJ | 9.3 | 28.4 | OK |
| T1184293 | 2025-10-01 | 10:00 | FL-05 | DIAL | AMB | BCH | ICW | 7.1 | 23.4 | OK |
| T1184294 | 2025-10-01 | 10:00 | FL-07 | APPT | AMB | SPR | NWJ | 8.4 | 22.7 | OK |
| T1184297 | 2025-10-01 | 10:00 | FL-05 | APPT | AMB | RIV | BAY | 11.7 | 26.7 | OK |
| T1184299 | 2025-10-01 | 10:05 | FL-07 | DIAL | WC | SSD | WST | 16.5 | 34.1 | OK |
| T1184302 | 2025-10-01 | 10:05 | FL-05 | DIAL | WC | NWJ | SSD | 18.0 | 39.7 | OK |
| T1184305 | 2025-10-01 | 10:10 | FL-05 | THER | AMB | RIV | SSD | 14.4 | 27.2 | OK |
| T1184306 | 2025-10-01 | 10:15 | FL-02 | DIAL | AMB | SNM | SPR | 6.4 | 18.3 | OK |
| T1184308 | 2025-10-01 | 10:25 | FL-07 | DIAL | WC | SNM | NWJ | 11.1 | 29.6 | OK |
| T1184310 | 2025-10-01 | 10:25 | FL-05 | APPT | WC | AIR | DTN | 15.6 | 57.9 | OK |
| T1184313 | 2025-10-01 | 10:40 | FL-07 | THER | AMB | SPR | RIV | 8.6 | 24.4 | OK |
| T1184315 | 2025-10-01 | 10:55 | FL-02 | THER | WC | SSD | NWJ | 17.1 | 34.6 | OK |
| T1184317 | 2025-10-01 | 11:00 | FL-02 | DIAL | WC | RIV | BCH | 25.3 | 53.5 | OK |
| T1184320 | 2025-10-01 | 11:05 | FL-07 | APPT | AMB | ARL | ARL | 2.7 | 12.6 | OK |
| T1184323 | 2025-10-01 | 11:25 | FL-11 | APPT | WC | DTN | SPR | 4.4 | 22.8 | OK |
| T1184326 | 2025-10-01 | 11:30 | FL-02 | THER | AMB | OPK | RIV | 16.3 | 32.0 | OK |
| T1184328 | 2025-10-01 | 11:35 | FL-02 | APPT | AMB | RIV | WST | 6.6 | 21.0 | OK |

… (8,553 more rows in the original file)

## model\_registry\_trip\_time.json

[Open the file](inputs/model_registry_trip_time.json) · JSON data, 4 KB

```
{
  "registry": "trip-time",
  "exported": "2026-01-09T16:42:00-05:00",
  "exported_by": "chidi.miller@marshlinedispatch.com",
  "target": "on-board minutes, rider on board to rider off the vehicle",
  "models": [
    {
      "model_id": "tt-lookup-3.2",
      "role": "champion",
      "in_production_since": "2025-09-15",
      "type": "Lookup table",
      "complexity_tier": 1,
      "data": {
        "train_start": "2025-01-02",
        "train_end": "2025-08-31",
        "train_trips": 23253,
        "check_start": "2025-09-01",
        "check_end": "2025-09-30",
        "check_trips": 3015
      },
      "p50": "Median minutes for origin zone x destination zone x time band, from AMB trips. Cells with fewer than 5 trips use a minutes-per-mile rate. Fixed add-on by mobility type (WC 4.1 min, STR 9.8 min).",
      "p90": "1.35 x P50 + 1 min",
      "inputs": [
        "orig_zone",
        "dest_zone",
        "time_band",
        "mobility",
        "route_miles"
      ],
      "latency_ms_p95": 2,
      "cost_per_1000_calls_usd": 0,
      "notes": "Table rebuilt 2025-09-12 with January to August trips (3.1 -> 3.2)."
    },
    {
      "model_id": "tt-linq-1.0",
      "role": "challenger",
      "type": "Linear quantile regression, one fit per quantile",
      "complexity_tier": 2,
      "data": {
        "train_start": "2025-01-02",
        "train_end": "2025-08-31",
        "train_trips": 23253,
        "check_start": "2025-09-01",
        "check_end": "2025-09-30",
        "check_trips": 3015
      },
      "p50": "Direct fit at 0.5",
      "p90": "Direct fit at 0.9",
      "inputs": [
        "route_miles",
        "sqrt(route_miles)",
        "river_crossing",
        "mobility (AMB/WC/STR)",
        "discharge flag",
        "saturday flag",
        "time_band",
        "time_band x route_miles",
        "AM/PM x river_crossing"
      ],
      "latency_ms_p95": 3,
      "cost_per_1000_calls_usd": 0,
      "notes": "No zone terms. 17 inputs after coding."
    },
    {
      "model_id": "tt-gbq-1.1",
      "role": "challenger",
      "type": "Gradient-boosted trees, quantile loss, one fit per quantile",
      "complexity_tier": 3,
      "data": {
        "train_start": "2025-01-02",
        "train_end": "2025-08-31",
        "train_trips": 23253,
        "check_start": "2025-09-01",
        "check_end": "2025-09-30",
        "check_trips": 3015
      },
      "p50": "Direct fit at 0.5",
      "p90": "Direct fit at 0.9, floored at P50",
      "inputs": [
        "route_miles",
        "pickup_hour",
        "day_of_week",
        "river_crossing",
        "mobility (AMB / not AMB)",
        "origin centroid lat/lon",
        "destination centroid lat/lon",
        "purpose"
      ],
      "params": {
        "trees": 420,
        "learning_rate": 0.045,
        "max_leaves": 15,
        "min_leaf": 40,
        "l2": 1.0
      },
      "latency_ms_p95": 11,
      "cost_per_1000_calls_usd": 0,
      "notes": "1.1 groups WC and STR together because STR was thin in training."
    },
    {
      "model_id": "tt-waymark-0.4",
      "role": "challenger",
      "type": "Vendor routing API (Waymark Matrix v2) plus fixed load/unload minutes",
      "complexity_tier": 3,
      "data": {
        "train_start": "2025-01-02",
        "train_end": "2025-08-31",
        "train_trips": 23253,
        "check_start": "2025-09-01",
        "check_end": "2025-09-30",
        "check_trips": 3015
      },
      "p50": "Waymark typical-traffic drive time + minutes by mobility type (AMB 2.0, WC 4.5, STR 8.0)",
      "p90": "1.326 x P50, ratio set on September check trips",
      "inputs": [
        "orig_zone",
        "dest_zone",
        "sched_pickup",
        "mobility"
      ],
      "latency_ms_p95": 240,
      "cost_per_1000_calls_usd": 4.0,
      "notes": "Load/unload minutes are from the 2024 driver survey. 3-second timeout, no retry; a timeout is written as a blank prediction."
    }
  ]
}
```
