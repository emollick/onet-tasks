# rider-stats pipeline changelog

Newest first. SI = Sanjay Ivanova, JM = Jason Myers, DO = Duane Okafor, EM = Evelyn Matthews.
Dates are deploy dates. "From service day" is the first day of travel processed under the change.

## 3.9.2 (2026-03-09)
- Station lookup pinned to `station_lookup_2026b.csv`. Export step now refuses to run if the lookup is older than the station table. (SI, DR-131)
- Docs: typo in the OD column notes.

## 3.9.1 (2026-02-24)
- Switched the export lookup back after the February mix-up. W09 onward is right. (SI, DR-131)

## 3.9.0 (2026-02-03)
- New station lookup `2026a` for the Crosstown Busway renames. Used at export only, after noise is added.
- CSV export writes UTF-8 without the byte-order mark.

## 3.8.1 (2026-01-12)
- Retry on SAE file-transfer timeouts, three attempts then page SI.
- EQ: header row now says "boardings (limited)" to match the data dictionary. No change to figures.

## 3.8.0 (2025-12-03)
- Validator retry-queue duplicates are dropped before counting. Keyed on validator serial plus transaction counter. (SI)
- W47 rerun as R1 on the corrected taps.

## 3.7.2 (2025-11-21)
- Hourly trial outputs T1 and T2 purged from SAE scratch.

## 3.7.1 (2025-10-30)
- Added an hourly grain option for trials. Not on any schedule.
- Faster limiting step, about 40 percent less memory on big event days. Same selection rule.

## 3.7.0 (2025-10-14)
- OD: transfers within 45 minutes are joined into one trip before pairs are formed. Was 30. Limit of 9 pairs, one count per pair, unchanged.

## 3.6.1 (2025-09-25)
- Fixed a rounding error in the portal charts. Files were never affected.
- DSB: axis label changed from "riders" to "boardings" to go with 3.6.0.

## 3.6.0 (2025-09-12)
- DSB reports boardings (every tap) in place of distinct cards at each station, so the daily series lines up with the NTD monthly. From service day 2025-09-15. Asked for by Open Data (JM), a lot of portal users had been confused by the two not matching.
- Daily limit stays at 4 per card. Sigma stays at 120. No change to file layout.
- Portal description updated.

## 3.5.2 (2025-08-20)
- Portal upload moved to the new API. Retries on 5xx.

## 3.5.1 (2025-07-31)
- Logging: run times to the SAE dashboard.
- Dropped the old PDF summary that nobody opened. (JM agreed)

## 3.5.0 (2025-07-08)
- Person key code tidied. Same order as before: account, paratransit customer number, card serial with replacements chained to the original.
- Back-tested on June, identical output.

## 3.4.3 (2025-06-10)
- One-off station-pair job for LA28-BASE. 25 pairs, one count per pair, sigma 15.

## 3.4.2 (2025-05-06)
- Service day now ends 02:59 for all modes. Busway used to end at 01:59.

## 3.4.1 (2025-04-02)
- One-off Laplace job template (counts one per card). First used for FCP-01.

## 3.4.0 (2025-03-04)
- Noise sampler swapped to the exact discrete version for both Gaussian and Laplace. Floating-point sampler removed. (SI)
- Regression suite run against 50,000 draws, variance within 0.4 percent of target.

## 3.3.2 (2025-01-13)
- Stations closed for smoke Jan 8 to 10 are reported like any other day, noise and all. No blank cells.

## 3.3.1 (2024-12-16)
- EQ: "Regional pass" folded into "Other" after the fare table change. Still 6 categories.

## 3.3.0 (2024-11-05)
- OD file now carries station names next to the IDs. No change to figures.

## 3.2.1 (2024-10-08)
- EQ first production run. 90 boardings per card-quarter, sigma 1160.

## 3.2.0 (2024-09-10)
- Limits are applied by uniform random selection. Previously the earliest taps of the day were kept, which undercounted evenings.

## 3.1.1 (2024-08-13)
- OD first production run. Each card counts once per station pair per month, up to 9 pairs, sigma 45.

## 3.1.0 (2024-07-22)
- Negative counts are kept in the files. Portal charts floor at zero for display only. (EM asked, JM fine with it)

## 3.0.1 (2024-07-10)
- Typo in station name, Grand Pacific.

## 3.0.0 (2024-07-01)
- First version under IT-27. DSB counts distinct cards at each station each day, up to 4 stations per card, sigma 120.
- Runs entirely inside the Secure Analysis Environment.
