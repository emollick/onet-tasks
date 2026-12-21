Cynthia,

The program, the 2025 workbook and the two-page memo are attached.

| 2025 | Trucks per day | Annual ESALs | Good to about | TP-14 exactly as written |
|---|---|---|---|---|
| Lane 1 (outside) | 344.5 | **156,761** | ± 5 percent | 124,280 |
| Lane 2 (inside) | 88.5 | **29,438** | ± 10 percent | 30,866 |

**Bradley should not use 156,761 as his base year.** Permit OW-25-118 put loaded rock trucks of up to 90,000 lb on the road on September 2, so 2025 holds only four months of them. For lane 1 he needs two figures:
- **General traffic:** 107,400 ESALs a year. His growth rate applies to this part only, and one year of data does not give him that rate.
- **Permit trucks:** 148,900 a year until the permit expires on August 31, 2035. This is the rate measured from September to December, not the contract minimum.

**TP-14 as written comes out 21 percent low in lane 1.** Section 4.3 assumes loaded trucks peak near 76 kip, so it scales the permit trucks down. They averaged 87.4 kip on the plant's certified scale.

**I did change the lane 1 weights.**
- **The fault:** the pavement probe has been dead since April, and the controller has assumed 77 °F ever since. The November check passed because the road happened to be at 75 to 80 °F that morning.
- **The proof:** 137 trucks with scale tickets read 3 percent light on cool pavement and 7 percent heavy on hot pavement. Corrected, they average within 0.5 percent of the scale.

The memo's table lists every departure, with its evidence and its effect on each lane. A separate recalculation outside the program gave the same totals.

**For your staff**
- `README.md` in the zip has the run instructions. `python check_program.py` confirms the program still calculates correctly after a change.
- A 2026 settings file is included. It carries three faults that were still uncorrected at the end of 2025: the clock, the lane 2 loop distance and the lane 1 probe. Each needs an end date once it is fixed, and the program warns if one is missed.
- I tested it on Python 3.13 with pandas 3.0 only. It should run on Python 3.9 and pandas 2.2 or later. Run the check once on your own machine first.

I dated the memo March 26.

Files are in `output/`:
- SWFC-07_load_program.zip
- SWFC-07_2025_loads.xlsx
- SWFC-07_2025_memo.docx
