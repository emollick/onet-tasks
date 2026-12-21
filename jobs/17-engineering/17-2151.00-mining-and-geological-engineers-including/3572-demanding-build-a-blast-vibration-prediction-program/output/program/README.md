# blastvib.py

Checks planned shots for ground vibration, using Barrett Ridge's own records. It replaces VibCalc.
It covers permit MUP 14-0386-M2, Conditions 12 to 15, and every limit in DS-04 Rev 6. It does not cover air overpressure.

## Run it

Put the site records in one folder, then:

    python blastvib.py Planned_Shots.csv --data C:\BarrettRidge\records --out C:\BarrettRidge\26-10

| Option | What it does |
|---|---|
| `--shot 26-10` | Checks only that shot. Can be repeated |
| `--check-only` | Checks as drawn. Does not look for a version that passes |
| `--book NAME.xlsx` | Names the workbook |

It needs Python 3 with numpy, pandas, scipy, openpyxl, matplotlib and ezdxf. No internet.

## What you get

- **On screen:** for each structure and the water main, the distance, expected level, 95% level, allowed level, chance of going over, and go or no go.
- **A loading file** for each shot that passes, in DS-04 format. If the shot passes as drawn, the file is the shot as drawn. If not, it is the version that passes.
- **A workbook** with the same results, the site curve, and the record list Condition 14 asks for.
- **A fallback file,** in the `fallback` folder, only when the passing version is decked and would fail if it ran above the curve as past decked shots have. Someone has to choose between the two. That choice is the "Deck question" hold.

| Result | Meaning |
|---|---|
| GO | Passes the permit and DS-04 |
| GO WHEN HOLDS CLEAR | Passes, but something listed must be settled before firing |
| NO GO | Do not fire that version |

The whole shot must be at or under 5%, counting all structures together. Always run the loading file back through the program if anyone changes it.

## Files it reads from the records folder

| File name | Contents |
|---|---|
| `Blast_Log*.xlsx` | Shot number, date, time |
| `Hole_Loading_Timing*.csv` | Holes as fired |
| `Seismograph_Events*.csv` | Seismograph download, with daily self-checks |
| `Seismograph_Field_Log*.xlsx` | Stations, Deployments and Visits sheets |
| `Receptors*.xlsx` | Structure list. Keep one only |
| `*.dxf` | Site plan. Keep one only |

**To add 2026 records,** put 2026 files with the same layout beside the 2025 ones. All are read together. List a seismograph move on the Deployments sheet.

**New structure:** add it to the receptor list. The wall type comes from the Construction column: "plaster" is held to 0.50 in/s, "gypsum" or "drywall" to 0.75. If neither is there, it uses 0.50.

## Seismograph corrections

`site_corrections.csv` sits beside the program. It holds what only the field log can tell you: a wrong clock (`CLOCK_ADD_MIN`) or a bad installation (`SET_ASIDE`). Add a line when Ebony finds one. Everything else is found from the files: clipped peaks, dead units, failed sensors, raised triggers, taps and other non-blast triggers.

## How it works

1. Adds up all charges less than 8 ms apart, for every past shot. Takes distance from the nearest hole.
2. Ties each record to a shot by clock time and by agreement with the other seismographs.
3. Fits PPV = K x (D / sqrt W)^-n, with one K for rock and one for alluvium. A working seismograph that did not trigger counts as "below the trigger". A clipped peak counts as "at least the range".
4. Works out the chance of exceeding from the scatter of the readings and the uncertainty of the curve.
5. If the shot fails, tries new timing, then two decks, then leaves holes out, fewest first, by the DS-04 rules.

## Limits

- It only tries even patterns: one hole delay, one row delay, one deck delay. An uneven pattern made by hand can be checked by running it.
- It cannot see a seismograph that has failed since the last download. Check them before each shot.
- The permit and DS-04 limits are at the top of `blastvib.py`. Change them there if either document changes.
- "STOPPED" means a file needs fixing. The message says which one and where.
