KETTLESON LAKE 2025: DATA FILES
M. Vandenberg, 12 December 2025. Camera section by J. Mensah (KLID).
Times are local (CDT), 24-hour clock.

kettleson_2025_counts.csv      one row per boat count, two per shift
  shift_id        K25-001 to K25-102, in date order
  shift           Early = 06:00-13:00, Late = 13:00-20:00
  count_start     time the circuit started
  angling_boats   boats with lines in
  other_boats     everything else afloat
  remarks         filled only when a shift was lost (counts are then blank)

kettleson_2025_interviews.csv  one row per boat interviewed
  access          where the party launched, as they told the clerk. Pines Landing,
                  County Ramp and South Access are the public landings. Resort and
                  Private dock boats do not use a public landing.
  party_size      anglers aboard
  trip_start      first line in
  hours_fished    trip_start to interview time, less breaks. To the nearest quarter hour
                  from half an hour up, nearest 0.05 below that
  trip_complete   Y if the party had finished fishing
  target          WAE walleye, NOP pike, BLG bluegill, BLC crappie, LMB bass, ANY no preference
  walleye_kept, walleye_released, pike_kept, panfish_kept   whole party, so far that trip

ramp_camera_events_2025.csv    one row per launch (IN) or retrieval (OUT)
  boat_type       A = angling, P = other
  Retrievals after midnight carry the next
  day's date. Boats are not matched between IN and OUT.
  CAM3 (South Access) was down from 04:00 July 14 to 04:00 July 19, 2025. No rows then.

evening_trial_2025.xlsx        separate trial by E. Payne, see its Notes sheet.
