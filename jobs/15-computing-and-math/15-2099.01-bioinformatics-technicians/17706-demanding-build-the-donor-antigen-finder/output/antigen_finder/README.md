# Antigen finder

Turns the regular exports into a database of antigen types and a search page.

## Every morning

1. Put the new inventory export in the exports folder. Keep the date in its name (`rbc_inventory_2026-12-10.csv`). If older ones are still there, the newest is used.
2. Replace the donations, donor master, merge log, serology and array exports with the current ones.
3. Run:

       python run.py EXPORTS_FOLDER --out OUTPUT_FOLDER

4. Read `build_report.txt`, then put `antigen_finder.html` on the shared drive.

Needs Python 3.11 with pandas and openpyxl. Nothing else, and no internet.

## What it writes

| File | Who it is for |
|---|---|
| `antigen_finder.sqlite` | Internal. Holds donor numbers, but no names, dates of birth or phone numbers |
| `antigen_finder.html` | Hospital desk. Every unit in the inventory, and the type history of any past DIN |
| `antigen_finder_hospital_copy.html` | The copy to email. Only units that can be offered, only results that count |
| `build_report.txt` | Internal. What needs a person to look at it |

Neither page contains a donor number. Each is searched for donor numbers and phone numbers before it is released, and the run stops if one is found.

## When it stops

If something is wrong, the run prints `STOPPED` and the reason, and leaves yesterday's files in place. It stops for a missing export, a column that has gone, an array file from a software version it has no rule for, a call that does not fit its marker, a panel manifest that no longer matches, a merge log that contradicts itself, and an inventory where more than 5% of units are missing from the donations export.

A single unreadable or unmatched row does not stop the run. It goes in the report.

## How a status is made

1. The merge log is replayed in date order, so every result goes to the person who gave the sample.
2. Array calls are turned back to the cDNA in the manifest. Suite 2.x writes them that way. Suite 3.0 writes the plus strand, so calls in RHCE, KEL, GYPA, GYPB, SLC4A1, ART4, ACHE and HBB are complemented.
3. A plate counts only if G12 reads as the positive control and H12 is blank.
4. The calls are turned into a predicted phenotype (`finder/genotype.py`).
5. Serology and array results are put together by the table in SOP-IRL-022 section 3 (`finder/status.py`). Two negatives confirm only if they are from different donations and at least one is serology.

### Where the plain reading would mislead

| Finding | What the application does |
|---|---|
| ACKR1 c.-67C/C (GATA) | Fy(a-b-), whatever c.125 says |
| ACKR1 c.-67C/T with c.125G/A | Fy(a+b-): the silenced gene is taken to be the Fyb one |
| ACKR1 c.265T (Fyx) | Fy(b+), weak. A negative anti-Fyb does not overrule it |
| GYPB c.230T or c.270+5T | That S gene is silent: S- |
| Both GYPB genes silenced | S-s- and U variant. Not U- |
| All three GYPB markers fail alone | Probably no GYPB gene, so possibly U-. Flagged for U typing, never counted |
| RHCE c.1006T (r'S) with c.307C/C | No C prediction: a hybrid RHD gene can make C. Serology decides |
| A modifying marker gave no call | No prediction for the antigen it modifies |

### Rules that are not in the SOP

All are in `finder/config.py`.

* Irradiated units are used within 28 days of irradiation, or by their own expiry if sooner.
* Units from a donor now deferred for TTI are held, whatever the inventory says.
* Results dated after the shelf date wait for the next build.

## Asking the database

    -- every Jk(a-) unit that can be offered
    SELECT din, container, abo, rh, location, expires_use, antigen_status
    FROM unit_antigen
    WHERE antigen = 'Jka' AND antigen_status IN ('Confirmed negative', 'Screen negative')
      AND unit_status = 'AVAILABLE' AND hold = '';

    -- why
    SELECT * FROM unit_evidence WHERE unit_din = 'W812726268349' AND antigen = 'S';

Other tables: `donor`, `donor_number` (every number ever used and the one it belongs to now), `donation`, `array_plate`, `array_call`, `determination`, `antigen_status`, `unit`, `issue`.

## If something changes

* New panel revision, new result code, new deferral rule: `finder/config.py`.
* New array software: read its release notes for strand and no-call symbols, then `to_cdna` in `finder/genotype.py`.
* Then run the checks: `python -m unittest discover tests`
