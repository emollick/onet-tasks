Minh,

The database is built and loaded with everything from 2024 through September 2026, and all four views work. I recalculated the views separately from your original files and every row matched. The calls in the database match the GeneMapper exports exactly.

| Loaded | Count |
|---|---|
| Tubes | 295, from 283 captures of 241 fish (26 untagged) |
| Tube status | 267 complete, 5 incomplete, 14 extracted, 9 received |
| Runs and calls | 30 runs, 4,136 calls |
| Fish in `v_genepop` | 216 |

The 14 extracted and 9 received tubes are the unrun juvenile plate and the September fish, as you said. After the v2 correction, POS-01 gives the same genotype in every run, so the bin sets in the run list look right.

**For the lab**
- **Five 2026 tubes probably need re-extracting:** CCG-26-0025, -0028, -0064, -0066 and -0070. Their DNA is low (1.7–5.3 ng/µL), and no re-extraction is logged. The last three are the only tubes from their fish, so those fish are missing from `v_genepop`.
- **Seven genotypes are in conflict and need a rerun.** Each is one call against one, a heterozygote against a homozygote:
  - LS-0051 at AfuG112
  - LS-0083 at AciG35
  - LS-0097 at AciG110
  - LS-0123 at Spl120
  - LS-0145 at AfuG195
  - LS-0190 at Afu68b
  - LS-0204 at AfuG9
- **Twelve OB calls** still need someone to look at them. The dictionary has a query that lists them.
- **One NTC has a peak:** 71 RFU at AfuG56 in R25-05, under your 150 cutoff.

**For Reggie and Karen**
- **Foreign keys:** SQLite leaves these checks off by default. Reggie's loader must run `PRAGMA foreign_keys = ON;` each time it connects, or bad links will get in.
- **New data:** recaptures, reruns and re-extractions are just new rows, and the views update themselves. I tested a recapture, a rerun and a made-up v3 bin set on a copy, and no tables had to change. The dictionary has the loading steps.
- **Extra view:** I added `v_call`, which shows each raw call, its corrected size and why it was or wasn't usable.

**Please check what I assumed**
- "fin", "fin clip" and "FC" are all loaded as fin clip, and "BB" as barbel.
- The 2024 preservative stays "EtOH", since the log gives no strength.
- For CCG-26-0069, which carried another crew's tag, the number in the PIT column is the current tag. You can find the fish by either number.
- The database refuses a length and weight that can't belong together, to catch another cm/mm mix-up. The limits are wide, and everything you have passes.

Files are in output/:
- sturgeon.sqlite
- schema.sql
- data_dictionary.pdf
