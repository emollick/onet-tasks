# DISP-412: forecast each tank from its own fills

**Replaying last season (2025-26), the new forecast makes 236 fewer stops, 22%, and has 2 run-outs where the current one has 1.**

| 2025-26, W1 and W2, automatic tanks | Current | New (v2) | Change |
|---|---:|---:|---:|
| Stops | 1,053 | 817 | 236 fewer |
| Stops, December to February | 464 | 356 | 108 fewer, about 8 a week |
| Average drop, gallons | 166 | 214 | 48 more |
| **Run-outs** | **1** | **2** | **1 more** |
| Run-outs per 1,000 fills (limit 5) | 1.0 | 1.9 | |
| Forecast error (target 10%) | 16.6% | 7.4% | |
| Deliver when this much is left | 40% | 26% | |

Both columns are modeled, on the same 1,040 fills. We really had 2 run-outs last season, so the model is close. In the two seasons before, v2 has 2 and 4 run-outs and current has 3 and 5.

## Before switching over

- **Late trucks.** The table assumes every truck comes on the due day. With trucks as early and late as they really ran last season, v2 still has 2 run-outs. With every truck 5 days late it has 9, against 4 for current. A 30% reserve saves 190 stops instead of 236 and has 2 run-outs even at 5 days late. If being a driver short means running behind, use that. It is one number, `RESERVE`.
- **Last winter was mild**, 9% fewer degree days than normal from December to February. A normal winter needs more stops either way.
- **The first weeks will look better than the season.** By November 15, 98 tanks come due on the current list and 35 on v2. Part of that is stops moved later: from November 30 to December 13, v2 has 71 coming due and current has 63.
- **Eleven tanks need a truck sooner than the board says.** T2050 is due now (board: November 3). T1232 has run dry seven times since 2022. The board has it on December 1, and v2 expects it to be empty around November 27.
- **The 151 gallons in a 250** (T2511, October 13) is the 40% rule working as written: 60% of 250 is 150. v2 would have sent the truck on November 3.

## How it works

Each tank has two rates: gallons per degree day (K is 1 over that, base 65 F) and gallons per day for hot water. They start from the typed K and are corrected after every full fill, by more when the forecast missed by more than it usually does (a Kalman filter, in `fit_tank`). `estimate()` keeps its signature and four keys, and adds `k_factor` and `base_gal_day`.

## What I chose and why

- **Reserve: 26% for the fleet.** On the tuning seasons 24% broke the limit. 25% passed, but with 5 run-outs in 2024-25, the most that season allows. I took one more point, for about 12 stops a season. 2025-26 was not used to set anything.
- **The better forecast is what makes 26% safe.** The current method at 26% has 34 run-outs.
- **New tanks stay at 40% until their first full-to-full interval closes.** At 26%, first intervals before 2025-26 had 13 run-outs in 268. At 40% they had none.
- **A typed K of exactly 7.0 is treated as "not known".** 49 of 312 tanks have it, and 15 of the 16 real run-outs were on them. Those tanks start from tank size instead.
- **Old fills fade quickly.** In the tests, a house that cuts its burn by 35% is forecast within 12% after three fills.
- **Mild-weather fills count for less**, because the furnace may not run. Overall error stays about the same, but the winter under-forecast on heat-only tanks drops from 2.3% to 0.8%.
- **A run-dry ticket can raise a tank's rates but not lower them.** The house may have needed more than the tank held.

## Where it does worst

- **Heat-only tanks in fall.** Fills closing September to November are 16.5% off, nearly all forecast too high, so trucks come early. Base 65 counts mild days when these furnaces are off. A lower base for these tanks is the next thing to try.
- **The first fill after a house changes.** T1732 got a heat pump in November 2025. v2 then forecast 176 gallons and it burned 93, a wasted stop. A jump in burn is the dangerous direction. T2328 burned 161 gallons against a forecast of 120, with nothing in the notes, and is one of the two run-outs (December). The other is T1578 (September).
- **Brand-new tanks.** First intervals are 11.5% off (14 last season).

## Merging

- Merging changes nothing on the board. To switch, `nightly_dispatch` has to import `estimate` from `tank_forecast`. Keep `current_forecast.py`, because the loaders still live there.
- Existing problem, not fixed here: `load_weather` crashes if the newest day in the weather file is blank. Both methods hit it.
- Run `pytest test_tank_forecast.py`, and `python backtest.py --data <folder> --out <folder> --tune` for every number above. `due_list.csv` is as of October 18, 2026.
