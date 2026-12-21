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
