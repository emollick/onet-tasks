PILOT STOP LOG - what is in the file
Gabriel Pierce, IT. November 13, 2026

pilot_stop_log_2026-10-19_to_11-13.csv
One line per stop on the 14 pilot routes, 19 service days. No service on
Veterans Day, November 11. Stops on hold that day are not in the file, so the
numbers in "seq" can skip.

service_date      day of service
route, seq        route number, position on the route
stop_id           PlateRoute stop ID
client_ref        PlateRoute client reference
site_id           our own number for the building or house
site_type         House / Apartment building
entry_code        Y if the building has an entry code or key box
scheduled_local   scheduled time, Eastern
recorded_local    when the driver pressed the button, from the phone's clock
received_utc      when our server got it, UTC
outcome           DELIVERED / NO ANSWER / REFUSED
                  MISSED was filled in by the office afterward
signal_curb       data signal when the stop was opened on arrival (ok/weak/none)
signal_door       data signal when the button was pressed (ok/weak/none)
driver_id         volunteer who was signed in
phone             system version the phone reported
remarks           office remarks

The page checked the signal by asking our server for a small file. "weak" is
more than 4 seconds. "none" is no answer.

Pilot drivers were whoever normally drives those routes. We did not choose them
for their phones.
