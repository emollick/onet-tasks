**From:** Stephanie Santos <stephanie.santos@marshlinedispatch.com>
**To:** Kayla Robertson <kayla.robertson@marshlinedispatch.com>
**Date:** Monday, January 12, 2026, 8:47 AM
**Subject:** FW: Q4 holdout scored, four trip-time models

Kayla,

Chidi has scored the Q4 holdout, so the trip-time comparison is ready to run. Please compare the four models the way DS-07 sets out and tell us which one goes into release 26.1.

I need two things by noon Thursday, January 15:

1. The comparison report, in Word, with the contents listed in DS-07 section 7.
2. The Python script that produces every number in it from Chidi's files, so Svetlana can rerun it.

Theresa Hughes and Harold Bishop will decide from the first page. Theresa runs product and Harold looks after the fleets, and neither of them works with loss functions, so say what the result means for pickups and van time. Abebe freezes the release on Friday.

Thanks,
Stephanie

Stephanie Santos, Head of Data
Marshline Dispatch, Inc., Jacksonville, FL

---

**From:** Chidi Miller <chidi.miller@marshlinedispatch.com>
**To:** Stephanie Santos <stephanie.santos@marshlinedispatch.com>
**Date:** Friday, January 9, 2026, 4:58 PM
**Subject:** Q4 holdout scored, four trip-time models

Stephanie,

The holdout is done. It covers October 1 to December 31, 8,612 trips, each scored by the current lookup table and the three challengers (linear quantile, boosted trees, Waymark). I haven't calculated any results from it.

Attached:

- holdout_trips_2025Q4.csv
- holdout_predictions_2025Q4.csv
- model_registry_trip_time.json
- README_holdout_export.txt (column notes)
- DS-07_Comparing_Trip-Time_Models_rev4.docx

Waymark timed out on some trips, mostly on October 21 and December 9. Those predictions are blank in the file.

Chidi
