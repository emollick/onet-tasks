# PPR curves, neurostimulation

`ppr_curves.py` reads the TRAILHEAD extract and writes the tables and charts for the neurostimulation section of the Product Performance Report. Method: SM-0147 Rev C. It replaces `ppr_curves.sas` v2.3.

It needs Python 3.10 or later with numpy, pandas, scipy, matplotlib and openpyxl.

## Run it

```
python ppr_curves.py --extract EXTRACT_FOLDER --out RESULTS_FOLDER --cutoff 2026-03-31
```

The extract folder holds the seven files as Keith's group sends them: five CSV tables, `rpa_log.xlsx` and `data_dictionary.xlsx`. Do not resave or rename them.

| Option | Use |
|---|---|
| `--cutoff DATE` | Uses everything in the extract. Repeat it for more than one date. |
| `--cutoff DATE@LOCK` | Uses only what had been keyed or decided by the lock date. This is how to rebuild an earlier issue; no frozen copy is needed. |
| `--compare-old [FILE]` | Also writes the SAS program's figures beside the new ones, with the published figures if you give a file. |

The spring 2026 results were made with:

```
python ppr_curves.py --extract EXTRACT_FOLDER --out RESULTS_FOLDER \
    --cutoff 2026-03-31 --cutoff 2025-09-30@2025-10-17 --compare-old published_2025F.csv
```

## Every six months

1. Run the tests: `PPR_EXTRACT=EXTRACT_FOLDER python test_ppr_curves.py`. All 29 should pass. Without `PPR_EXTRACT`, 25 run and 4 are skipped.
2. Run the program for the new cut-off. Include the last issue's cut-off with its lock date, so both are in one file.
3. Read `run_log.txt`. Follow up each line marked CHECK.
4. Read the `note` column before quoting any row. "Unstable" means the figure should not be quoted alone.
5. Keep the log with the results. It records the program version and a fingerprint (SHA-256) of each input file.

## What you get

| File | Contents |
|---|---|
| `survival_by_year.csv`, `removal_by_year.csv` | Laid out as SM-0147 Appendix A |
| `weibull_fits.csv` | Shape, characteristic life and share malfunction-free at 10 years, with 95% limits |
| `chart_book.pdf` | Letter paper, readable without color |
| `run_log.txt` | Inputs, counts and data checks |
| `old_vs_new_method.csv` | Only with `--compare-old` |

## If it stops

The message starts with STOPPED and names the rows. It stops for a repeated serial number, an unknown model, site reason or finding code, an event before implant, a date not written YYYY-MM-DD, or a missing file or column. Have the source corrected. A new model needs only a row in the dictionary's Models sheet; the program has no list of its own.

## Where it differs from the SAS program

1. **Late entry.** A device implanted before its patient enrolled is at risk from the day of enrollment. The SAS program counted it from implant, although a device that failed before enrollment could never have been seen.
2. **Removal reasons.** Each percentage is a cumulative incidence (Aalen-Johansen), with the other reasons and death as competing events. The SAS program treated the other reasons as censoring, so a row could add to more than 100.

`--compare-old` still carries out the old calculation. On the database as of 17 October 2025 it gives all 335 figures in Tables 1 to 4 of PPR-2025-F, to the decimal printed.

## Choices where SM-0147 is silent

- **At risk.** A device is at risk on day *t* if it entered before *t* and was still followed on *t*. Devices followed from implant are at risk on day 0.
- **Malfunctioned before enrollment.** The device is left out of the survival estimate even if it is still in place. It stays in the removal estimate.
- **RPA finding.** It is applied to the removal, not to an earlier reprogramming of the same device. This changes no figure in either run.
- **No malfunctions yet.** The log-log limits do not exist, so they are left blank. The note says how low survival could be.
- **Thin start.** If a malfunction fell while fewer than 20 devices were at risk, the rows are still reported, as section 7 says, but marked "Unstable". The note also gives survival counted from year 1.
- **Weibull.** Maximum likelihood with late entry; limits are Wald limits on the log scale. A Weibull cannot hold failures on day 0, so those are counted apart. They are outside the shape and characteristic life, but inside the 10-year share and the drawn curve. Fewer than 5 later malfunctions: no fit.

## Limits to know about

- Late entry assumes that patients who enrolled late have devices like the rest at the same age.
- Two leads in one patient are treated as independent, so limits for leads may be slightly narrow.
- About half of events are keyed more than 18 days after they happen, so the last months before a cut-off are always a little short of events.
