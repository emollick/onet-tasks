Kevin, the 2026 database, the map, the geojson and the one-page note to Alexis are done.

| Tuesday | 8:30 am | 1:30 pm |
|---|---|---|
| Truck-only | 2,205 ft | 2,355 ft |
| Truck can load, competing with cars | 10,138 ft | 12,126 ft |
| Truck can't load | 7,805 ft | 5,667 ft |
| Trucks that fit in truck-only | 50 | 53 |

**What Alexis should know first**
- **Harbeck, north side:** it has no truck space at 8:30. DOT's 7–10am No Standing rule (May 2025) overrides the truck signs there.
- **Galley, south side, Ropewalk to Pickett:** DOT's file has 162 ft of truck loading there, but the signs are gone.
- **Orsman, Harbeck to Tannery:** the truck zone is posted 40 ft short of DOT's order. Putting the signs back here and on Galley adds 5 trucks at both hours.
- **Con Ed on Tannery:** I counted that truck zone by its permanent signs, as the database rules say. It is closed through January 29. Without it the counts are 46 and 49.

**The 2023 database had mistakes, now fixed**
- The two sides of Tannery between Ropewalk and Pickett were swapped.
- A truck zone on Tannery was missing.
- One Galley truck zone had the wrong hours.

**Calls I made, please check**
- I took out 15 ft each side of every hydrant. That is the city rule; our database only stores the hydrant's location.
- No Parking and street-cleaning curb counts as curb where a truck can load.
- The Lyle hydrant was at 188 ft in 2023 and the walk put it at 109. I treated 188 as our error. It sits inside a truck zone, so have Ben confirm it.
- The Orsman sign is logged as a street change, meaning it moved since 2023.
- Selam couldn't reach the last 110 ft of Galley's south side before Sturgis, so that part is carried over from 2023.

The Changes tab has 41 new rows, C26-01 to C26-41, below the 2023 ones.

**For Noah:** the geojson is in standard web map coordinates, with 453 pieces. Color by `kind_0830` and `kind_1330`; the values are `truck_only`, `shared` and `no_loading`.

Print the map at 100% for the wall. I checked it in gray at 11x17: the three kinds stay distinct and the labels are readable.

Files are in output/:
- curbdb_2026.xlsx
- curb_map_2026.pdf
- curb_map_2026.geojson
- note_to_alexis.docx
