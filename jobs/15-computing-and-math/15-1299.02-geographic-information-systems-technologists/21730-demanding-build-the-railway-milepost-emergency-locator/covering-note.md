Delia,

The locator is finished and gives all 78 of Kathryn's test calls the kind of answer her requirements ask for. It did not pass her hi-rail acceptance test as written.

| Hi-rail result | Needed | Got |
|---|---|---|
| Stops within 100 ft | 95% | 82% (42 of 51) |
| Stops beyond 300 ft | none | 7, the worst at 646 ft |

All nine misses trace to the milepost that was called in, not to the locator:
- **Eight are from April 21 on the Chippewa.** The crew set the counter at post 140 and never reset it. It drifted further off each mile, to about 620 feet by 149.42. Measured from post 140 the way the counter did, they all land within 15 feet.
- **One was at the 156 sign.** That sign stands 640 feet west of milepost 156, as the timetable says.

I recommend going live June 1, provided those nine stops are run again by May 29 and pass. That is Kathryn's decision, and the note puts it to her.

**Before June 1**
- I tested in Chrome at desk and tablet screen sizes, not in Edge on a dispatch computer or on a real tablet. Nancy should open it on one of each.
- The 911 numbers were last test-called in early March. Someone should call all ten again.

**My judgment calls** (these are in the note too)
- Both 911 centers show when a county line is within 300 feet of the place, or within the rounding of the milepost given.
- MP 96.3 counts as one place, Dovre, where the two subdivisions meet.
- If the entry can't be read, such as a misspelled subdivision, the screen says TYPE IT AGAIN instead of guessing.

The note is two pages, from Carmen to Kathryn, and dated May 22. The schedule in it for keeping the locator current is my proposal, so please check you agree with who does what.

I also added a small folder, `gis_build_kit`, so our office can rebuild and retest the locator when a source changes. Dispatchers don't need it.

Files are in `output/`:
- milepost_locator.html
- test_results.csv
- hirail_comparison.csv
- handover_note.docx
- gis_build_kit/
