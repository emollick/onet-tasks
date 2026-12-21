# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CVP-GT\_database\_v8.xlsx

[Open the file](output/CVP-GT_database_v8.xlsx) · Excel workbook, 136 KB

**Sheet: README**

| CVP oxygenator gas transfer database |   |
|---|---|
| Client: Corvane Perfusion. Project CVP-GT. Method: TM-014 Rev D for all runs. |   |
| Version 8, issued 2026-10-16. Runs GT-24-001 to GT-26-040. |   |
| Runs | One row per test run |
| Devices | One row per oxygenator received |
| Steps | One row per blood flow step: loop readings and the venous (V) and arterial (A) samples |
| StepResults | Oxygen and CO2 transfer at each step. Blank means not usable, with the reason beside it |
| RunResults | Transfer at 5 L/min for each run. Blank means not usable, with the reason beside it |
| Instruments | Equipment used |
| Dictionary | Field names and units |
| ChangeLog | What changed between versions |
| DeviceResults | One result per oxygenator, and the run it came from |
| BundleSummary | Device counts and averages per bundle against the floors |
| ChangesFromV7 | Every reported figure, v7 against v8 |
| BGA\_Records | Blood gas records behind the summer steps |
| Calibrations | 2026 certificates |
| Decisions | What had to be decided, why, and what it changes |
| Keys: run\_id joins Runs, Steps, StepResults and RunResults. device\_id joins Runs and Devices. instrument\_id joins Instruments and Runs.loop through the loop column. |   |
| Teal headers are the v7 fields, unchanged in name and order. Brown headers are new in v8. |   |
| To average by bundle, use DeviceResults, or RunResults rows where vo2\_is\_device\_result (or vco2\_is\_device\_result) is Y. Do not average all runs: 17 of the 72 are repeats on the same oxygenator. |   |

**Sheet: Devices**

| device\_id | bundle | membrane\_area\_m2 | prime\_volume\_mL | build\_lot | received | serial\_2026 | shipped\_PL2291 | device\_note |
|---|---|---|---|---|---|---|---|---|
| CP-P18-001 | P18 | 1.8 | 265 | 2311 | 2024-01-22 |   |   |   |
| CP-P18-002 | P18 | 1.8 | 265 | 2311 | 2024-01-22 |   |   |   |
| CP-P18-003 | P18 | 1.8 | 265 | 2311 | 2024-01-22 | 26-2637-P18 | 2026-06-22 | Returned unit. Arrived again on PL-2291 relabeled 26-2637-P18. Same oxygenator, one row |
| CP-P18-004 | P18 | 1.8 | 265 | 2311 | 2024-01-22 |   |   |   |
| CP-P18-005 | P18 | 1.8 | 265 | 2311 | 2024-01-22 |   |   |   |
| CP-P18-006 | P18 | 1.8 | 265 | 2311 | 2024-01-22 |   |   |   |
| CP-P18-007 | P18 | 1.8 | 265 | 2404 | 2024-06-25 |   |   |   |
| CP-P18-008 | P18 | 1.8 | 265 | 2404 | 2024-06-25 |   |   |   |
| CP-P18-009 | P18 | 1.8 | 265 | 2404 | 2024-06-25 |   |   |   |
| CP-P18-010 | P18 | 1.8 | 265 | 2404 | 2024-06-25 |   |   |   |
| CP-P18-011 | P18 | 1.8 | 265 | 2501 | 2025-01-14 |   |   |   |
| CP-P18-012 | P18 | 1.8 | 265 | 2501 | 2025-01-14 |   |   |   |
| CP-P18-013 | P18 | 1.8 | 265 | 2501 | 2025-01-14 |   |   |   |
| CP-P18-014 | P18 | 1.8 | 265 | 2501 | 2025-01-14 |   |   |   |
| CP-P18-015 | P18 | 1.8 | 265 | 2512 | 2025-12-16 |   |   |   |
| CP-P18-016 | P18 | 1.8 | 265 | 2512 | 2025-12-16 |   |   |   |
| CP-X15-001 | X15 | 1.5 | 215 | 2511 | 2025-12-16 |   |   |   |
| CP-X15-002 | X15 | 1.5 | 215 | 2511 | 2025-12-16 | 26-2639-X15 | 2026-06-22 | Returned unit. Arrived again on PL-2291 relabeled 26-2639-X15. Same oxygenator, one row |
| CP-X15-003 | X15 | 1.5 | 215 | 2511 | 2025-12-16 | 26-2621-X15 | 2026-06-22 | Returned unit. Arrived again on PL-2291 relabeled 26-2621-X15. Same oxygenator, one row |
| CP-X18-001 | X18 | 1.8 | 270 | 2312 | 2024-01-22 |   |   |   |
| CP-X18-002 | X18 | 1.8 | 270 | 2312 | 2024-01-22 | 26-2644-X18 | 2026-06-22 | Returned unit. Arrived again on PL-2291 relabeled 26-2644-X18. Same oxygenator, one row |
| CP-X18-003 | X18 | 1.8 | 270 | 2405 | 2024-06-25 |   |   |   |
| CP-X18-004 | X18 | 1.8 | 270 | 2405 | 2024-06-25 |   |   |   |
| CP-X18-005 | X18 | 1.8 | 270 | 2405 | 2024-06-25 |   |   |   |
| CP-X18-006 | X18 | 1.8 | 270 | 2405 | 2024-06-25 |   |   |   |
| CP-X18-007 | X18 | 1.8 | 270 | 2405 | 2024-06-25 |   |   |   |
| CP-X18-008 | X18 | 1.8 | 270 | 2502 | 2025-01-14 |   |   |   |
| CP-X18-009 | X18 | 1.8 | 270 | 2502 | 2025-01-14 |   |   |   |
| CP-X18-010 | X18 | 1.8 | 270 | 2502 | 2025-01-14 |   |   |   |
| CP-X18-011 | X18 | 1.8 | 270 | 2502 | 2025-01-14 | 26-2629-X18 | 2026-06-22 | Returned unit. Arrived again on PL-2291 relabeled 26-2629-X18. Same oxygenator, one row |
| CP-X18-012 | X18 | 1.8 | 270 | 2502 | 2025-01-14 |   |   |   |
| CP-X18-013 | X18 | 1.8 | 270 | 2512 | 2025-12-16 |   |   |   |
| CP-X18-014 | X18 | 1.8 | 270 | 2512 | 2025-12-16 |   |   |   |
| CP-X18-015 | X18 | 1.8 | 270 | 2512 | 2025-12-16 |   |   |   |
| 26-2611-X15 | X15 | 1.5 | 215 | 2606 |   | 26-2611-X15 | 2026-06-22 |   |
| 26-2613-X15 | X15 | 1.5 | 215 | 2606 |   | 26-2613-X15 | 2026-06-22 |   |
| 26-2614-X18 | X18 | 1.8 | 270 | 2605 |   | 26-2614-X18 | 2026-06-22 |   |
| 26-2615-X15 | X15 | 1.5 | 215 | 2606 |   | 26-2615-X15 | 2026-06-22 |   |
| 26-2616-P18 | P18 | 1.8 | 265 | 2604 |   | 26-2616-P18 | 2026-06-22 | Spare, held unopened, not tested |
| 26-2617-X15 | X15 | 1.5 | 215 | 2606 |   | 26-2617-X15 | 2026-06-22 |   |
| 26-2619-P18 | P18 | 1.8 | 265 | 2604 |   | 26-2619-P18 | 2026-06-22 |   |
| 26-2620-P18 | P18 | 1.8 | 265 | 2604 |   | 26-2620-P18 | 2026-06-22 |   |
| 26-2622-X18 | X18 | 1.8 | 270 | 2605 |   | 26-2622-X18 | 2026-06-22 |   |
| 26-2623-X18 | X18 | 1.8 | 270 | 2605 |   | 26-2623-X18 | 2026-06-22 |   |
| 26-2624-P18 | P18 | 1.8 | 265 | 2604 |   | 26-2624-P18 | 2026-06-22 |   |
| 26-2625-X15 | X15 | 1.5 | 215 | 2606 |   | 26-2625-X15 | 2026-06-22 |   |
| 26-2626-X18 | X18 | 1.8 | 270 | 2605 |   | 26-2626-X18 | 2026-06-22 |   |
| 26-2628-X18 | X18 | 1.8 | 270 | 2605 |   | 26-2628-X18 | 2026-06-22 |   |
| 26-2630-P18 | P18 | 1.8 | 265 | 2604 |   | 26-2630-P18 | 2026-06-22 |   |
| 26-2632-X15 | X15 | 1.5 | 215 | 2606 |   | 26-2632-X15 | 2026-06-22 |   |
| 26-2634-X15 | X15 | 1.5 | 215 | 2606 |   | 26-2634-X15 | 2026-06-22 |   |
| 26-2636-X18 | X18 | 1.8 | 270 | 2605 |   | 26-2636-X18 | 2026-06-22 |   |
| 26-2638-X15 | X15 | 1.5 | 215 | 2606 |   | 26-2638-X15 | 2026-06-22 |   |
| 26-2641-P18 | P18 | 1.8 | 265 | 2604 |   | 26-2641-P18 | 2026-06-22 |   |
| 26-2642-X18 | X18 | 1.8 | 270 | 2605 |   | 26-2642-X18 | 2026-06-22 |   |
| 26-2643-X18 | X18 | 1.8 | 270 | 2605 |   | 26-2643-X18 | 2026-06-22 | Spare, held unopened, not tested |
| 26-2645-P18 | P18 | 1.8 | 265 | 2604 |   | 26-2645-P18 | 2026-06-22 |   |

**Sheet: Runs**

| run\_id | run\_date | loop | device\_id | blood\_bag | bag\_hb\_g\_dL | baro\_inHg | operator | start\_time | status | notes | serial\_on\_housing | baro\_station\_mmHg | baro\_station\_source | data\_note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GT-24-001 | 2024-02-13 | 1 | CP-P18-001 | BB-24044-A | 12.1 | 30.2 | Emma Hollis | 08:01 | OK |   | CP-P18-001 | 599 | Run sheet value x 25.4 x 0.7809 | Saturations in Steps are calculated from pO2, not measured |
| GT-24-002 | 2024-02-27 | 1 | CP-P18-002 | BB-24058-A | 12.1 | 30.01 | Emma Hollis | 07:57 | OK |   | CP-P18-002 | 595.2 | Run sheet value x 25.4 x 0.7809 | Saturations in Steps are calculated from pO2, not measured |
| GT-24-003 | 2024-03-12 | 1 | CP-P18-003 | BB-24072-A | 11.6 | 30.13 | Emma Hollis | 07:50 | OK |   | CP-P18-003 | 597.6 | Run sheet value x 25.4 x 0.7809 | Saturations in Steps are calculated from pO2, not measured |
| GT-24-004 | 2024-03-26 | 1 | CP-X18-001 | BB-24086-A | 12.7 | 30.1 | Emma Hollis | 07:53 | OK |   | CP-X18-001 | 597 | Run sheet value x 25.4 x 0.7809 | Saturations in Steps are calculated from pO2, not measured |
| GT-24-005 | 2024-04-09 | 1 | CP-P18-004 | BB-24100-A | 12.4 | 30.11 | Emma Hollis | 07:57 | OK |   | CP-P18-004 | 597.2 | Run sheet value x 25.4 x 0.7809 | Saturations in Steps are calculated from pO2, not measured |
| GT-24-006 | 2024-04-23 | 1 | CP-P18-005 | BB-24114-A | 11.8 | 30.19 | Emma Hollis | 07:57 | OK |   | CP-P18-005 | 598.8 | Run sheet value x 25.4 x 0.7809 | Saturations in Steps are calculated from pO2, not measured |
| GT-24-007 | 2024-05-07 | 1 | CP-X18-002 | BB-24128-A | 12 | 30.01 | Ethan Allen | 07:59 | OK |   | CP-X18-002 | 595.2 | Run sheet value x 25.4 x 0.7809 | Saturations in Steps are calculated from pO2, not measured |
| GT-24-008 | 2024-05-21 | 1 | CP-P18-006 | BB-24142-A | 12 | 30.16 | Ethan Allen | 07:57 | OK |   | CP-P18-006 | 598.2 | Run sheet value x 25.4 x 0.7809 | Saturations in Steps are calculated from pO2, not measured |
| GT-24-009 | 2024-07-09 | 1 | CP-P18-007 | BB-24191-A | 12.3 | 30.04 | Emma Hollis | 08:01 | OK |   | CP-P18-007 | 595.8 | Run sheet value x 25.4 x 0.7809 |   |
| GT-24-010 | 2024-07-16 | 1 | CP-X18-003 | BB-24198-A | 12 | 30.14 | Emma Hollis | 07:55 | OK |   | CP-X18-003 | 597.8 | Run sheet value x 25.4 x 0.7809 |   |
| GT-24-011 | 2024-07-30 | 1 | CP-P18-001 | BB-24212-A | 11.6 | 30.21 | Emma Hollis | 07:59 | OK | Device rinsed and stored wet since run 001 | CP-P18-001 | 599.2 | Run sheet value x 25.4 x 0.7809 |   |
| GT-24-012 | 2024-08-13 | 1 | CP-X18-004 | BB-24226-A | 12.1 | 30.13 | Emma Hollis | 07:56 | OK |   | CP-X18-004 | 597.6 | Run sheet value x 25.4 x 0.7809 |   |
| GT-24-013 | 2024-08-20 | 1 | CP-P18-008 | BB-24233-A | 10.8 | 29.95 | Emma Hollis | 07:51 | OK | Blood delivered late | CP-P18-008 | 594.1 | Run sheet value x 25.4 x 0.7809 |   |
| GT-24-014 | 2024-09-10 | 1 | CP-X18-005 | BB-24254-A | 12 | 29.9 | Emma Hollis | 07:58 | OK |   | CP-X18-005 | 593.1 | Run sheet value x 25.4 x 0.7809 |   |
| GT-24-015 | 2024-09-17 | 1 | CP-P18-002 | BB-24261-A | 12.5 | 30.05 | Emma Hollis | 07:55 | OK | Second run on this device | CP-P18-002 | 596 | Run sheet value x 25.4 x 0.7809 |   |
| GT-24-016 | 2024-10-01 | 1 | CP-X18-006 | BB-24275-A | 12.2 | 30.26 | Ethan Allen | 07:54 | OK |   | CP-X18-006 | 600.2 | Run sheet value x 25.4 x 0.7809 |   |
| GT-24-017 | 2024-10-15 | 1 | CP-P18-009 | BB-24289-A | 12.3 | 30.21 | Emma Hollis | 07:51 | OK |   | CP-P18-009 | 599.2 | Run sheet value x 25.4 x 0.7809 |   |
| GT-24-018 | 2024-10-29 | 1 | CP-X18-001 | BB-24303-A | 12.4 | 30.08 | Ethan Allen | 07:57 | OK |   | CP-X18-001 | 596.6 | Run sheet value x 25.4 x 0.7809 |   |
| GT-24-019 | 2024-11-12 | 1 | CP-P18-010 | BB-24317-A | 11.7 | 30.16 | Emma Hollis | 07:55 | OK |   | CP-P18-010 | 598.2 | Run sheet value x 25.4 x 0.7809 |   |
| GT-24-020 | 2024-11-19 | 1 | CP-X18-007 | BB-24324-A | 11.8 | 29.91 | Ethan Allen | 07:57 | OK |   | CP-X18-007 | 593.3 | Run sheet value x 25.4 x 0.7809 |   |
| GT-25-001 | 2025-01-28 | 1 | CP-P18-011 | BB-25028-A | 11.5 | 29.97 | Ethan Allen | 07:53 | OK |   | CP-P18-011 | 594.5 | Run sheet value x 25.4 x 0.7809 |   |
| GT-25-002 | 2025-02-18 | 1 | CP-X18-008 | BB-25049-A | 12.3 | 30.1 | Emma Hollis | 08:01 | OK |   | CP-X18-008 | 597 | Run sheet value x 25.4 x 0.7809 |   |
| GT-25-003 | 2025-03-11 | 1 | CP-P18-012 | BB-25070-A | 12.4 | 30.1 | Emma Hollis | 07:56 | OK |   | CP-P18-012 | 597 | Run sheet value x 25.4 x 0.7809 |   |
| GT-25-004 | 2025-04-08 | 1 | CP-X18-009 | BB-25098-A | 12 | 30.08 | Emma Hollis | 08:01 | OK | Pump head replaced | CP-X18-009 | 596.6 | Run sheet value x 25.4 x 0.7809 |   |
| GT-25-005 | 2025-05-06 | 1 | CP-X18-005 | BB-25126-A | 11.8 | 30.11 | Ethan Allen | 07:59 | OK |   | CP-X18-005 | 597.2 | Run sheet value x 25.4 x 0.7809 |   |
| GT-25-006 | 2025-06-03 | 1 | CP-P18-007 | BB-25154-A | 11.7 | 29.91 | Emma Hollis | 07:57 | OK | Second run on this device | CP-P18-007 | 593.3 | Run sheet value x 25.4 x 0.7809 |   |
| GT-25-007 | 2025-07-15 | 1 | CP-X18-010 | BB-25196-A | 11.5 | 29.93 | Ethan Allen | 07:52 | OK |   | CP-X18-010 | 593.7 | Run sheet value x 25.4 x 0.7809 |   |
| GT-25-008 | 2025-08-12 | 1 | CP-P18-013 | BB-25224-A | 12.5 | 30.12 | Emma Hollis | 07:55 | OK |   | CP-P18-013 | 597.4 | Run sheet value x 25.4 x 0.7809 |   |
| GT-25-009 | 2025-09-09 | 1 | CP-X18-011 | BB-25252-A | 12.2 | 30.16 | Ethan Allen | 07:54 | VOID | Loop fitting leaked at 4 L/min, blood lost. Run void. Device not at fault | CP-X18-011 | 598.2 | Run sheet value x 25.4 x 0.7809 |   |
| GT-25-010 | 2025-09-30 | 1 | CP-P18-014 | BB-25273-A | 12.7 | 30.1 | Emma Hollis | 07:55 | OK |   | CP-P18-014 | 597 | Run sheet value x 25.4 x 0.7809 |   |
| GT-25-011 | 2025-10-21 | 1 | CP-X18-012 | BB-25294-A | 12.1 | 30.06 | Emma Hollis | 07:56 | OK |   | CP-X18-012 | 596.2 | Run sheet value x 25.4 x 0.7809 |   |
| GT-25-012 | 2025-11-18 | 1 | CP-P18-009 | BB-25322-A | 12.4 | 30.02 | Emma Hollis | 07:55 | OK |   | CP-P18-009 | 595.4 | Run sheet value x 25.4 x 0.7809 |   |
| GT-26-001 | 2026-01-13 | 2 | CP-X15-001 | BB-26013-A | 12.3 | 30.24 | Ethan Allen | 07:50 | OK | First client run on loop 2 | CP-X15-001 | 599.8 | Run sheet value x 25.4 x 0.7809 |   |
| GT-26-002 | 2026-01-20 | 2 | CP-X18-013 | BB-26020-A | 11.9 | 30.1 | Ethan Allen | 07:58 | OK |   | CP-X18-013 | 597 | Run sheet value x 25.4 x 0.7809 |   |
| GT-26-003 | 2026-01-27 | 2 | CP-X15-002 | BB-26027-A | 12.2 | 30.24 | Emma Hollis | 07:53 | OK |   | CP-X15-002 | 599.8 | Run sheet value x 25.4 x 0.7809 |   |
| GT-26-004 | 2026-02-03 | 2 | CP-P18-015 | BB-26034-A | 12 | 30.22 | Emma Hollis | 07:59 | OK |   | CP-P18-015 | 599.4 | Run sheet value x 25.4 x 0.7809 |   |
| GT-26-005 | 2026-02-10 | 2 | CP-X15-003 | BB-26041-A | 12.5 | 30.09 | Emma Hollis | 07:56 | OK |   | CP-X15-003 | 596.8 | Run sheet value x 25.4 x 0.7809 |   |
| GT-26-006 | 2026-02-17 | 2 | CP-X18-014 | BB-26048-A | 12 | 30.09 | Emma Hollis | 07:51 | OK |   | CP-X18-014 | 596.8 | Run sheet value x 25.4 x 0.7809 |   |
| GT-26-007 | 2026-02-24 | 2 | CP-X15-001 | BB-26055-A | 11.8 | 30.3 | Ethan Allen | 07:59 | OK | Repeat for loop 2 commissioning | CP-X15-001 | 601 | Run sheet value x 25.4 x 0.7809 |   |
| GT-26-008 | 2026-03-03 | 2 | CP-P18-016 | BB-26062-A | 12.5 | 29.99 | Emma Hollis | 07:51 | OK |   | CP-P18-016 | 594.8 | Run sheet value x 25.4 x 0.7809 |   |
| GT-26-009 | 2026-03-10 | 2 | CP-X18-015 | BB-26069-A | 11.6 | 30.03 | Ethan Allen | 07:52 | OK |   | CP-X18-015 | 595.6 | Run sheet value x 25.4 x 0.7809 |   |
| GT-26-010 | 2026-03-17 | 2 | CP-X15-002 | BB-26076-A | 12.1 | 30.17 | Ethan Allen | 07:57 | OK |   | CP-X15-002 | 598.4 | Run sheet value x 25.4 x 0.7809 |   |
| GT-26-011 | 2026-07-07 | 1 | 26-2638-X15 | BB-26188-A | 12.2 | 29.99 | Ethan Allen | 07:56 | OK |   | 26-2638-X15 | 594.9 | BGA-1 barometer, mean of the run |   |
| GT-26-012 | 2026-07-07 | 2 | 26-2626-X18 | BB-26188-B | 11.4 | 29.99 | Emma Hollis | 08:17 | OK |   | 26-2626-X18 | 594.9 | BGA-1 barometer, mean of the run |   |
| GT-26-013 | 2026-07-09 | 1 | 26-2636-X18 | BB-26190-A | 12.5 | 29.94 | Ethan Allen | 07:55 | OK | Step 1 syringes clotted, discarded. | 26-2636-X18 | 593.5 | BGA-1 barometer, mean of the run |   |
| GT-26-014 | 2026-07-09 | 2 | CP-X15-002 | BB-26190-B | 11.6 | 29.94 | Ethan Allen | 08:24 | OK |   | 26-2639-X15 | 593.3 | BGA-1 barometer, mean of the run |   |
| GT-26-015 | 2026-07-14 | 1 | 26-2619-P18 | BB-26195-A | 12.3 | 30.18 | Ethan Allen | 07:51 | OK |   | 26-2619-P18 | 598.8 | BGA-1 barometer, mean of the run |   |
| GT-26-016 | 2026-07-14 | 2 | 26-2641-P18 | BB-26195-B | 12.3 | 30.18 | Emma Hollis | 08:25 | OK | Step 3 arterial rerun. | 26-2641-P18 | 598.8 | BGA-1 barometer, mean of the run |   |
| GT-26-017 | 2026-07-21 | 1 | 26-2625-X15 | BB-26202-A | 10.6 | 29.98 | Emma Hollis | 07:58 | OK |   | 26-2625-X15 | 594.4 | BGA-1 barometer, mean of the run |   |
| GT-26-018 | 2026-07-21 | 2 | 26-2622-X18 | BB-26202-B | 12.5 | 29.98 | Emma Hollis | 08:25 | OK | Flow probe re-seated after prime, bubble under liner. Zero OK. | 26-2622-X18 | 594.5 | BGA-1 barometer, mean of the run |   |
| GT-26-019 | 2026-07-23 | 1 | 26-2628-X18 | BB-26204-A | 12.2 | 30.16 | Emma Hollis | 07:57 | OK |   | 26-2628-X18 | 598.2 | BGA-1 barometer, mean of the run |   |
| GT-26-020 | 2026-07-23 | 2 | 26-2620-P18 | BB-26204-B | 12.3 | 30.16 | Ethan Allen | 08:19 | OK | Started late, waiting on blood. | 26-2620-P18 | 598.2 | BGA-1 barometer, mean of the run |   |
| GT-26-021 | 2026-07-28 | 1 | 26-2630-P18 | BB-26209-A | 12 | 30.15 | Emma Hollis | 08:00 | OK | Gas line fitting tightened before start. | 26-2630-P18 | 598.3 | BGA-1 barometer, mean of the run |   |
| GT-26-022 | 2026-07-28 | 2 | CP-X18-011 | BB-26209-B | 11.6 | 30.15 | Emma Hollis | 08:22 | OK |   | 26-2629-X18 | 598.6 | BGA-1 barometer, mean of the run |   |
| GT-26-023 | 2026-08-06 | 1 | 26-2642-X18 | BB-26218-A | 11.5 | 30.06 | Emma Hollis / Ethan Allen | 07:53 | OK | Shift handover 10:30, EH to EA. | 26-2642-X18 | 596 | BGA-1 barometer, mean of the run | Analyzer labels of steps 3 to 5 were swapped with GT-26-024. Put back, see Decisions 8 |
| GT-26-024 | 2026-08-06 | 2 | 26-2632-X15 | BB-26218-B | 12.6 | 30.06 | Emma Hollis / Ethan Allen | 08:19 | OK | Shift handover 10:30, EH to EA. | 26-2632-X15 | 596 | BGA-1 barometer, mean of the run | Analyzer labels of steps 3 to 5 were swapped with GT-26-023. Put back, see Decisions 8 |
| GT-26-025 | 2026-08-18 | 1 | 26-2613-X15 | BB-26230-A | 12.1 | 30.16 | Emma Hollis | 07:58 | OK | N2 bottle to deoxygenator running low by the end, changed after run. | 26-2613-X15 | 598.2 | BGA-1 barometer, mean of the run |   |
| GT-26-026 | 2026-08-18 | 2 | 26-2615-X15 | BB-26230-B | 11.5 | 30.16 | Emma Hollis | 08:17 | OK | Loop 2 back from bay 2 (floor sealing 10-14 Aug). Leveled, zeros OK. | 26-2615-X15 | 598.2 | BGA-1 barometer, mean of the run | Flow probe FP-207 read 9 % high. Corrected flow in Steps |
| GT-26-027 | 2026-08-20 | 1 | CP-P18-003 | BB-26232-A | 11.9 | 30.03 | Ethan Allen | 07:57 | OK |   | 26-2637-P18 | 595.8 | BGA-1 barometer, mean of the run |   |

… (13 more rows in the original file)

**Sheet: Steps**

| run\_id | step\_no | flow\_set\_L\_min | draw\_time | blood\_flow\_L\_min | pump\_rpm | p\_in\_mmHg | p\_out\_mmHg | t\_blood\_C | sweep\_reading | t\_gas\_C | co2\_exhaust\_pct | v\_pH | v\_pco2\_mmHg | v\_po2\_mmHg | v\_so2\_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GT-24-001 | 1 | 2 | 08:46 | 2 | 1925 | 110 | 88 | 37 | 3 | 22.6 | 4.58 | 7.342 | 44.9 | 36 | 65.1 |
| GT-24-001 | 2 | 3 | 09:47 | 2.99 | 2355 | 128 | 91 | 37.1 | 4.51 | 22.7 | 3.8 | 7.353 | 43.5 | 35.3 | 64.6 |
| GT-24-001 | 3 | 4 | 10:46 | 4 | 2739 | 144 | 90 | 37 | 5.97 | 22.7 | 3.43 | 7.334 | 46 | 36.2 | 64.8 |
| GT-24-001 | 4 | 5 | 11:50 | 5 | 3121 | 175 | 100 | 37.1 | 7.51 | 22.3 | 3.03 | 7.354 | 43.4 | 35.5 | 64.9 |
| GT-24-001 | 5 | 6 | 12:49 | 5.99 | 3517 | 203 | 106 | 37 | 8.96 | 22.6 | 2.81 | 7.355 | 43.3 | 35 | 64.3 |
| GT-24-002 | 1 | 2 | 08:42 | 2 | 1946 | 109 | 86 | 37 | 3.01 | 22.9 | 4.57 | 7.363 | 42.1 | 34.9 | 64.5 |
| GT-24-002 | 2 | 3 | 09:46 | 2.99 | 2336 | 127 | 89 | 37 | 4.5 | 22.7 | 3.95 | 7.346 | 44.2 | 34.9 | 63.4 |
| GT-24-002 | 3 | 4 | 10:47 | 4 | 2758 | 152 | 96 | 36.8 | 5.99 | 22.5 | 3.51 | 7.33 | 46.4 | 35.8 | 63.9 |
| GT-24-002 | 4 | 5 | 11:43 | 4.99 | 3128 | 171 | 97 | 37 | 7.46 | 22.8 | 3.11 | 7.344 | 44.5 | 35.1 | 63.7 |
| GT-24-002 | 5 | 6 | 12:46 | 6 | 3503 | 203 | 106 | 36.9 | 9.03 | 22.6 | 2.84 | 7.349 | 43.8 | 34.4 | 62.6 |
| GT-24-003 | 1 | 2 | 08:40 | 2 | 1948 | 108 | 86 | 37 | 3 | 21.8 | 4.59 | 7.321 | 46.6 | 35.7 | 63 |
| GT-24-003 | 2 | 3 | 09:39 | 2.99 | 2334 | 127 | 90 | 37 | 4.5 | 21.9 | 3.75 | 7.341 | 43.8 | 34.3 | 62 |
| GT-24-003 | 3 | 4 | 10:37 | 4.01 | 2715 | 150 | 96 | 37.1 | 5.99 | 21.9 | 3.28 | 7.324 | 46.1 | 35.1 | 62.2 |
| GT-24-003 | 4 | 5 | 11:39 | 5 | 3120 | 172 | 101 | 37 | 7.51 | 21.8 | 3 | 7.334 | 44.8 | 34.8 | 62.4 |
| GT-24-003 | 5 | 6 | 12:37 | 5.99 | 3521 | 195 | 102 | 37 | 9.01 | 21.8 | 2.76 | 7.326 | 45.8 | 35.5 | 63 |
| GT-24-004 | 1 | 2 | 08:41 | 2 | 2017 | 114 | 85 | 37.2 | 3 | 22.2 | 4.92 | 7.373 | 43.4 | 33.6 | 62.9 |
| GT-24-004 | 2 | 3 | 09:40 | 2.99 | 2416 | 139 | 90 | 37 | 4.51 | 22.1 | 4.09 | 7.371 | 43.7 | 33.5 | 62.6 |
| GT-24-004 | 3 | 4 | 10:40 | 4 | 2810 | 167 | 95 | 36.9 | 6.01 | 22.1 | 3.64 | 7.365 | 44.4 | 33 | 61.1 |
| GT-24-004 | 4 | 5 | 11:42 | 5.01 | 3203 | 196 | 98 | 37 | 7.48 | 21.9 | 3.34 | 7.36 | 45.1 | 34 | 62.7 |
| GT-24-004 | 5 | 6 | 12:43 | 6 | 3587 | 230 | 102 | 37 | 8.99 | 22.3 | 3.08 | 7.364 | 44.7 | 33.9 | 62.8 |
| GT-24-005 | 1 | 2 | 08:47 | 2 | 1946 | 110 | 87 | 37.1 | 3 | 21.3 | 4.58 | 7.351 | 45.8 | 34.4 | 62.9 |
| GT-24-005 | 2 | 3 | 09:47 | 2.99 | 2320 | 129 | 92 | 37.1 | 4.5 | 21.1 | 3.78 | 7.364 | 44.3 | 34 | 62.9 |
| GT-24-005 | 3 | 4 | 10:42 | 4.01 | 2725 | 152 | 96 | 36.8 | 6 | 21.4 | 3.32 | 7.346 | 46.5 | 34.7 | 62.9 |
| GT-24-005 | 4 | 5 | 11:45 | 4.99 | 3117 | 175 | 100 | 37.1 | 7.53 | 21.1 | 3.03 | 7.344 | 46.8 | 34.9 | 63.3 |
| GT-24-005 | 5 | 6 | 12:42 | 5.99 | 3521 | 200 | 102 | 37 | 8.97 | 21.1 | 2.74 | 7.369 | 43.6 | 33.9 | 63.1 |
| GT-24-006 | 1 | 2 | 08:46 | 2 | 1963 | 109 | 87 | 36.9 | 3 | 22.3 | 4.77 | 7.359 | 45.4 | 33.6 | 61.8 |
| GT-24-006 | 2 | 3 | 09:45 | 3 | 2325 | 128 | 92 | 36.9 | 4.49 | 22.3 | 3.97 | 7.37 | 44.1 | 32.4 | 60.3 |
| GT-24-006 | 3 | 4 | 10:45 | 3.99 | 2740 | 144 | 91 | 36.9 | 5.99 | 22.3 | 3.47 | 7.355 | 45.9 | 33.6 | 61.5 |
| GT-24-006 | 4 | 5 | 11:44 | 5 | 3144 | 173 | 100 | 36.9 | 7.51 | 22.4 | 3.15 | 7.359 | 45.5 | 33.2 | 61.1 |
| GT-24-006 | 5 | 6 | 12:47 | 5.99 | 3515 | 196 | 101 | 37 | 8.98 | 22.4 | 2.88 | 7.368 | 44.3 | 33.3 | 61.9 |
| GT-24-007 | 1 | 2 | 08:48 | 2 | 2008 | 115 | 85 | 36.8 | 2.98 | 21.6 | 5.08 | 7.361 | 44.4 | 34.9 | 64.3 |
| GT-24-007 | 2 | 3 | 09:49 | 3 | 2401 | 140 | 91 | 36.8 | 4.5 | 22 | 4.29 | 7.354 | 45.2 | 35.1 | 64.3 |
| GT-24-007 | 3 | 4 | 10:47 | 4 | 2796 | 167 | 96 | 36.8 | 6 | 21.7 | 3.73 | 7.353 | 45.4 | 35.5 | 64.8 |
| GT-24-007 | 4 | 5 | 11:46 | 5.01 | 3219 | 194 | 96 | 37 | 7.53 | 21.8 | 3.42 | 7.345 | 46.5 | 35.7 | 64.7 |
| GT-24-007 | 5 | 6 | 12:47 | 6.01 | 3581 | 229 | 104 | 36.8 | 8.98 | 21.4 | 3.04 | 7.369 | 43.3 | 35 | 65.1 |
| GT-24-008 | 1 | 2 | 08:44 | 2 | 1941 | 109 | 86 | 36.9 | 3 | 22.8 | 4.52 | 7.343 | 44.3 | 34.2 | 61.9 |
| GT-24-008 | 2 | 3 | 09:44 | 3 | 2346 | 127 | 88 | 37.1 | 4.5 | 22.6 | 3.74 | 7.348 | 43.6 | 34.1 | 62.1 |
| GT-24-008 | 3 | 4 | 10:46 | 4 | 2741 | 149 | 93 | 37.1 | 6.02 | 22.5 | 3.3 | 7.335 | 45.3 | 34.8 | 62.4 |
| GT-24-008 | 4 | 5 | 11:46 | 4.99 | 3122 | 174 | 100 | 37 | 7.53 | 22.4 | 2.92 | 7.334 | 45.5 | 35.7 | 63.9 |
| GT-24-008 | 5 | 6 | 12:44 | 6.01 | 3520 | 203 | 105 | 37 | 9.01 | 22.6 | 2.76 | 7.334 | 45.4 | 35 | 62.7 |
| GT-24-009 | 1 | 2 | 08:51 | 2 | 1952 | 105 | 82 | 36.9 | 2.99 | 21.6 | 4.52 | 7.34 | 47.5 | 39.4 | 63.7 |
| GT-24-009 | 2 | 3 | 09:49 | 3 | 2328 | 127 | 90 | 37 | 4.48 | 21.9 | 3.73 | 7.357 | 45.2 | 39.2 | 65.1 |
| GT-24-009 | 3 | 4 | 10:50 | 3.99 | 2745 | 152 | 97 | 36.9 | 6.01 | 22 | 3.31 | 7.356 | 45.4 | 39.3 | 65.1 |
| GT-24-009 | 4 | 5 | 11:47 | 5.01 | 3133 | 176 | 100 | 37.1 | 7.51 | 22 | 2.9 | 7.37 | 43.6 | 38.9 | 64.3 |
| GT-24-009 | 5 | 6 | 12:51 | 6 | 3529 | 200 | 101 | 37.1 | 9 | 21.9 | 2.71 | 7.359 | 44.9 | 39.7 | 64.2 |
| GT-24-010 | 1 | 2 | 08:43 | 2 | 2004 | 112 | 82 | 36.9 | 3 | 21.9 | 4.89 | 7.34 | 44.3 | 41.7 | 68.1 |
| GT-24-010 | 2 | 3 | 09:40 | 2.99 | 2399 | 138 | 89 | 36.9 | 4.48 | 21.9 | 4.03 | 7.341 | 44.3 | 40.5 | 65.3 |
| GT-24-010 | 3 | 4 | 10:45 | 4.02 | 2816 | 164 | 90 | 36.9 | 6.02 | 21.9 | 3.59 | 7.329 | 45.9 | 42.4 | 66.4 |
| GT-24-010 | 4 | 5 | 11:44 | 5 | 3184 | 197 | 99 | 36.8 | 7.51 | 21.8 | 3.26 | 7.329 | 45.8 | 41.5 | 66.3 |
| GT-24-010 | 5 | 6 | 12:44 | 6 | 3590 | 232 | 102 | 36.9 | 9 | 21.9 | 2.98 | 7.336 | 44.9 | 42.3 | 67 |
| GT-24-011 | 1 | 2 | 08:49 | 2 | 1932 | 111 | 88 | 37 | 2.98 | 23.3 | 4.62 | 7.359 | 44.5 | 38.7 | 63.2 |
| GT-24-011 | 2 | 3 | 09:45 | 2.99 | 2319 | 125 | 88 | 37 | 4.5 | 23.5 | 3.86 | 7.364 | 43.9 | 39.4 | 64.6 |
| GT-24-011 | 3 | 4 | 10:45 | 3.99 | 2736 | 149 | 95 | 36.9 | 6.01 | 23.4 | 3.36 | 7.356 | 45 | 38.9 | 63.8 |
| GT-24-011 | 4 | 5 | 11:48 | 5.01 | 3127 | 173 | 98 | 37 | 7.47 | 23.4 | 3.13 | 7.353 | 45.3 | 38.3 | 62.1 |
| GT-24-011 | 5 | 6 | 12:44 | 6.01 | 3511 | 195 | 101 | 37 | 9.01 | 23.3 | 2.81 | 7.356 | 44.9 | 38.3 | 63.8 |
| GT-24-012 | 1 | 2 | 08:43 | 1.99 | 2026 | 112 | 83 | 37 | 2.99 | 22.8 | 4.82 | 7.327 | 44.6 | 41.5 | 65.9 |
| GT-24-012 | 2 | 3 | 09:42 | 3.01 | 2399 | 136 | 88 | 37.1 | 4.5 | 22.7 | 4.05 | 7.321 | 45.4 | 41.7 | 65.6 |
| GT-24-012 | 3 | 4 | 10:46 | 4 | 2804 | 167 | 95 | 37.1 | 5.99 | 22.6 | 3.54 | 7.33 | 44.2 | 41.8 | 66 |
| GT-24-012 | 4 | 5 | 11:46 | 5 | 3195 | 196 | 98 | 37.2 | 7.5 | 22.5 | 3.23 | 7.315 | 46.2 | 42.6 | 67.3 |

… (298 more rows and more columns in the original file)

**Sheet: StepResults**

| run\_id | step\_no | vo2\_mL\_min | vco2\_mL\_min | tm014\_rev | vo2\_usable | vo2\_why\_not | vco2\_usable | vco2\_why\_not | vo2\_before\_limits\_mL\_min | vco2\_before\_limits\_mL\_min |
|---|---|---|---|---|---|---|---|---|---|---|
| GT-24-001 | 1 |   | 127.6 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 116.2 | 127.6 |
| GT-24-001 | 2 |   | 159.1 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 170.4 | 159.1 |
| GT-24-001 | 3 |   | 190.1 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 215 | 190.1 |
| GT-24-001 | 4 |   | 211.2 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 259.7 | 211.2 |
| GT-24-001 | 5 |   | 233.7 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 304.8 | 233.7 |
| GT-24-002 | 1 |   | 127.7 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 118.3 | 127.7 |
| GT-24-002 | 2 |   | 165 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 176.2 | 165 |
| GT-24-002 | 3 |   | 195.2 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 223.6 | 195.2 |
| GT-24-002 | 4 |   | 215.4 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 272.2 | 215.4 |
| GT-24-002 | 5 |   | 238 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 323 | 238 |
| GT-24-003 | 1 |   | 127.8 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 118.6 | 127.8 |
| GT-24-003 | 2 |   | 156.6 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 175.2 | 156.6 |
| GT-24-003 | 3 |   | 182.4 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 225.4 | 182.4 |
| GT-24-003 | 4 |   | 209.1 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 267.8 | 209.1 |
| GT-24-003 | 5 |   | 230.8 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 298.2 | 230.8 |
| GT-24-004 | 1 |   | 137 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 133 | 137 |
| GT-24-004 | 2 |   | 171.2 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 196.3 | 171.2 |
| GT-24-004 | 3 |   | 203.1 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 268.6 | 203.1 |
| GT-24-004 | 4 |   | 231.9 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 317.3 | 231.9 |
| GT-24-004 | 5 |   | 257 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 369.9 | 257 |
| GT-24-005 | 1 |   | 127.6 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 128.1 | 127.6 |
| GT-24-005 | 2 |   | 157.9 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 183.6 | 157.9 |
| GT-24-005 | 3 |   | 184.9 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 238.4 | 184.9 |
| GT-24-005 | 4 |   | 211.8 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 282.5 | 211.8 |
| GT-24-005 | 5 |   | 228.1 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 322.2 | 228.1 |
| GT-24-006 | 1 |   | 132.8 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 124.9 | 132.8 |
| GT-24-006 | 2 |   | 165.5 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 190.2 | 165.5 |
| GT-24-006 | 3 |   | 192.9 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 233.3 | 192.9 |
| GT-24-006 | 4 |   | 219.6 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 286.3 | 219.6 |
| GT-24-006 | 5 |   | 240.1 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 319.7 | 240.1 |
| GT-24-007 | 1 |   | 140.5 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 122.8 | 140.5 |
| GT-24-007 | 2 |   | 179.2 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 181.3 | 179.2 |
| GT-24-007 | 3 |   | 207.8 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 232.9 | 207.8 |
| GT-24-007 | 4 |   | 239.1 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 285.7 | 239.1 |
| GT-24-007 | 5 |   | 253.4 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 333.5 | 253.4 |
| GT-24-008 | 1 |   | 125.9 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 127.6 | 125.9 |
| GT-24-008 | 2 |   | 156.2 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 184.1 | 156.2 |
| GT-24-008 | 3 |   | 184.4 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 233.4 | 184.4 |
| GT-24-008 | 4 |   | 204.1 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 268.1 | 204.1 |
| GT-24-008 | 5 |   | 230.8 | D | N | Saturation calculated from pO2, not measured (no co-oximeter before 2024-06-11) | Y |   | 316.1 | 230.8 |
| GT-24-009 | 1 | 121.8 | 125.4 | D | Y |   | Y |   | 121.8 | 125.4 |
| GT-24-009 | 2 | 165.9 | 155.1 | D | Y |   | Y |   | 165.9 | 155.1 |
| GT-24-009 | 3 | 206.7 | 184.7 | D | Y |   | Y |   | 206.7 | 184.7 |
| GT-24-009 | 4 | 249.8 | 202.2 | D | Y |   | Y |   | 249.8 | 202.2 |
| GT-24-009 | 5 | 277.6 | 226.4 | D | Y |   | Y |   | 277.6 | 226.4 |
| GT-24-010 | 1 | 110.4 | 136.2 | D | Y |   | Y |   | 110.4 | 136.2 |
| GT-24-010 | 2 | 173.2 | 167.6 | D | Y |   | Y |   | 173.2 | 167.6 |
| GT-24-010 | 3 | 219.5 | 200.6 | D | Y |   | Y |   | 219.5 | 200.6 |
| GT-24-010 | 4 | 264.9 | 227.3 | D | Y |   | Y |   | 264.9 | 227.3 |
| GT-24-010 | 5 | 302.8 | 248.9 | D | Y |   | Y |   | 302.8 | 248.9 |
| GT-24-011 | 1 | 116.6 | 127.8 | D | Y |   | Y |   | 116.6 | 127.8 |
| GT-24-011 | 2 | 159.7 | 161.2 | D | Y |   | Y |   | 159.7 | 161.2 |
| GT-24-011 | 3 | 205.8 | 187.5 | D | Y |   | Y |   | 205.8 | 187.5 |
| GT-24-011 | 4 | 251.8 | 217 | D | Y |   | Y |   | 251.8 | 217 |
| GT-24-011 | 5 | 271.7 | 235 | D | Y |   | Y |   | 271.7 | 235 |
| GT-24-012 | 1 | 117.8 | 133.8 | D | Y |   | Y |   | 117.8 | 133.8 |
| GT-24-012 | 2 | 174.6 | 169.2 | D | Y |   | Y |   | 174.6 | 169.2 |
| GT-24-012 | 3 | 222.3 | 196.8 | D | Y |   | Y |   | 222.3 | 196.8 |
| GT-24-012 | 4 | 263.2 | 224.9 | D | Y |   | Y |   | 263.2 | 224.9 |

… (298 more rows in the original file)

**Sheet: RunResults**

| run\_id | vo2\_at\_5\_mL\_min | vco2\_at\_5\_mL\_min | tm014\_rev | reported\_to\_client | device\_id | bundle | vo2\_usable | vo2\_why\_not | vo2\_from | vo2\_is\_device\_result | vco2\_usable | vco2\_why\_not | vco2\_from | vco2\_is\_device\_result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GT-24-001 |   | 211.2 | D | Y | CP-P18-001 | P18 | N | Saturation was calculated from pO2, not measured. BGA-1 had no co-oximeter until 2024-06-11 |   | N | Y |   | Step 4 | Y |
| GT-24-002 |   | 215.4 | D | Y | CP-P18-002 | P18 | N | Saturation was calculated from pO2, not measured. BGA-1 had no co-oximeter until 2024-06-11 |   | N | Y |   | Step 4 | Y |
| GT-24-003 |   | 209.1 | D | Y | CP-P18-003 | P18 | N | Saturation was calculated from pO2, not measured. BGA-1 had no co-oximeter until 2024-06-11 |   | N | Y |   | Step 4 | Y |
| GT-24-004 |   | 231.9 | D | Y | CP-X18-001 | X18 | N | Saturation was calculated from pO2, not measured. BGA-1 had no co-oximeter until 2024-06-11 |   | N | Y |   | Step 4 | Y |
| GT-24-005 |   | 211.8 | D | Y | CP-P18-004 | P18 | N | Saturation was calculated from pO2, not measured. BGA-1 had no co-oximeter until 2024-06-11 |   | N | Y |   | Step 4 | Y |
| GT-24-006 |   | 219.6 | D | Y | CP-P18-005 | P18 | N | Saturation was calculated from pO2, not measured. BGA-1 had no co-oximeter until 2024-06-11 |   | N | Y |   | Step 4 | Y |
| GT-24-007 |   | 239.1 | D | Y | CP-X18-002 | X18 | N | Saturation was calculated from pO2, not measured. BGA-1 had no co-oximeter until 2024-06-11 |   | N | Y |   | Step 4 | Y |
| GT-24-008 |   | 204.1 | D | Y | CP-P18-006 | P18 | N | Saturation was calculated from pO2, not measured. BGA-1 had no co-oximeter until 2024-06-11 |   | N | Y |   | Step 4 | Y |
| GT-24-009 | 249.8 | 202.2 | D | Y | CP-P18-007 | P18 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-24-010 | 264.9 | 227.3 | D | Y | CP-X18-003 | X18 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-24-011 | 251.8 | 217 | D | Y | CP-P18-001 | P18 | Y |   | Step 4 | Y | Y |   | Step 4 | N |
| GT-24-012 | 263.2 | 224.9 | D | Y | CP-X18-004 | X18 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-24-013 |   | 216.1 | D | Y | CP-P18-008 | P18 | N | Blood hemoglobin 10.6 to 10.8 g/dL at every step. Limit is 11.0 to 13.0 |   | N | Y |   | Step 4 | Y |
| GT-24-014 | 270.1 | 219.2 | D | Y | CP-X18-005 | X18 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-24-015 | 236.7 | 214.3 | D | Y | CP-P18-002 | P18 | Y |   | Step 4 | Y | Y |   | Step 4 | N |
| GT-24-016 | 283.3 | 231.3 | D | Y | CP-X18-006 | X18 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-24-017 | 246.4 | 211.8 | D | Y | CP-P18-009 | P18 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-24-018 | 292.4 | 230 | D | Y | CP-X18-001 | X18 | Y |   | Step 4 | Y | Y |   | Step 4 | N |
| GT-24-019 | 223.5 | 210 | D | Y | CP-P18-010 | P18 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-24-020 | 285.1 | 230.4 | D | Y | CP-X18-007 | X18 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-25-001 | 241.6 | 209.8 | D | Y | CP-P18-011 | P18 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-25-002 | 291.1 | 235.6 | D | Y | CP-X18-008 | X18 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-25-003 | 253 | 215 | D | Y | CP-P18-012 | P18 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-25-004 | 269.1 | 221.5 | D | Y | CP-X18-009 | X18 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-25-005 | 269 | 220 | D | Y | CP-X18-005 | X18 | Y |   | Step 4 | N | Y |   | Step 4 | N |
| GT-25-006 | 254.1 | 202.9 | D | Y | CP-P18-007 | P18 | Y |   | Step 4 | N | Y |   | Step 4 | N |
| GT-25-007 | 254 | 222.1 | D | Y | CP-X18-010 | X18 | Y |   | Interpolated between steps 3 and 5 | Y | Y |   | Step 4 | Y |
| GT-25-008 | 233.1 | 215.5 | D | Y | CP-P18-013 | P18 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-25-009 |   |   | D | N | CP-X18-011 | X18 | N | Run void. Loop fitting leaked, blood lost |   | N | N | Run void. Loop fitting leaked, blood lost |   | N |
| GT-25-010 | 254.8 | 214.8 | D | Y | CP-P18-014 | P18 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-25-011 | 265.7 | 224.4 | D | Y | CP-X18-012 | X18 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-25-012 | 237 | 208.3 | D | Y | CP-P18-009 | P18 | Y |   | Step 4 | N | Y |   | Step 4 | N |
| GT-26-001 | 253.8 | 185.6 | D | Y | CP-X15-001 | X15 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-26-002 | 282.9 | 229.4 | D | Y | CP-X18-013 | X18 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-26-003 | 253.6 | 180.5 | D | Y | CP-X15-002 | X15 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-26-004 | 249.3 | 206.3 | D | Y | CP-P18-015 | P18 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-26-005 | 267.3 | 188.2 | D | Y | CP-X15-003 | X15 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-26-006 | 256.5 | 223.5 | D | Y | CP-X18-014 | X18 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-26-007 | 263.7 | 183.3 | D | Y | CP-X15-001 | X15 | Y |   | Step 4 | N | Y |   | Step 4 | N |
| GT-26-008 | 224.8 | 204.7 | D | Y | CP-P18-016 | P18 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-26-009 | 280.1 | 218.1 | D | Y | CP-X18-015 | X18 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-26-010 | 250.7 | 179.3 | D | Y | CP-X15-002 | X15 | Y |   | Step 4 | N | Y |   | Step 4 | N |
| GT-26-011 | 271.3 | 186.4 | D | Y | 26-2638-X15 | X15 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-26-012 | 263.9 | 232.7 | D | Y | 26-2626-X18 | X18 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-26-013 | 275.5 | 224.2 | D | Y | 26-2636-X18 | X18 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-26-014 | 262.5 | 179.6 | D | Y | CP-X15-002 | X15 | Y |   | Step 4 | N | Y |   | Step 4 | N |
| GT-26-015 | 221 | 208.2 | D | Y | 26-2619-P18 | P18 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-26-016 | 255.7 | 210.8 | D | Y | 26-2641-P18 | P18 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-26-017 |   | 192.4 | D | Y | 26-2625-X15 | X15 | N | Blood hemoglobin 10.6 g/dL at every step. Limit is 11.0 to 13.0 |   | N | Y |   | Step 4 | Y |
| GT-26-018 | 286.6 | 230.3 | D | Y | 26-2622-X18 | X18 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-26-019 | 300.4 | 231.8 | D | Y | 26-2628-X18 | X18 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-26-020 | 253.7 | 212.5 | D | Y | 26-2620-P18 | P18 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-26-021 | 235.9 | 205.4 | D | Y | 26-2630-P18 | P18 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-26-022 | 281.9 | 218.7 | D | Y | CP-X18-011 | X18 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-26-023 | 271.7 | 215 | D | Y | 26-2642-X18 | X18 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-26-024 | 272.9 | 191.8 | D | Y | 26-2632-X15 | X15 | Y |   | Step 4 | Y | Y |   | Step 4 | Y |
| GT-26-025 |   | 187.7 | D | Y | 26-2613-X15 | X15 | N | Inlet saturation too low at steps 4 and 5 (57.9 and 56.1 %, limit 60 to 70). No usable step at or above 5 L/min |   | N | Y |   | Step 4 | Y |
| GT-26-026 | 263.1 | 189.4 | D | Y | 26-2615-X15 | X15 | Y |   | Interpolated between steps 4 and 5 | Y | Y |   | Interpolated between steps 4 and 5 | Y |
| GT-26-027 | 217.3 | 206.5 | D | Y | CP-P18-003 | P18 | Y |   | Step 4 | Y | Y |   | Step 4 | N |

… (13 more rows in the original file)

**Sheet: Instruments**

| instrument\_id | description | loop | reads\_in | in\_service | notes | v8\_note |
|---|---|---|---|---|---|---|
| FP-112 | Clamp-on blood flow probe, 3/8 in | 1 | L/min | 2021-09 | Used on loop 1 from first run | In tolerance 2026-02-20 and 2026-09-29 |
| MFC-1 | Thermal mass flow controller, O2 sweep | 1 | SLPM | 2021-09 | Factory range 0-15 SLPM. Reference conditions 70 F, 14.7 psia | Converted to 0 C, 760 mmHg with factor 0.9283 (v7 used the reading directly) |
| CDX-1 | Exhaust CO2 analyzer, infrared, on dried sample line | 1 | % by volume | 2022-03 |   | In tolerance 2026-06-25 |
| FP-207 | Clamp-on blood flow probe, 3/8 in | 2 | mL/min | 2025-12 | Loop 2 pump holds the flow set point from this probe | In tolerance 2026-03-24. Read 9 % high on 2026-09-29. Runs from 2026-08-18 corrected, see Decisions 6 |
| TGM-2 | Dry gas meter with pulse output, O2 sweep | 2 | L/min | 2025-12 | Volume as metered. Outlet at room pressure. Gas temperature from t\_gas | Converted with room pressure and gas temperature (v7 used the sea-level barometer value) |
| CDX-2 | Exhaust CO2 analyzer, infrared, on dried sample line | 2 | % by volume | 2025-12 |   | In tolerance 2026-06-25 |
| BGA-1 | Blood gas analyzer, 37 C | 1 and 2 | mmHg, %, g/dL | 2021-09 | Co-oximetry module fitted 2024-06-11. Shared with other projects | Saturation was calculated from pO2 until 2024-06-11. Clock one hour slow in the summer export |
| HBM-1 | Benchtop hemoglobin photometer | 1 and 2 | g/dL | 2021-09 | Bag check at receipt only |   |

**Sheet: Dictionary**

| table | field | meaning | unit |
|---|---|---|---|
| Devices | device\_id | Serial number on the housing label when the unit was first received |   |
| Devices | bundle | P18 parallel wound 1.8 m2, X18 cross wound 1.8 m2, X15 cross wound 1.5 m2 |   |
| Runs | bag\_hb\_g\_dL | Hemoglobin of the blood bag at receipt, HBM-1 | g/dL |
| Runs | baro\_inHg | Barometer reading from the run sheet. Airport value corrected to sea level, not room pressure | inHg |
| Runs | status | OK or VOID |   |
| Steps | flow\_set\_L\_min | Blood flow set point | L/min |
| Steps | draw\_time | Time the V and A syringes were drawn | local time |
| Steps | blood\_flow\_L\_min | Mean of the five one-minute readings ending at the draw | L/min |
| Steps | pump\_rpm | As above | rpm |
| Steps | p\_in\_mmHg, p\_out\_mmHg | Blood pressure before and after the device, as above | mmHg |
| Steps | t\_blood\_C | As above | C |
| Steps | sweep\_reading | Sweep gas flow as read from the loop instrument, as above | see Instruments |
| Steps | t\_gas\_C | Gas temperature at the sweep meter | C |
| Steps | co2\_exhaust\_pct | CO2 in dried exhaust gas, as above | % by volume |
| Steps | v\_... | Sample from the device blood inlet, BGA-1 |   |
| Steps | a\_... | Sample from the device blood outlet, BGA-1 |   |
| Steps | so2\_pct | Oxygen saturation as reported by BGA-1. Calculated from pO2 before 2024-06-11, measured after. See so2\_source | % |
| Steps | hb\_g\_dL | Total hemoglobin, BGA-1 | g/dL |
| Steps | be\_mmol\_L | Base excess, BGA-1 | mmol/L |
| StepResults | vo2\_mL\_min | Oxygen transfer, TM-014 Rev D. Blank if the step is not usable | mL/min |
| StepResults | vco2\_mL\_min | Carbon dioxide transfer, TM-014 Rev D, at 0 C, 760 mmHg, dry. Blank if the step is not usable | mL/min |
| RunResults | vo2\_at\_5\_mL\_min | Oxygen transfer at 5 L/min blood flow. Blank if not usable | mL/min |
| RunResults | vco2\_at\_5\_mL\_min | Carbon dioxide transfer at 5 L/min blood flow. Blank if not usable | mL/min |
| RunResults | reported\_to\_client | Y if the figure has been sent to Corvane |   |
| Devices | serial\_2026 | Serial number on the 2026 label, from packing list PL-2291 |   |
| Devices | shipped\_PL2291 | Date Corvane shipped the unit on PL-2291 |   |
| Devices | device\_note | Returned units and spares |   |
| Runs | serial\_on\_housing | Serial number as written on the run sheet |   |
| Runs | baro\_station\_mmHg | True room pressure | mmHg |
| Runs | baro\_station\_source | How room pressure was obtained |   |
| Runs | data\_note | Corrections and gaps that affect the run |   |
| Steps | blood\_flow\_corrected\_L\_min | Blood flow used in the calculation. Equals blood\_flow\_L\_min unless flow\_correction is filled | L/min |
| Steps | flow\_correction | Correction and its reason |   |
| Steps | sweep\_stp\_L\_min | Sweep gas flow at 0 C, 760 mmHg, dry | L/min |
| Steps | so2\_source | measured, calculated (from pO2) or not reported |   |
| Steps | step\_note | Missing, rerun or relabeled samples |   |
| StepResults | tm014\_rev | TM-014 revision used. D throughout v8 |   |
| StepResults | vo2\_usable, vco2\_usable | Y if the step is within TM-014 section 6 |   |
| StepResults | vo2\_why\_not, vco2\_why\_not | Reason if N |   |
| StepResults | vo2\_before\_limits\_mL\_min, vco2\_before\_limits\_mL\_min | Same calculation before the usable-step limits. For information. Do not use where usable is N | mL/min |
| RunResults | tm014\_rev | TM-014 revision used. D throughout v8 |   |
| RunResults | device\_id, bundle | Repeated from Runs and Devices |   |
| RunResults | vo2\_usable, vco2\_usable | Y if the run has a usable result at 5 L/min |   |
| RunResults | vo2\_why\_not, vco2\_why\_not | Reason if N |   |
| RunResults | vo2\_from, vco2\_from | Step used, or steps interpolated between |   |
| RunResults | vo2\_is\_device\_result, vco2\_is\_device\_result | Y if this run supplies the result for its device. Average only these |   |
| Instruments | v8\_note | Calibration state and conversion used in v8 |   |
| DeviceResults | all | One row per oxygenator. First usable result at 5 L/min and the run it came from | mL/min |
| BundleSummary | all | Device counts, mean, SD and range per bundle against the Corvane floors. v7\_ columns are plain averages of the v7 runs | mL/min |
| ChangesFromV7 | all | v7 and v8 result for each run already reported, with the reason | mL/min |
| BGA\_Records | all | Every CVP-GT record in the summer BGA-1 export. used = Y is the record in Steps |   |
| BGA\_Records | so2\_calculated\_pct | Saturation the analyzer calculates from pO2. Not used | % |
| Calibrations | all | 2026 calibration certificates |   |
| Decisions | all | Judgments made in v8, with evidence and effect |   |

**Sheet: ChangeLog**

| version | date | by | change |
|---|---|---|---|
| v1 | 2024-06-03 | S. Grant | First issue. Runs GT-24-001 to 008. |
| v2 | 2024-09-20 | S. Grant | Added GT-24-009 to 015. |
| v3 | 2024-12-06 | S. Grant | Added GT-24-016 to 020. |
| v4 | 2025-07-22 | S. Grant | Added GT-25-001 to 007. New runs calculated to TM-014 Rev C. |
| v5 | 2025-12-02 | S. Grant | Added GT-25-008 to 012. GT-25-009 entered as VOID. |
| v6 | 2026-02-26 | S. Grant | Added GT-26-001 to 007 (loop 2). |
| v7 | 2026-03-27 | S. Grant | Added GT-26-008 to 010. |
| v8 | 2026-10-16 | L. Reynolds | Added GT-26-011 to 040 and the oxygenators on PL-2291. |
| v8 | 2026-10-16 | L. Reynolds | All runs recalculated and screened to TM-014 Rev D. 41 reported CO2 results change. 21 reported oxygen results change, 9 of them withdrawn. See ChangesFromV7. |
| v8 | 2026-10-16 | L. Reynolds | GT-26-026, 028, 030, 032, 034, 036, 038, 040: blood flow corrected for FP-207 (CR-26-048). Readings kept. |
| v8 | 2026-10-16 | L. Reynolds | GT-26-023 and 024: sample labels of steps 3 to 5 put back. |
| v8 | 2026-10-16 | L. Reynolds | Fields added to the right of the v7 fields. Tables added: DeviceResults, BundleSummary, ChangesFromV7, BGA\_Records, Calibrations, Decisions. |

**Sheet: DeviceResults**

| device\_id | serial\_2026 | bundle | build\_lot | n\_runs | runs | vo2\_at\_5\_mL\_min | vo2\_run\_id | vco2\_at\_5\_mL\_min | vco2\_run\_id |
|---|---|---|---|---|---|---|---|---|---|
| CP-P18-001 |   | P18 | 2311 | 2 | GT-24-001, GT-24-011 | 251.8 | GT-24-011 | 211.2 | GT-24-001 |
| CP-P18-002 |   | P18 | 2311 | 2 | GT-24-002, GT-24-015 | 236.7 | GT-24-015 | 215.4 | GT-24-002 |
| CP-P18-003 | 26-2637-P18 | P18 | 2311 | 2 | GT-24-003, GT-26-027 | 217.3 | GT-26-027 | 209.1 | GT-24-003 |
| CP-P18-004 |   | P18 | 2311 | 1 | GT-24-005 |   |   | 211.8 | GT-24-005 |
| CP-P18-005 |   | P18 | 2311 | 1 | GT-24-006 |   |   | 219.6 | GT-24-006 |
| CP-P18-006 |   | P18 | 2311 | 1 | GT-24-008 |   |   | 204.1 | GT-24-008 |
| CP-P18-007 |   | P18 | 2404 | 2 | GT-24-009, GT-25-006 | 249.8 | GT-24-009 | 202.2 | GT-24-009 |
| CP-P18-008 |   | P18 | 2404 | 1 | GT-24-013 |   |   | 216.1 | GT-24-013 |
| CP-P18-009 |   | P18 | 2404 | 2 | GT-24-017, GT-25-012 | 246.4 | GT-24-017 | 211.8 | GT-24-017 |
| CP-P18-010 |   | P18 | 2404 | 1 | GT-24-019 | 223.5 | GT-24-019 | 210 | GT-24-019 |
| CP-P18-011 |   | P18 | 2501 | 1 | GT-25-001 | 241.6 | GT-25-001 | 209.8 | GT-25-001 |
| CP-P18-012 |   | P18 | 2501 | 1 | GT-25-003 | 253 | GT-25-003 | 215 | GT-25-003 |
| CP-P18-013 |   | P18 | 2501 | 1 | GT-25-008 | 233.1 | GT-25-008 | 215.5 | GT-25-008 |
| CP-P18-014 |   | P18 | 2501 | 1 | GT-25-010 | 254.8 | GT-25-010 | 214.8 | GT-25-010 |
| CP-P18-015 |   | P18 | 2512 | 1 | GT-26-004 | 249.3 | GT-26-004 | 206.3 | GT-26-004 |
| CP-P18-016 |   | P18 | 2512 | 1 | GT-26-008 | 224.8 | GT-26-008 | 204.7 | GT-26-008 |
| CP-X15-001 |   | X15 | 2511 | 2 | GT-26-001, GT-26-007 | 253.8 | GT-26-001 | 185.6 | GT-26-001 |
| CP-X15-002 | 26-2639-X15 | X15 | 2511 | 3 | GT-26-003, GT-26-010, GT-26-014 | 253.6 | GT-26-003 | 180.5 | GT-26-003 |
| CP-X15-003 | 26-2621-X15 | X15 | 2511 | 2 | GT-26-005, GT-26-038 | 267.3 | GT-26-005 | 188.2 | GT-26-005 |
| CP-X18-001 |   | X18 | 2312 | 2 | GT-24-004, GT-24-018 | 292.4 | GT-24-018 | 231.9 | GT-24-004 |
| CP-X18-002 | 26-2644-X18 | X18 | 2312 | 2 | GT-24-007, GT-26-035 | 254.6 | GT-26-035 | 239.1 | GT-24-007 |
| CP-X18-003 |   | X18 | 2405 | 1 | GT-24-010 | 264.9 | GT-24-010 | 227.3 | GT-24-010 |
| CP-X18-004 |   | X18 | 2405 | 1 | GT-24-012 | 263.2 | GT-24-012 | 224.9 | GT-24-012 |
| CP-X18-005 |   | X18 | 2405 | 2 | GT-24-014, GT-25-005 | 270.1 | GT-24-014 | 219.2 | GT-24-014 |
| CP-X18-006 |   | X18 | 2405 | 1 | GT-24-016 | 283.3 | GT-24-016 | 231.3 | GT-24-016 |
| CP-X18-007 |   | X18 | 2405 | 1 | GT-24-020 | 285.1 | GT-24-020 | 230.4 | GT-24-020 |
| CP-X18-008 |   | X18 | 2502 | 1 | GT-25-002 | 291.1 | GT-25-002 | 235.6 | GT-25-002 |
| CP-X18-009 |   | X18 | 2502 | 1 | GT-25-004 | 269.1 | GT-25-004 | 221.5 | GT-25-004 |
| CP-X18-010 |   | X18 | 2502 | 1 | GT-25-007 | 254 | GT-25-007 | 222.1 | GT-25-007 |
| CP-X18-011 | 26-2629-X18 | X18 | 2502 | 2 | GT-25-009, GT-26-022 | 281.9 | GT-26-022 | 218.7 | GT-26-022 |
| CP-X18-012 |   | X18 | 2502 | 1 | GT-25-011 | 265.7 | GT-25-011 | 224.4 | GT-25-011 |
| CP-X18-013 |   | X18 | 2512 | 1 | GT-26-002 | 282.9 | GT-26-002 | 229.4 | GT-26-002 |
| CP-X18-014 |   | X18 | 2512 | 1 | GT-26-006 | 256.5 | GT-26-006 | 223.5 | GT-26-006 |
| CP-X18-015 |   | X18 | 2512 | 1 | GT-26-009 | 280.1 | GT-26-009 | 218.1 | GT-26-009 |
| 26-2611-X15 | 26-2611-X15 | X15 | 2606 | 1 | GT-26-028 | 276 | GT-26-028 | 191.2 | GT-26-028 |
| 26-2613-X15 | 26-2613-X15 | X15 | 2606 | 1 | GT-26-025 |   |   | 187.7 | GT-26-025 |
| 26-2614-X18 | 26-2614-X18 | X18 | 2605 | 1 | GT-26-030 | 285.9 | GT-26-030 | 221.8 | GT-26-030 |
| 26-2615-X15 | 26-2615-X15 | X15 | 2606 | 2 | GT-26-026, GT-26-039 | 263.1 | GT-26-026 | 189.4 | GT-26-026 |
| 26-2616-P18 | 26-2616-P18 | P18 | 2604 | 0 |   |   |   |   |   |
| 26-2617-X15 | 26-2617-X15 | X15 | 2606 | 1 | GT-26-033 |   |   | 191.9 | GT-26-033 |
| 26-2619-P18 | 26-2619-P18 | P18 | 2604 | 2 | GT-26-015, GT-26-040 | 221 | GT-26-015 | 208.2 | GT-26-015 |
| 26-2620-P18 | 26-2620-P18 | P18 | 2604 | 1 | GT-26-020 | 253.7 | GT-26-020 | 212.5 | GT-26-020 |
| 26-2622-X18 | 26-2622-X18 | X18 | 2605 | 1 | GT-26-018 | 286.6 | GT-26-018 | 230.3 | GT-26-018 |
| 26-2623-X18 | 26-2623-X18 | X18 | 2605 | 1 | GT-26-029 | 284.5 | GT-26-029 | 226.2 | GT-26-029 |
| 26-2624-P18 | 26-2624-P18 | P18 | 2604 | 1 | GT-26-031 | 253.7 | GT-26-031 | 215.4 | GT-26-031 |
| 26-2625-X15 | 26-2625-X15 | X15 | 2606 | 1 | GT-26-017 |   |   | 192.4 | GT-26-017 |
| 26-2626-X18 | 26-2626-X18 | X18 | 2605 | 1 | GT-26-012 | 263.9 | GT-26-012 | 232.7 | GT-26-012 |
| 26-2628-X18 | 26-2628-X18 | X18 | 2605 | 2 | GT-26-019, GT-26-036 | 300.4 | GT-26-019 | 231.8 | GT-26-019 |
| 26-2630-P18 | 26-2630-P18 | P18 | 2604 | 1 | GT-26-021 | 235.9 | GT-26-021 | 205.4 | GT-26-021 |
| 26-2632-X15 | 26-2632-X15 | X15 | 2606 | 1 | GT-26-024 | 272.9 | GT-26-024 | 191.8 | GT-26-024 |
| 26-2634-X15 | 26-2634-X15 | X15 | 2606 | 1 | GT-26-032 |   |   |   |   |
| 26-2636-X18 | 26-2636-X18 | X18 | 2605 | 1 | GT-26-013 | 275.5 | GT-26-013 | 224.2 | GT-26-013 |
| 26-2638-X15 | 26-2638-X15 | X15 | 2606 | 2 | GT-26-011, GT-26-034 | 271.3 | GT-26-011 | 186.4 | GT-26-011 |
| 26-2641-P18 | 26-2641-P18 | P18 | 2604 | 1 | GT-26-016 | 255.7 | GT-26-016 | 210.8 | GT-26-016 |
| 26-2642-X18 | 26-2642-X18 | X18 | 2605 | 1 | GT-26-023 | 271.7 | GT-26-023 | 215 | GT-26-023 |
| 26-2643-X18 | 26-2643-X18 | X18 | 2605 | 0 |   |   |   |   |   |
| 26-2645-P18 | 26-2645-P18 | P18 | 2604 | 1 | GT-26-037 | 250.8 | GT-26-037 | 210.5 | GT-26-037 |

**Sheet: BundleSummary**

| bundle | membrane\_area\_m2 | prime\_volume\_mL | devices\_tested | vo2\_devices | vo2\_mean\_mL\_min | vo2\_sd\_mL\_min | vo2\_min\_mL\_min | vo2\_max\_mL\_min | vo2\_floor\_mL\_min | vo2\_mean\_meets\_floor | vo2\_eight\_devices | vco2\_devices | vco2\_mean\_mL\_min | vco2\_sd\_mL\_min | vco2\_min\_mL\_min |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P18 | 1.8 | 265 | 22 | 18 | 241.8 | 13 | 217.3 | 255.7 | 245 | N | Y | 22 | 210.9 | 4.5 | 202.2 |
| X18 | 1.8 | 270 | 22 | 22 | 275.6 | 13 | 254 | 300.4 | 245 | Y | Y | 22 | 226.3 | 6.2 | 215 |
| X15 | 1.5 | 215 | 11 | 7 | 265.4 | 9 | 253.6 | 276 | 245 | Y | N | 10 | 188.5 | 3.7 | 180.5 |

… (more columns in the original file)

**Sheet: ChangesFromV7**

| run\_id | device\_id | bundle | loop | v7\_tm014\_rev | v7\_vo2\_at\_5\_mL\_min | v8\_vo2\_at\_5\_mL\_min | vo2\_change\_mL\_min | vo2\_change\_pct | vo2\_reason | v7\_vco2\_at\_5\_mL\_min | v8\_vco2\_at\_5\_mL\_min | vco2\_change\_mL\_min | vco2\_change\_pct | vco2\_reason |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GT-24-001 | CP-P18-001 | P18 | 1 | B | 252.7 |   |   |   | Withdrawn. Saturation was calculated from pO2, not measured. BGA-1 had no co-oximeter until 2024-06-11 | 227.6 | 211.2 | -16.4 | -7.2 | Sweep gas restated from 70 F to 0 C |
| GT-24-002 | CP-P18-002 | P18 | 1 | B | 264.8 |   |   |   | Withdrawn. Saturation was calculated from pO2, not measured. BGA-1 had no co-oximeter until 2024-06-11 | 232 | 215.4 | -16.6 | -7.2 | Sweep gas restated from 70 F to 0 C |
| GT-24-003 | CP-P18-003 | P18 | 1 | B | 260.8 |   |   |   | Withdrawn. Saturation was calculated from pO2, not measured. BGA-1 had no co-oximeter until 2024-06-11 | 225.3 | 209.1 | -16.2 | -7.2 | Sweep gas restated from 70 F to 0 C |
| GT-24-004 | CP-X18-001 | X18 | 1 | B | 304.2 |   |   |   | Withdrawn. Saturation was calculated from pO2, not measured. BGA-1 had no co-oximeter until 2024-06-11 | 249.8 | 231.9 | -17.9 | -7.2 | Sweep gas restated from 70 F to 0 C |
| GT-24-005 | CP-P18-004 | P18 | 1 | B | 275.8 |   |   |   | Withdrawn. Saturation was calculated from pO2, not measured. BGA-1 had no co-oximeter until 2024-06-11 | 228.2 | 211.8 | -16.4 | -7.2 | Sweep gas restated from 70 F to 0 C |
| GT-24-006 | CP-P18-005 | P18 | 1 | B | 279.5 |   |   |   | Withdrawn. Saturation was calculated from pO2, not measured. BGA-1 had no co-oximeter until 2024-06-11 | 236.6 | 219.6 | -17 | -7.2 | Sweep gas restated from 70 F to 0 C |
| GT-24-007 | CP-X18-002 | X18 | 1 | B | 273.9 |   |   |   | Withdrawn. Saturation was calculated from pO2, not measured. BGA-1 had no co-oximeter until 2024-06-11 | 257.5 | 239.1 | -18.4 | -7.1 | Sweep gas restated from 70 F to 0 C |
| GT-24-008 | CP-P18-006 | P18 | 1 | B | 261.1 |   |   |   | Withdrawn. Saturation was calculated from pO2, not measured. BGA-1 had no co-oximeter until 2024-06-11 | 219.9 | 204.1 | -15.8 | -7.2 | Sweep gas restated from 70 F to 0 C |
| GT-24-009 | CP-P18-007 | P18 | 1 | B | 244.2 | 249.8 | 5.6 | 2.3 | Dissolved oxygen term added | 217.8 | 202.2 | -15.6 | -7.2 | Sweep gas restated from 70 F to 0 C |
| GT-24-010 | CP-X18-003 | X18 | 1 | B | 252.5 | 264.9 | 12.4 | 4.9 | Dissolved oxygen term added | 244.8 | 227.3 | -17.5 | -7.1 | Sweep gas restated from 70 F to 0 C |
| GT-24-011 | CP-P18-001 | P18 | 1 | B | 245.9 | 251.8 | 5.9 | 2.4 | Dissolved oxygen term added | 233.8 | 217 | -16.8 | -7.2 | Sweep gas restated from 70 F to 0 C |
| GT-24-012 | CP-X18-004 | X18 | 1 | B | 251.4 | 263.2 | 11.8 | 4.7 | Dissolved oxygen term added | 242.2 | 224.9 | -17.3 | -7.1 | Sweep gas restated from 70 F to 0 C |
| GT-24-013 | CP-P18-008 | P18 | 1 | B | 219.2 |   |   |   | Withdrawn. Blood hemoglobin 10.6 to 10.8 g/dL at every step. Limit is 11.0 to 13.0 | 232.8 | 216.1 | -16.7 | -7.2 | Sweep gas restated from 70 F to 0 C |
| GT-24-014 | CP-X18-005 | X18 | 1 | B | 257.8 | 270.1 | 12.3 | 4.8 | Dissolved oxygen term added | 236.1 | 219.2 | -16.9 | -7.2 | Sweep gas restated from 70 F to 0 C |
| GT-24-015 | CP-P18-002 | P18 | 1 | B | 229.9 | 236.7 | 6.8 | 3 | Dissolved oxygen term added | 230.8 | 214.3 | -16.5 | -7.1 | Sweep gas restated from 70 F to 0 C |
| GT-24-016 | CP-X18-006 | X18 | 1 | B | 270.3 | 283.3 | 13 | 4.8 | Dissolved oxygen term added | 249.2 | 231.3 | -17.9 | -7.2 | Sweep gas restated from 70 F to 0 C |
| GT-24-017 | CP-P18-009 | P18 | 1 | B | 240 | 246.4 | 6.4 | 2.7 | Dissolved oxygen term added | 228.1 | 211.8 | -16.3 | -7.1 | Sweep gas restated from 70 F to 0 C |
| GT-24-018 | CP-X18-001 | X18 | 1 | B | 280.5 | 292.4 | 11.9 | 4.2 | Dissolved oxygen term added | 247.8 | 230 | -17.8 | -7.2 | Sweep gas restated from 70 F to 0 C |
| GT-24-019 | CP-P18-010 | P18 | 1 | B | 217.1 | 223.5 | 6.4 | 2.9 | Dissolved oxygen term added | 226.2 | 210 | -16.2 | -7.2 | Sweep gas restated from 70 F to 0 C |
| GT-24-020 | CP-X18-007 | X18 | 1 | B | 271.5 | 285.1 | 13.6 | 5 | Dissolved oxygen term added | 248.2 | 230.4 | -17.8 | -7.2 | Sweep gas restated from 70 F to 0 C |
| GT-25-001 | CP-P18-011 | P18 | 1 | C | 241.6 | 241.6 | 0 | 0 | No change | 226.1 | 209.8 | -16.3 | -7.2 | Sweep gas restated from 70 F to 0 C |
| GT-25-002 | CP-X18-008 | X18 | 1 | C | 291.1 | 291.1 | 0 | 0 | No change | 253.8 | 235.6 | -18.2 | -7.2 | Sweep gas restated from 70 F to 0 C |
| GT-25-003 | CP-P18-012 | P18 | 1 | C | 253 | 253 | 0 | 0 | No change | 231.6 | 215 | -16.6 | -7.2 | Sweep gas restated from 70 F to 0 C |
| GT-25-004 | CP-X18-009 | X18 | 1 | C | 269.1 | 269.1 | 0 | 0 | No change | 238.6 | 221.5 | -17.1 | -7.2 | Sweep gas restated from 70 F to 0 C |
| GT-25-005 | CP-X18-005 | X18 | 1 | C | 269 | 269 | 0 | 0 | No change | 237 | 220 | -17 | -7.2 | Sweep gas restated from 70 F to 0 C |
| GT-25-006 | CP-P18-007 | P18 | 1 | C | 254.1 | 254.1 | 0 | 0 | No change | 218.5 | 202.9 | -15.6 | -7.1 | Sweep gas restated from 70 F to 0 C |
| GT-25-007 | CP-X18-010 | X18 | 1 | C | 331.4 | 254 | -77.4 | -23.4 | Step 4 inlet saturation was 56.5 %, limit 60 to 70. Now interpolated between steps 3 and 5 | 239.2 | 222.1 | -17.1 | -7.1 | Sweep gas restated from 70 F to 0 C |
| GT-25-008 | CP-P18-013 | P18 | 1 | C | 233.1 | 233.1 | 0 | 0 | No change | 232.2 | 215.5 | -16.7 | -7.2 | Sweep gas restated from 70 F to 0 C |
| GT-25-010 | CP-P18-014 | P18 | 1 | C | 254.8 | 254.8 | 0 | 0 | No change | 231.4 | 214.8 | -16.6 | -7.2 | Sweep gas restated from 70 F to 0 C |
| GT-25-011 | CP-X18-012 | X18 | 1 | C | 265.7 | 265.7 | 0 | 0 | No change | 241.7 | 224.4 | -17.3 | -7.2 | Sweep gas restated from 70 F to 0 C |
| GT-25-012 | CP-P18-009 | P18 | 1 | C | 237 | 237 | 0 | 0 | No change | 224.4 | 208.3 | -16.1 | -7.2 | Sweep gas restated from 70 F to 0 C |
| GT-26-001 | CP-X15-001 | X15 | 2 | C | 253.8 | 253.8 | 0 | 0 | No change | 237.7 | 185.6 | -52.1 | -21.9 | Sweep gas converted with true room pressure, not the sea-level barometer value |
| GT-26-002 | CP-X18-013 | X18 | 2 | C | 282.9 | 282.9 | 0 | 0 | No change | 293.7 | 229.4 | -64.3 | -21.9 | Sweep gas converted with true room pressure, not the sea-level barometer value |
| GT-26-003 | CP-X15-002 | X15 | 2 | C | 253.6 | 253.6 | 0 | 0 | No change | 231.2 | 180.5 | -50.7 | -21.9 | Sweep gas converted with true room pressure, not the sea-level barometer value |
| GT-26-004 | CP-P18-015 | P18 | 2 | C | 249.3 | 249.3 | 0 | 0 | No change | 264.1 | 206.3 | -57.8 | -21.9 | Sweep gas converted with true room pressure, not the sea-level barometer value |
| GT-26-005 | CP-X15-003 | X15 | 2 | C | 267.3 | 267.3 | 0 | 0 | No change | 241.1 | 188.2 | -52.9 | -21.9 | Sweep gas converted with true room pressure, not the sea-level barometer value |
| GT-26-006 | CP-X18-014 | X18 | 2 | C | 256.5 | 256.5 | 0 | 0 | No change | 286.2 | 223.5 | -62.7 | -21.9 | Sweep gas converted with true room pressure, not the sea-level barometer value |
| GT-26-007 | CP-X15-001 | X15 | 2 | C | 263.7 | 263.7 | 0 | 0 | No change | 234.7 | 183.3 | -51.4 | -21.9 | Sweep gas converted with true room pressure, not the sea-level barometer value |
| GT-26-008 | CP-P18-016 | P18 | 2 | C | 224.8 | 224.8 | 0 | 0 | No change | 262.2 | 204.7 | -57.5 | -21.9 | Sweep gas converted with true room pressure, not the sea-level barometer value |
| GT-26-009 | CP-X18-015 | X18 | 2 | C | 280.1 | 280.1 | 0 | 0 | No change | 279.4 | 218.1 | -61.3 | -21.9 | Sweep gas converted with true room pressure, not the sea-level barometer value |
| GT-26-010 | CP-X15-002 | X15 | 2 | C | 250.7 | 250.7 | 0 | 0 | No change | 229.6 | 179.3 | -50.3 | -21.9 | Sweep gas converted with true room pressure, not the sea-level barometer value |

… (3 more sheets in the original file: BGA\_Records, Calibrations, Decisions)

## CVP-GT\_v8\_note.docx

[Open the file](output/CVP-GT_v8_note.docx) · Word document, 38 KB

To Marilyn Hall, cc Astrid Powell. From Laura Reynolds, Raton Mesa Bioflow. CVP-GT database v8, October 16, 2026.

X15 averages 188.5 mL/min CO2 against your floor of 200, and the best of its ten devices reached 192.4. Its oxygen average is good, but only seven devices have a usable result and you asked for eight. More X15 oxygen runs would not fix the CO2.

| **At 5 L/min** | **Oxygen, mL/min (floor 245)** | **CO2, mL/min (floor 200)** | **Clears both?**                               |
|----------------|--------------------------------|-----------------------------|------------------------------------------------|
| **P18**        | 241.8 from 18 devices          | 210.9 from 22 devices       | No. Oxygen is 3.2 short                        |
| **X18**        | 275.6 from 22 devices          | 226.3 from 22 devices       | Yes                                            |
| **X15**        | 265.4 from 7 devices           | 188.5 from 10 devices       | No. CO2 is 11.5 short, oxygen one device short |

P18 is close on oxygen. With 18 devices, the average is uncertain by about 3 mL/min (one standard error), the same size as the miss.

The summer X15 count is smaller than it looks. Of 12 runs, two were on relabeled units we tested last winter and two were second runs. Eleven separate X15s have been tested. Four have no oxygen result: low hemoglobin (GT-26-017), low inlet saturation (025), run stopped early (032) and analyzer lamp fault (033).

#### What has changed from v7

**Two v7 averages crossed your floors: X15 CO2 and P18 oxygen.** Check these first in the board slides.

| **v7 to v8 average** | **Oxygen**         | **CO2**            |
|----------------------|--------------------|--------------------|
| **P18**              | **246.9 to 241.8** | 231.5 to 210.9     |
| **X18**              | 275.5 to 275.6     | 252.8 to 226.3     |
| **X15**              | 257.8 to 265.4     | **234.9 to 188.5** |

- **CO2, all 41 reported runs are lower.** We had not converted sweep gas flow to standard conditions correctly. Loop 1 runs fall 16 to 18 mL/min (7%). Loop 2 runs, GT-26-001 to 010, fall 50 to 64 (22%). Every X15 run in v7 was on loop 2.

- **Oxygen, 9 runs are withdrawn.** In GT-24-001 to 008 the analyzer calculated saturation instead of measuring it. In GT-24-013 the hemoglobin was too low.

- **Oxygen, 12 runs have new values.** The other 2024 runs (GT-24-009 to 012 and 014 to 020) rise 6 to 14. GT-25-007 falls from 331.4 to 254.0. The other 20 are unchanged.

#### What I had to decide

- **Loop 2 flow probe.** It read 9% high at its September check. Pump speed and pressure show this began when the loop was moved in mid-August, so I corrected the eight runs from August 18 and left the earlier ones. Dropping those eight runs would not change which bundles pass.

- **Swapped samples.** On August 6 the labels of two runs (GT-26-023 and 024) were crossed partway through. I put them back using draw times and hemoglobin.

- **One result per device.** Each average uses a device’s first usable run. Repeats stay in the file but do not count again.

The v7 average is over runs and the v8 average is over devices. Every changed figure is in the ChangesFromV7 sheet, and all decisions with evidence are in Decisions.
