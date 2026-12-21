Denise, the zones for HL-07 and HL-12 are done: one GeoJSON per field, ready to load, and a PDF with one map page per field. They fill the boundaries exactly and meet Laura's size and width rules. I couldn't test the platform import from here.

| Piece | Acres | Yield index | Deep EC (mS/m) | SOIL_LIM |
|---|---|---|---|---|
| HL07-A1 | 33.0 | 116 | 44.4 | Deep silt loam, no limit |
| HL07-B1 | 55.2 | 101 | 33.7 | Silt loam, hardpan at 33-39 in |
| HL07-C1 | 22.3 | 80 | 20.2 | Shallow to rock, 14-25 in |
| HL07-C2 | 7.8 | 83 | 27.0 | White lime at surface, topsoil 4-5 in |
| HL12-A1 | 29.4 | 113 | 43.6 | Deep silt loam, no limit |
| HL12-B1 | 50.0 | 102 | 33.4 | Silt loam, hardpan at 38-39 in |
| HL12-C1 | 19.3 | 81 | 20.7 | Shallow hardpan, 15-21 in |
| HL12-C2 | 7.0 | 83 | 25.9 | White lime at surface, topsoil 4-5 in |

**What I left out or handled differently**
- **HL-07, 2024 yield:** I left the whole year out. The stretch that dried up while the pivot was down covers about a quarter of A1, and it would have marked good ground as poor. Outside that stretch, 2024 agrees with the other two years.
- **HL-07, old manure pad:** I left out the Veris readings there because they show salt, not soil. The pad is nearly all in B1. With those readings in, B1's deep EC would be 35.9.
- **HL-12, 2023 split year:** I indexed corn and triticale each to its own average, as the standard says. That pulls A1 and C1 toward 100. On 2024 and 2025 alone they come out at 117 and 77, and the zone lines barely move.

**For each of you**
- **Deepa:** The two C pieces in each field are low for different reasons, so they may not want the same treatment. I'd also pull a soil sample on the old pad before setting manure rates there.
- **Kwame:** Every field has just four big pieces. On HL-07 I ran A1 and C2 out to the field edge, about 2 acres in all, so you don't get strips under 120 ft.
- **Laura:** I used 2026 in the file names, taking it as the year the zones are made. If you meant the last crop year, change it to 2025 in the file name and in the "name" line at the top of each file.

The maps are dated January 16, 2026.

Files are in output/:
- HL07_ZONES_2026.geojson
- HL12_ZONES_2026.geojson
- Hollister_zone_maps_2026.pdf
