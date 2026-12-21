# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## bench\_log.csv

[Open the file](output/bench_log.csv) · CSV table, 22 KB

| case | t\_s | clock | state | start\_reason | faults | glow | fuel | crank | sync\_req | kg\_cmd | feeders\_F1F2F3F4 | pcs\_chg\_kw | gen\_kw | load\_kw | soc\_pct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C1 | 0.0 | 06:00:00 | OFF | - | 0x0000 | 0 | 0 | 0 | 0 | 0 | 1000 | 0.0 | 0.0 | 0.0 | 58.00 |
| C1 | 30.0 | 06:00:30 | OFF | - | 0x0000 | 0 | 0 | 0 | 0 | 0 | 1100 | -3.7 | 0.0 | 3.7 | 57.97 |
| C1 | 60.0 | 06:01:00 | OFF | - | 0x0000 | 0 | 0 | 0 | 0 | 0 | 1110 | -17.6 | 0.0 | 17.6 | 57.84 |
| C1 | 90.0 | 06:01:30 | OFF | - | 0x0000 | 0 | 0 | 0 | 0 | 0 | 1111 | -22.5 | 0.0 | 22.5 | 57.67 |
| C1 | 900.0 | 06:15:00 | OFF | - | 0x0000 | 0 | 0 | 0 | 0 | 0 | 1111 | -39.7 | 0.0 | 39.7 | 51.46 |
| C1 | 1800.0 | 06:30:00 | OFF | - | 0x0000 | 0 | 0 | 0 | 0 | 0 | 1111 | -29.8 | 0.0 | 29.8 | 43.34 |
| C1 | 2700.0 | 06:45:00 | OFF | - | 0x0000 | 0 | 0 | 0 | 0 | 0 | 1111 | -27.8 | 0.0 | 27.8 | 35.41 |
| C1 | 2768.7 | 06:46:08 | PREHEAT | SOC | 0x0000 | 1 | 0 | 0 | 0 | 0 | 1111 | -29.4 | 0.0 | 29.4 | 34.93 |
| C1 | 2776.7 | 06:46:16 | CRANK | SOC | 0x0000 | 0 | 1 | 1 | 0 | 0 | 1111 | -29.4 | 0.0 | 29.4 | 34.87 |
| C1 | 2780.2 | 06:46:20 | WARMUP | SOC | 0x0000 | 0 | 1 | 0 | 0 | 0 | 1111 | -29.4 | 0.0 | 29.4 | 34.84 |
| C1 | 3023.3 | 06:50:23 | SYNC | SOC | 0x0000 | 0 | 1 | 0 | 1 | 0 | 1111 | -38.8 | 0.0 | 38.8 | 32.78 |
| C1 | 3030.3 | 06:50:30 | SYNC | SOC | 0x0000 | 0 | 1 | 0 | 1 | 1 | 1111 | -38.8 | 0.0 | 38.8 | 32.71 |
| C1 | 3030.4 | 06:50:30 | ONLINE | SOC | 0x0000 | 0 | 1 | 0 | 1 | 1 | 1111 | -38.6 | -0.0 | 38.8 | 32.71 |
| C1 | 3600.0 | 07:00:00 | ONLINE | SOC | 0x0000 | 0 | 1 | 0 | 1 | 1 | 1111 | 8.8 | 40.2 | 31.2 | 33.10 |
| C1 | 4500.0 | 07:15:00 | ONLINE | SOC | 0x0000 | 0 | 1 | 0 | 1 | 1 | 1111 | 7.4 | 39.9 | 32.6 | 34.60 |
| C1 | 5400.0 | 07:30:00 | ONLINE | SOC | 0x0000 | 0 | 1 | 0 | 1 | 1 | 1111 | 5.1 | 40.9 | 34.9 | 36.22 |
| C1 | 6300.0 | 07:45:00 | ONLINE | SOC | 0x0000 | 0 | 1 | 0 | 1 | 1 | 1111 | 15.3 | 40.0 | 24.7 | 39.19 |
| C1 | 7200.0 | 08:00:00 | ONLINE | SOC | 0x0000 | 0 | 1 | 0 | 1 | 1 | 1111 | 16.1 | 39.6 | 23.7 | 43.60 |
| C1 | 8100.0 | 08:15:00 | ONLINE | SOC | 0x0000 | 0 | 1 | 0 | 1 | 1 | 1111 | 17.0 | 37.2 | 20.4 | 47.87 |
| C1 | 9000.0 | 08:30:00 | ONLINE | SOC | 0x0000 | 0 | 1 | 0 | 1 | 1 | 1111 | 13.9 | 49.7 | 26.1 | 52.83 |
| C1 | 9900.0 | 08:45:00 | ONLINE | SOC | 0x0000 | 0 | 1 | 0 | 1 | 1 | 1111 | 22.4 | 40.1 | 17.6 | 57.02 |
| C1 | 10800.0 | 09:00:00 | ONLINE | SOC | 0x0000 | 0 | 1 | 0 | 1 | 1 | 1111 | 25.7 | 40.3 | 14.3 | 61.88 |
| C1 | 11700.0 | 09:15:00 | ONLINE | SOC | 0x0000 | 0 | 1 | 0 | 1 | 1 | 1111 | 20.6 | 39.7 | 19.3 | 67.43 |
| C1 | 12600.0 | 09:30:00 | ONLINE | SOC | 0x0000 | 0 | 1 | 0 | 1 | 1 | 1111 | 24.9 | 39.6 | 14.9 | 73.16 |
| C1 | 13500.0 | 09:45:00 | ONLINE | SOC | 0x0000 | 0 | 1 | 0 | 1 | 1 | 1111 | 23.7 | 39.7 | 16.2 | 78.79 |
| C1 | 14400.0 | 10:00:00 | ONLINE | SOC | 0x0000 | 0 | 1 | 0 | 1 | 1 | 1111 | 21.3 | 43.3 | 18.7 | 84.69 |
| C1 | 15300.0 | 10:15:00 | ONLINE | SOC | 0x0000 | 0 | 1 | 0 | 1 | 1 | 1111 | 21.0 | 39.9 | 19.0 | 90.55 |
| C1 | 15603.9 | 10:20:03 | UNLOAD | SOC | 0x0000 | 0 | 1 | 0 | 1 | 1 | 1111 | 18.2 | 40.0 | 21.4 | 92.35 |
| C1 | 15613.7 | 10:20:13 | UNLOAD | SOC | 0x0000 | 0 | 1 | 0 | 1 | 0 | 1111 | -21.0 | 1.7 | 21.4 | 92.36 |
| C1 | 15613.8 | 10:20:13 | COOLDOWN | SOC | 0x0000 | 0 | 1 | 0 | 0 | 0 | 1111 | -21.4 | 0.0 | 21.4 | 92.36 |
| C1 | 15793.8 | 10:23:13 | STOPPING | SOC | 0x0000 | 0 | 0 | 0 | 0 | 0 | 1111 | -21.7 | 0.0 | 21.7 | 91.62 |
| C1 | 15801.8 | 10:23:21 | OFF | SOC | 0x0000 | 0 | 0 | 0 | 0 | 0 | 1111 | -21.7 | 0.0 | 21.7 | 91.59 |
| C1 | 16200.0 | 10:30:00 | OFF | SOC | 0x0000 | 0 | 0 | 0 | 0 | 0 | 1111 | -19.9 | 0.0 | 19.9 | 90.09 |
| C1 | 17100.0 | 10:45:00 | OFF | SOC | 0x0000 | 0 | 0 | 0 | 0 | 0 | 1111 | -16.5 | 0.0 | 16.5 | 87.47 |
| C1 | 18000.0 | 11:00:00 | OFF | SOC | 0x0000 | 0 | 0 | 0 | 0 | 0 | 1111 | -22.6 | 0.0 | 22.6 | 83.85 |
| C1 | 18900.0 | 11:15:00 | OFF | SOC | 0x0000 | 0 | 0 | 0 | 0 | 0 | 1111 | -18.1 | 0.0 | 18.1 | 80.07 |
| C1 | 19800.0 | 11:30:00 | OFF | SOC | 0x0000 | 0 | 0 | 0 | 0 | 0 | 1111 | -20.4 | 0.0 | 20.4 | 76.62 |
| C1 | 20700.0 | 11:45:00 | OFF | SOC | 0x0000 | 0 | 0 | 0 | 0 | 0 | 1111 | -26.8 | 0.0 | 26.8 | 72.68 |
| C1 | 21600.0 | 12:00:00 | OFF | SOC | 0x0000 | 0 | 0 | 0 | 0 | 0 | 1111 | -32.1 | 0.0 | 32.1 | 66.79 |
| C1 | 22500.0 | 12:15:00 | OFF | SOC | 0x0000 | 0 | 0 | 0 | 0 | 0 | 1111 | -25.2 | 0.0 | 25.2 | 60.25 |
| C1 | 23400.0 | 12:30:00 | OFF | SOC | 0x0000 | 0 | 0 | 0 | 0 | 0 | 1111 | -33.5 | 0.0 | 33.5 | 54.84 |
| C1 | 24300.0 | 12:45:00 | OFF | SOC | 0x0000 | 0 | 0 | 0 | 0 | 0 | 1111 | -34.0 | 0.0 | 34.0 | 47.93 |
| C1 | 25200.0 | 13:00:00 | OFF | SOC | 0x0000 | 0 | 0 | 0 | 0 | 0 | 1111 | -26.1 | 0.0 | 26.1 | 41.57 |
| C1 | 26100.0 | 13:15:00 | OFF | SOC | 0x0000 | 0 | 0 | 0 | 0 | 0 | 1111 | -25.1 | 0.0 | 25.1 | 36.58 |
| C1 | 26392.4 | 13:19:52 | PREHEAT | SOC | 0x0000 | 0 | 0 | 0 | 0 | 0 | 1111 | -24.7 | 0.0 | 24.7 | 34.94 |
| C1 | 26392.5 | 13:19:52 | CRANK | SOC | 0x0000 | 0 | 1 | 1 | 0 | 0 | 1111 | -24.7 | 0.0 | 24.7 | 34.94 |
| C1 | 26396.0 | 13:19:56 | WARMUP | SOC | 0x0000 | 0 | 1 | 0 | 0 | 0 | 1111 | -24.7 | 0.0 | 24.7 | 34.92 |
| C1 | 26426.0 | 13:20:26 | SYNC | SOC | 0x0000 | 0 | 1 | 0 | 1 | 0 | 1111 | -28.1 | 0.0 | 28.1 | 34.74 |
| C1 | 26433.0 | 13:20:33 | SYNC | SOC | 0x0000 | 0 | 1 | 0 | 1 | 1 | 1111 | -28.1 | 0.0 | 28.1 | 34.69 |
| C1 | 26433.1 | 13:20:33 | ONLINE | SOC | 0x0000 | 0 | 1 | 0 | 1 | 1 | 1111 | -27.9 | -0.0 | 28.1 | 34.69 |
| C1 | 27000.0 | 13:30:00 | ONLINE | SOC | 0x0000 | 0 | 1 | 0 | 1 | 1 | 1111 | 17.1 | 39.5 | 22.6 | 37.18 |
| C1 | 27900.0 | 13:45:00 | ONLINE | SOC | 0x0000 | 0 | 1 | 0 | 1 | 1 | 1111 | 12.5 | 39.8 | 27.5 | 40.62 |
| C1 | 28800.0 | 14:00:00 | ONLINE | SOC | 0x0000 | 0 | 1 | 0 | 1 | 1 | 1111 | 17.1 | 40.0 | 22.9 | 44.40 |
| C1 | 29700.0 | 14:15:00 | ONLINE | SOC | 0x0000 | 0 | 1 | 0 | 1 | 1 | 1111 | 13.0 | 39.8 | 27.0 | 48.63 |
| C1 | 30600.0 | 14:30:00 | ONLINE | SOC | 0x0000 | 0 | 1 | 0 | 1 | 1 | 1111 | 15.8 | 40.0 | 24.2 | 52.39 |
| C1 | 31500.0 | 14:45:00 | ONLINE | SOC | 0x0000 | 0 | 1 | 0 | 1 | 1 | 1111 | 13.1 | 40.1 | 26.9 | 56.78 |
| C1 | 32400.0 | 15:00:00 | ONLINE | SOC | 0x0000 | 0 | 1 | 0 | 1 | 1 | 1111 | 11.9 | 43.1 | 28.1 | 60.97 |
| C1 | 33300.0 | 15:15:00 | ONLINE | SOC | 0x0000 | 0 | 1 | 0 | 1 | 1 | 1111 | 13.9 | 40.2 | 26.1 | 64.84 |
| C1 | 34200.0 | 15:30:00 | ONLINE | SOC | 0x0000 | 0 | 1 | 0 | 1 | 1 | 1111 | 8.2 | 40.4 | 31.8 | 68.28 |

… (248 more rows in the original file)

## bench\_summary.csv

[Open the file](output/bench_summary.csv) · CSV table, 1 KB

| case | cranks | starts | fuel\_on\_h | gen\_kwh | gen\_max\_kw | soc\_min | soc\_end | f1\_off\_min | f2\_off\_min | f3\_off\_min | f4\_off\_min | end\_state | end\_faults |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C1 | 4 | 4 | 11.95 | 465.7 | 51.6 | 20.94 | 27.55 | 0.0 | 0.5 | 1.0 | 1.5 | ONLINE | 0x0000 |
| C2 | 4 | 1 | 1.34 | 50.4 | 57.6 | 9.96 | 16.69 | 0.0 | 10.9 | 89.0 | 105.5 | ONLINE | 0x0000 |
| C3 | 2 | 1 | 2.34 | 90.7 | 51.1 | 64.95 | 76.75 | 0.0 | 0.5 | 1.0 | 20.9 | ONLINE | 0x0000 |
| C4 | 1 | 1 | 0.83 | 32.7 | 44.6 | 34.00 | 42.88 | 0.0 | 0.5 | 1.0 | 1.5 | OFF | 0x0000 |
| C5 | 1 | 1 | 0.13 | 0.0 | 0.0 | 26.59 | 26.59 | 0.0 | 0.5 | 1.0 | 1.5 | LOCKOUT | 0x0080 |
| C6 | 1 | 1 | 0.60 | 15.7 | 43.4 | 59.92 | 59.92 | 0.0 | 0.5 | 1.0 | 1.5 | OFF | 0x0000 |
| C7 | 2 | 2 | 0.84 | 30.0 | 43.4 | 31.77 | 41.48 | 2.5 | 3.5 | 4.5 | 5.5 | ONLINE | 0x0000 |
| C8 | 1 | 1 | 1.63 | 61.2 | 50.9 | 44.93 | 69.28 | 0.0 | 0.5 | 1.0 | 1.5 | OFF | 0x0000 |

## genload.c

[Open the file](output/genload.c) · C file, 25 KB

```
/*
 * genload.c   HPT-60 generator and load management
 * Lolo Ridge Mobile Power, PCM-4 application firmware
 *
 * Behaviour:  LRMP-FD-0612 rev C    Setpoints: LRMP-SL-0612 rev C
 *
 * WO CF-2026-0418    first issue
 */
#include "genload.h"

#include <math.h>
#include <stddef.h>

#define GL_F1            0u
#define GL_PCS_RANGE_KW  60.0f          /* pcs_chg_kw signal range, LRMP-SL-0612 Signals */

/* ---- setpoint table: SP number order, values from LRMP-SL-0612 ------------ */

typedef struct {
    size_t offset;
    float  def;
    float  min;
    float  max;
} gl_sp_row_t;

#define GL_SP(member, def, min, max)  { offsetof(gl_params_t, member), (def), (min), (max) }

static const gl_sp_row_t gl_sp[] = {
    GL_SP(soc_start_pct,         35.0f,   25.0f,   60.0f),    /* SP-01 */
    GL_SP(soc_start_quiet_pct,   22.0f,   20.0f,   50.0f),    /* SP-02 */
    GL_SP(soc_start_s,           10.0f,    1.0f,  120.0f),    /* SP-03 */
    GL_SP(load_start_kw,         42.0f,   20.0f,   55.0f),    /* SP-04 */
    GL_SP(load_start_s,          60.0f,    5.0f,  600.0f),    /* SP-05 */
    GL_SP(topup_soc_pct,         75.0f,   40.0f,   88.0f),    /* SP-06 */
    GL_SP(topup_start_min,     1170.0f,  720.0f, 1439.0f),    /* SP-07 */
    GL_SP(quiet_start_min,     1320.0f, 1080.0f, 1439.0f),    /* SP-08 */
    GL_SP(quiet_end_min,        360.0f,    0.0f,  600.0f),    /* SP-09 */
    GL_SP(preheat_s,              8.0f,    0.0f,   30.0f),    /* SP-10 */
    GL_SP(preheat_skip_c,        40.0f,   20.0f,   80.0f),    /* SP-11 */
    GL_SP(crank_max_s,           10.0f,    3.0f,   15.0f),    /* SP-12 */
    GL_SP(crank_rest_s,          15.0f,   10.0f,   60.0f),    /* SP-13 */
    GL_SP(crank_attempts,         3.0f,    1.0f,    5.0f),    /* SP-14 */
    GL_SP(crank_disc_rpm,       600.0f,  400.0f,  900.0f),    /* SP-15 */
    GL_SP(crank_inhibit_rpm,     50.0f,   10.0f,  100.0f),    /* SP-16 */
    GL_SP(warmup_min_s,          30.0f,   10.0f,  300.0f),    /* SP-17 */
    GL_SP(warmup_temp_c,         40.0f,    0.0f,   70.0f),    /* SP-18 */
    GL_SP(warmup_max_s,         300.0f,   60.0f,  900.0f),    /* SP-19 */
    GL_SP(warmup_fail_s,        360.0f,   90.0f, 1200.0f),    /* SP-20 */
    GL_SP(v_ok_lo,              198.0f,  190.0f,  208.0f),    /* SP-21 */
    GL_SP(v_ok_hi,              218.0f,  208.0f,  226.0f),    /* SP-22 */
    GL_SP(f_ok_lo,               59.5f,   58.0f,   60.0f),    /* SP-23 */
    GL_SP(f_ok_hi,               60.5f,   60.0f,   62.0f),    /* SP-24 */
    GL_SP(vf_ok_s,                5.0f,    1.0f,   30.0f),    /* SP-25 */
    GL_SP(sync_dwell_s,           1.0f,    0.2f,    5.0f),    /* SP-26 */
    GL_SP(sync_max_s,            30.0f,   10.0f,  120.0f),    /* SP-27 */
    GL_SP(kg_time_s,              0.5f,    0.2f,    2.0f),    /* SP-28 */
    GL_SP(gen_target_kw,         40.0f,   20.0f,   48.0f),    /* SP-29 */
    GL_SP(gen_max_kw,            48.0f,   30.0f,   48.0f),    /* SP-30 */
    GL_SP(pcs_chg_max_kw,        40.0f,    5.0f,   60.0f),    /* SP-31 */
    GL_SP(pcs_dis_max_kw,        60.0f,   20.0f,   60.0f),    /* SP-32 */
    GL_SP(assist_on_pct,         30.0f,   15.0f,   60.0f),    /* SP-33 */
    GL_SP(assist_off_pct,        25.0f,   10.0f,   55.0f),    /* SP-34 */
    GL_SP(chg_ramp_kw_s,          2.0f,    0.5f,   10.0f),    /* SP-35 */
    GL_SP(min_run_min,           45.0f,   10.0f,  240.0f),    /* SP-36 */
    GL_SP(soc_stop_pct,          92.0f,   70.0f,   95.0f),    /* SP-37 */
    GL_SP(soc_stop_quiet_pct,    60.0f,   40.0f,   95.0f),    /* SP-38 */
    GL_SP(load_stop_kw,          36.0f,   15.0f,   50.0f),    /* SP-39 */
    GL_SP(stop_delay_s,          60.0f,   10.0f,  600.0f),    /* SP-40 */
    GL_SP(unload_ramp_kw_s,       4.0f,    1.0f,   20.0f),    /* SP-41 */
    GL_SP(unload_kw,              2.0f,    0.5f,    5.0f),    /* SP-42 */
    GL_SP(unload_max_s,          30.0f,   10.0f,  120.0f),    /* SP-43 */
    GL_SP(cooldown_s,           180.0f,   60.0f,  600.0f),    /* SP-44 */
    GL_SP(arm_delay_s,           10.0f,    5.0f,   30.0f),    /* SP-45 */
    GL_SP(oil_trip_kpa,         140.0f,  100.0f,  200.0f),    /* SP-46 */
    GL_SP(oil_trip_s,             2.0f,    0.5f,   10.0f),    /* SP-47 */
    GL_SP(coolant_trip_c,       107.0f,   95.0f,  112.0f),    /* SP-48 */
    GL_SP(coolant_trip_s,         2.0f,    0.5f,   10.0f),    /* SP-49 */
    GL_SP(overspeed_rpm,       1980.0f, 1890.0f, 2070.0f),    /* SP-50 */
    GL_SP(overspeed_s,            0.2f,    0.1f,    1.0f),    /* SP-51 */
    GL_SP(underspeed_rpm,      1500.0f, 1200.0f, 1700.0f),    /* SP-52 */
    GL_SP(underspeed_s,           1.0f,    0.5f,    5.0f),    /* SP-53 */
    GL_SP(v_trip_lo,            187.0f,  170.0f,  200.0f),    /* SP-54 */
    GL_SP(v_trip_hi,            229.0f,  216.0f,  240.0f),    /* SP-55 */
    GL_SP(f_trip_lo,             57.0f,   55.0f,   59.0f),    /* SP-56 */
    GL_SP(f_trip_hi,             63.0f,   61.0f,   65.0f),    /* SP-57 */
    GL_SP(vf_trip_s,              3.0f,    0.5f,   10.0f),    /* SP-58 */
    GL_SP(bus_max_kw,            68.0f,   40.0f,   72.0f),    /* SP-59 */
    GL_SP(shed_delay_s,           5.0f,    1.0f,   30.0f),    /* SP-60 */
    GL_SP(shed_soc_f2_pct,       10.0f,    6.0f,   30.0f),    /* SP-61 */
    GL_SP(shed_soc_f3_pct,       14.0f,    6.0f,   40.0f),    /* SP-62 */
    GL_SP(shed_soc_f4_pct,       18.0f,    6.0f,   50.0f),    /* SP-63 */
    GL_SP(shed_soc_s,            10.0f,    1.0f,  120.0f),    /* SP-64 */
    GL_SP(restore_min_s,        300.0f,   30.0f, 1800.0f),    /* SP-65 */
    GL_SP(restore_dwell_s,       30.0f,    5.0f,  300.0f),    /* SP-66 */
    GL_SP(restore_margin_kw,      5.0f,    0.0f,   20.0f),    /* SP-67 */
    GL_SP(restore_hyst_pct,       8.0f,    2.0f,   20.0f),    /* SP-68 */
};

#define GL_SP_COUNT  (sizeof gl_sp / sizeof gl_sp[0])

/* ---- helpers -------------------------------------------------------------- */

/* 8.2 all times are summed from dt_ms. Holds at the top instead of wrapping. */
static void gl_add_ms(uint32_t *acc_ms, uint32_t dt_ms)
{
    if (*acc_ms < UINT32_MAX - dt_ms) {
        *acc_ms += dt_ms;
    }
}

static bool gl_reached(uint32_t acc_ms, float limit_s)
{
    return (float)acc_ms >= limit_s * 1000.0f;
}

/* 2.1 On-delay. True once cond has held for limit_s without a break. */
static bool gl_on_delay(uint32_t *acc_ms, bool cond, uint32_t dt_ms, float limit_s)
{
    if (!cond) {
        *acc_ms = 0u;
        return false;
    }
    gl_add_ms(acc_ms, dt_ms);
    return gl_reached(*acc_ms, limit_s);
}

static bool gl_inside(float v, float lo, float hi)
{
    return v >= lo && v <= hi;
}

static float gl_feeder_total(const gl_in_t *in)                          /* 2.2 */
{
    float sum = 0.0f;

    for (size_t i = 0u; i < GL_NFEEDERS; i++) {
        sum += in->feeder_kw[i];
    }
    return sum;
}

static bool gl_engine_stopped(const gl_params_t *p, const gl_in_t *in)   /* 2.2 */
{
    return in->gen_rpm < p->crank_inhibit_rpm;
}

static bool gl_quiet(const gl_params_t *p, const gl_in_t *in)            /* 2.2 */
{
    float tod = (float)in->tod_min;

    if (p->quiet_start_min <= p->quiet_end_min) {
        return tod >= p->quiet_start_min && tod < p->quiet_end_min;
    }
    return tod >= p->quiet_start_min || tod < p->quiet_end_min;          /* through midnight */
}

/* 4.2, 4.3 fuel is on from CRANK until STOPPING, except in REST */
static bool gl_fuel_on(gl_state_t s)
{
    return s == GL_CRANK || s == GL_WARMUP || s == GL_SYNC ||
           s == GL_ONLINE || s == GL_UNLOAD || s == GL_COOLDOWN;
}

/* 4.1 */
static bool gl_preheat_done(const gl_t *m, const gl_in_t *in)
{
    return in->gen_coolant_c >= m->p.preheat_skip_c || gl_reached(m->state_ms, m->p.preheat_s);
}

/* Every state change goes through here, so every state timer starts from zero. */
static void gl_enter(gl_t *m, gl_state_t next)
{
    m->state        = next;
    m->state_ms     = 0u;
    m->req_soc_ms   = 0u;                                                /* 3.4 */
    m->req_load_ms  = 0u;
    m->req_topup_ms = 0u;
    m->vf_ok_ms     = 0u;                                                /* 5.7 */
    m->sync_ms      = 0u;
    m->kg_close_ms  = 0u;
    m->stop_ms      = 0u;
    m->unloaded     = false;
    if (next != GL_ONLINE && next != GL_UNLOAD) {
        m->kg_cmd = false;                                               /* 4.7, 5.9, 6.1 */
    }
}

/* 5.9 mode OFF, and 6.2 cooldown stop. States already on the way down stay where they are. */
static void gl_stop(gl_t *m)
{
    switch (m->state) {
    case GL_PREHEAT:
    case GL_CRANK:
    case GL_REST:
        gl_enter(m, GL_STOPPING);
        break;
    case GL_WARMUP:
    case GL_SYNC:
        gl_enter(m, GL_COOLDOWN);
        break;
    case GL_ONLINE:
        gl_enter(m, GL_UNLOAD);
        break;
    case GL_OFF:
        if (m->faults != 0u) {
            gl_enter(m, GL_LOCKOUT);                                     /* 6.2 */
        }
        break;
    default:
        break;
    }
}

/* ---- section 3: start requests -------------------------------------------- */

static gl_start_t gl_request(gl_t *m, const gl_in_t *in, float total_kw)
{
    const gl_params_t *p = &m->p;
    float tod       = (float)in->tod_min;
    float soc_start = gl_quiet(p, in) ? p->soc_start_quiet_pct : p->soc_start_pct;
    bool  look      = in->mode == GL_MODE_AUTO && m->faults == 0u;       /* 3.4 */
    bool  in_topup  = tod >= p->topup_start_min && tod < p->quiet_start_min;
    bool  soc, load, topup;

    soc   = gl_on_delay(&m->req_soc_ms, look && in->soc_pct <= soc_start,
                        in->dt_ms, p->soc_start_s);                      /* 3.2 (a) */
    load  = gl_on_delay(&m->req_load_ms, look && total_kw >= p->load_start_kw,
                        in->dt_ms, p->load_start_s);                     /* 3.2 (b) */
    topup = gl_on_delay(&m->req_topup_ms, look && in_topup && in->soc_pct <= p->topup_soc_pct,
                        in->dt_ms, p->soc_start_s);                      /* 3.3 */

    if (m->faults != 0u) {
        return GL_START_NONE;                                            /* 3.4 */
    }
    if (in->mode == GL_MODE_HAND) {
        return GL_START_HAND;                                            /* 3.1 */
    }
    return soc ? GL_START_SOC : load ? GL_START_LOAD : topup ? GL_START_TOPUP : GL_START_NONE;
}

/* ---- section 6: faults ---------------------------------------------------- */

/* Latches what is due. Returns true if a trip has changed the state in this scan. */
static bool gl_faults(gl_t *m, const gl_in_t *in)
{
    const gl_params_t *p = &m->p;
    bool fuel     = gl_fuel_on(m->state);
    bool starting = m->state == GL_CRANK;
    bool loaded   = (m->state == GL_ONLINE || m->state == GL_UNLOAD) && in->kg_aux;
    bool armed, volts_ok;
    uint16_t trips = 0u;

    /* 6.2 arming runs from starter out. A restart from COOLDOWN does not disarm it. */
    if (fuel && !starting) {
        gl_add_ms(&m->run_ms, in->dt_ms);
    } else {
        m->run_ms = 0u;
    }
    armed = fuel && !starting && gl_reached(m->run_ms, p->arm_delay_s);

    volts_ok = gl_inside(in->gen_volts, p->v_trip_lo, p->v_trip_hi) &&
               gl_inside(in->gen_hz, p->f_trip_lo, p->f_trip_hi);

    if (!in->estop_ok) {
        trips |= GL_FLT_ESTOP;
    }
    if (gl_on_delay(&m->oil_ms, armed && in->gen_oil_kpa < p->oil_trip_kpa,
                    in->dt_ms, p->oil_trip_s)) {
        trips |= GL_FLT_LOW_OIL;
    }
    if (gl_on_delay(&m->underspeed_ms, armed && in->gen_rpm < p->underspeed_rpm,
                    in->dt_ms, p->underspeed_s)) {
        trips |= GL_FLT_LOSS_OF_SPEED;
    }
    if (gl_on_delay(&m->coolant_ms, fuel && in->gen_coolant_c > p->coolant_trip_c,
                    in->dt_ms, p->coolant_trip_s)) {
        trips |= GL_FLT_HIGH_COOLANT;
    }
    if (gl_on_delay(&m->overspeed_ms, fuel && in->gen_rpm > p->overspeed_rpm,
                    in->dt_ms, p->overspeed_s)) {
        trips |= GL_FLT_OVERSPEED;
    }
    if (gl_on_delay(&m->vf_trip_ms, loaded && !volts_ok, in->dt_ms, p->vf_trip_s)) {
        trips |= GL_FLT_VOLT_FREQ;
    }
    m->faults |= trips;

    /* KG_FAIL_OPEN. gl_stop leaves UNLOAD alone, which is the 6.4 rule. */
    if (gl_on_delay(&m->kg_open_ms, !m->kg_cmd && in->kg_aux, in->dt_ms, p->kg_time_s)) {
        m->faults |= GL_FLT_KG_FAIL_OPEN;
        gl_stop(m);
    }

    if (trips != 0u && m->state != GL_STOPPING && m->state != GL_LOCKOUT) {
        gl_enter(m, GL_STOPPING);                                        /* 6.1 */
        return true;
    }
    return false;           /* already down: 5.10 and 6.3 carry on with the E-stop still pressed */
}

/* ---- sections 3 to 6: sequence -------------------------------------------- */

static void gl_sequence(gl_t *m, const gl_in_t *in, float total_kw, bool reset_press)
{
    const gl_params_t *p = &m->p;
    bool mode_off = in->mode != GL_MODE_AUTO && in->mode != GL_MODE_HAND;
    bool stopped  = gl_engine_stopped(p, in);
    gl_start_t req;

    switch (m->state) {

    case GL_OFF:                                                         /* 3.4 */
        req = gl_request(m, in, total_kw);
        if (req != GL_START_NONE) {
            m->start_reason = req;
            m->cranks = 0u;                                              /* 4.4 */
            gl_enter(m, GL_PREHEAT);
        }
        break;

    case GL_PREHEAT:                                                     /* 4.1 */
        if (mode_off) {
            gl_stop(m);                                                  /* 5.9 */
        } else if (gl_preheat_done(m, in) && stopped) {                  /* 4.2 */
            gl_enter(m, GL_CRANK);
        }
        break;

    case GL_CRANK:
        if (mode_off) {
            gl_stop(m);                                                  /* 5.9 */
        } else if (in->gen_rpm >= p->crank_disc_rpm) {                   /* 4.3 */
            gl_enter(m, GL_WARMUP);
        } else if (gl_reached(m->state_ms, p->crank_max_s)) {            /* 4.4 */
            m->cranks++;
            if ((float)m->cranks >= p->crank_attempts) {
                m->faults |= GL_FLT_OVERCRANK;
                gl_enter(m, GL_STOPPING);
            } else {
                gl_enter(m, GL_REST);
            }
        }
        break;

    case GL_REST:                                                        /* 4.4 */
        if (mode_off) {
            gl_stop(m);                                                  /* 5.9 */
        } else if (gl_reached(m->state_ms, p->crank_rest_s) && stopped) {    /* 4.2 */
            gl_enter(m, GL_CRANK);
        }
        break;

    case GL_WARMUP: {                                                    /* 4.5 */
        bool vf_ok = gl_on_delay(&m->vf_ok_ms,
                                 gl_inside(in->gen_volts, p->v_ok_lo, p->v_ok_hi) &&
                                 gl_inside(in->gen_hz, p->f_ok_lo, p->f_ok_hi),
                                 in->dt_ms, p->vf_ok_s);
        bool warm  = (gl_reached(m->state_ms, p->warmup_min_s) &&
                      in->gen_coolant_c >= p->warmup_temp_c) ||
                     gl_reached(m->state_ms, p->warmup_max_s);

        if (mode_off) {
            gl_stop(m);                                                  /* 5.9 */
        } else if (vf_ok && warm) {
            gl_enter(m, GL_SYNC);
        } else if (gl_reached(m->state_ms, p->warmup_fail_s)) {
            m->faults |= GL_FLT_VOLT_FREQ;
            gl_stop(m);                                                  /* 6.2 */
        }
        break;
    }

    case GL_SYNC:
        if (m->kg_cmd && in->kg_aux) {                                   /* 4.7 */
            gl_enter(m, GL_ONLINE);     /* ahead of mode OFF: a closed KG has to go through UNLOAD */
        } else if (mode_off) {
            gl_stop(m);                                                  /* 5.9 */
        } else if (m->kg_cmd) {
            if (gl_on_delay(&m->kg_close_ms, true, in->dt_ms, p->kg_time_s)) {
                m->faults |= GL_FLT_KG_FAIL_CLOSE;                       /* 4.7 */
                gl_stop(m);
            }
        } else if (gl_on_delay(&m->sync_ms, in->pcs_in_sync, in->dt_ms, p->sync_dwell_s)) {
            m->kg_cmd = true;                                            /* 4.6 */
        } else if (gl_reached(m->state_ms, p->sync_max_s)) {
            m->faults |= GL_FLT_SYNC_TIMEOUT;                            /* 4.6 */
            gl_stop(m);
        }
        break;

    case GL_ONLINE: {
        /* FD rev C has no rule for KG opening by itself here. State holds, 5.2 and 7.1 use kg_aux */
        float soc_stop = gl_quiet(p, in) ? p->soc_stop_quiet_pct : p->soc_stop_pct;
        bool  stop = gl_on_delay(&m->stop_ms,
                                 in->mode == GL_MODE_AUTO &&
                                 gl_reached(m->state_ms, p->min_run_min * 60.0f) &&
                                 in->soc_pct >= soc_stop &&
                                 total_kw < p->load_stop_kw,
                                 in->dt_ms, p->stop_delay_s);            /* 5.8 */
        if (mode_off || stop) {
            gl_stop(m);                                                  /* 5.8, 5.9 */
        }
        break;
    }

    case GL_UNLOAD:                                                      /* 5.6 */
        if (!in->kg_aux) {
            gl_enter(m, GL_COOLDOWN);
        } else if (in->gen_kw <= p->unload_kw || gl_reached(m->state_ms, p->unload_max_s)) {
            m->kg_cmd = false;          /* stays off, 6.4 waits here */
        }
        break;

    case GL_COOLDOWN:                                                    /* 5.7 */
        if (in->kg_aux) {
            m->state_ms = 0u;           /* not unloaded yet. 6.4: no fuel cut with KG closed */
            break;
        }
        req = gl_request(m, in, total_kw);
        if (req != GL_START_NONE) {
            m->start_reason = req;
            gl_enter(m, GL_WARMUP);
        } else if (gl_reached(m->state_ms, p->cooldown_s)) {
            gl_enter(m, GL_STOPPING);
        }
        break;

    case GL_STOPPING:                                                    /* 5.10 */
        if (stopped) {
            gl_enter(m, m->faults != 0u ? GL_LOCKOUT : GL_OFF);
        }
        break;

    case GL_LOCKOUT:                                                     /* 6.3 */
        if (reset_press && in->estop_ok && stopped && !in->kg_aux) {
            m->faults = 0u;
            gl_enter(m, GL_OFF);
        }
        break;

    default:
        gl_enter(m, GL_STOPPING);
        break;
    }
}

/* ---- section 5: PCS setpoint ---------------------------------------------- */

/* 5.5 runs in every state. Stop is checked last so it wins if the two levels are set crossed. */
static float gl_assist_kw(gl_t *m, const gl_in_t *in)
{
    if (in->soc_pct >= m->p.assist_on_pct) {
        m->assist_ok = true;
    }
    if (in->soc_pct < m->p.assist_off_pct) {
        m->assist_ok = false;
    }
    return m->assist_ok ? fminf(m->p.pcs_dis_max_kw, in->bms_dis_lim_kw) : 0.0f;
}

static void gl_pcs(gl_t *m, const gl_in_t *in, float total_kw, float assist_kw)
{
    const gl_params_t *p = &m->p;
    float dt_s  = (float)in->dt_ms / 1000.0f;
    float track = 0.0f - fminf(total_kw, GL_PCS_RANGE_KW);

    if (in->kg_aux && m->state == GL_ONLINE) {
        float target = p->gen_target_kw - total_kw;                      /* 5.3 */
        target = fminf(target, fminf(p->pcs_chg_max_kw, in->bms_chg_lim_kw));
        target = fmaxf(target, 0.0f - assist_kw);
        m->pcs_chg_kw = fminf(m->pcs_chg_kw + p->chg_ramp_kw_s * dt_s, target);      /* 5.4 */
    } else if (in->kg_aux && m->state == GL_UNLOAD && !m->unloaded) {    /* 5.6 */
        m->pcs_chg_kw = fmaxf(m->pcs_chg_kw - p->unload_ramp_kw_s * dt_s, track);
        m->unloaded = m->pcs_chg_kw <= track;
    } else {
        m->pcs_chg_kw = track;                                           /* 5.2, 5.6, 6.4 */
    }
}

/* ---- section 7: feeders --------------------------------------------------- */

/* 7.7 power-up, 7.8 E-stop: all open, nothing stored, minimum off time already served */
static void gl_feeders_open_all(gl_t *m)
{
    for (size_t i = 0u; i < GL_NFEEDERS; i++) {
        m->feeder_on[i]   = false;
        m->stored_kw[i]   = 0.0f;
        m->off_ms[i]      = UINT32_MAX;
        m->shed_soc_ms[i] = 0u;
    }
    m->overload_ms = 0u;
    m->dwell_ms    = 0u;
}

static void gl_feeders(gl_t *m, const gl_in_t *in, float total_kw, float assist_kw)
{
    const gl_params_t *p = &m->p;
    const float shed_soc[GL_NFEEDERS] = {
        0.0f, p->shed_soc_f2_pct, p->shed_soc_f3_pct, p->shed_soc_f4_pct     /* F1 not used, 1.3 */
    };
    float  cap_kw;
    bool   overload, changed = false;
    bool   soc_due[GL_NFEEDERS] = { false };
    size_t i;

    if ((m->faults & GL_FLT_ESTOP) != 0u) {                              /* 7.8 */
        gl_feeders_open_all(m);
        return;
    }

    if (in->kg_aux) {                                                    /* 7.1 */
        cap_kw = fminf(p->gen_max_kw + assist_kw, p->bus_max_kw);
    } else {
        cap_kw = fminf(p->pcs_dis_max_kw, in->bms_dis_lim_kw);
    }

    for (i = GL_F1 + 1u; i < GL_NFEEDERS; i++) {
        if (!m->feeder_on[i]) {
            gl_add_ms(&m->off_ms[i], in->dt_ms);
        }
        soc_due[i] = gl_on_delay(&m->shed_soc_ms[i], !in->kg_aux && in->soc_pct <= shed_soc[i],
                                 in->dt_ms, p->shed_soc_s);              /* 7.3 */
    }
    overload = gl_on_delay(&m->overload_ms, total_kw > cap_kw, in->dt_ms, p->shed_delay_s);  /* 7.2 */

    if (!m->feeder_on[GL_F1]) {                                          /* 7.7 */
        m->feeder_on[GL_F1] = true;
        changed = true;
    }

    /* shed: one in a scan, lowest priority first (7.4), never F1 (1.3) */
    for (i = GL_NFEEDERS - 1u; i > GL_F1 && !changed; i--) {
        if (m->feeder_on[i] && (overload || soc_due[i])) {
            m->feeder_on[i] = false;
            m->stored_kw[i] = in->feeder_kw[i];                          /* 7.4 */
            m->off_ms[i]    = 0u;
            m->overload_ms  = 0u;                                        /* 7.2 */
            changed = true;
        }
    }

    /* restore: only the highest-priority open feeder is looked at (7.5) */
    for (i = GL_F1 + 1u; i < GL_NFEEDERS && m->feeder_on[i]; i++) {
    }
    if (!changed && i < GL_NFEEDERS) {
        bool room   = total_kw + m->stored_kw[i] <= cap_kw - p->restore_margin_kw;       /* (a) */
        bool soc_ok = in->kg_aux || in->soc_pct >= shed_soc[i] + p->restore_hyst_pct;    /* (b) */
        bool dwell  = gl_on_delay(&m->dwell_ms, room && soc_ok, in->dt_ms, p->restore_dwell_s);

        if (dwell && gl_reached(m->off_ms[i], p->restore_min_s)) {
            m->feeder_on[i] = true;
            changed = true;
        }
    }
    if (changed) {
        m->dwell_ms = 0u;                                                /* 7.6 */
    }
}

/* ---- public --------------------------------------------------------------- */

void genload_defaults(gl_params_t *p)
{
    for (size_t i = 0u; i < GL_SP_COUNT; i++) {
        *(float *)((char *)p + gl_sp[i].offset) = gl_sp[i].def;
    }
}

int genload_check_params(const gl_params_t *p)
{
    for (size_t i = 0u; i < GL_SP_COUNT; i++) {
        float v = *(const float *)((const char *)p + gl_sp[i].offset);
        if (!(v >= gl_sp[i].min && v <= gl_sp[i].max)) {    /* written this way round so NaN fails */
            return (int)i + 1;
        }
    }
    return 0;
}

void genload_init(gl_t *m, const gl_params_t *p)
{
    *m = (gl_t){ 0 };
    m->p = *p;
    m->start_reason = GL_START_NONE;
    m->reset_prev = true;               /* 6.3 a button held in through power-up is not a press */
    gl_feeders_open_all(m);                                              /* 7.7 */
    gl_enter(m, GL_OFF);
}

void genload_step(gl_t *m, const gl_in_t *in, gl_out_t *out)
{
    float total_kw    = gl_feeder_total(in);
    float assist_kw   = gl_assist_kw(m, in);
    bool  reset_press = in->fault_reset && !m->reset_prev;               /* 6.3 */

    m->reset_prev = in->fault_reset;
    gl_add_ms(&m->state_ms, in->dt_ms);

    if (!gl_faults(m, in)) {                                             /* a trip goes first */
        gl_sequence(m, in, total_kw, reset_press);
    }
    gl_pcs(m, in, total_kw, assist_kw);
    gl_feeders(m, in, total_kw, assist_kw);                              /* 2.3 every mode and state */

    /* Built from the state after this scan, so a trip or starter drop-out acts at once (4.3, 6.1) */
    out->glow_cmd  = m->state == GL_PREHEAT && !gl_preheat_done(m, in);  /* 4.1 */
    out->crank_cmd = m->state == GL_CRANK;                               /* 4.2 */
    out->fuel_cmd  = gl_fuel_on(m->state);
    out->sync_req  = m->state == GL_SYNC || m->state == GL_ONLINE || m->state == GL_UNLOAD ||
                     (m->state == GL_COOLDOWN && in->kg_aux);            /* 5.1 */
    out->kg_cmd    = m->kg_cmd;
    for (size_t i = 0u; i < GL_NFEEDERS; i++) {
        out->feeder_cmd[i] = m->feeder_on[i];
    }
    out->pcs_chg_kw   = m->pcs_chg_kw;
    out->state        = m->state;
    out->start_reason = m->start_reason;
    out->faults       = m->faults;
}
```

## genload.h

[Open the file](output/genload.h) · H file, 7 KB

```
/*
 * genload.h   HPT-60 generator and load management
 * Lolo Ridge Mobile Power, PCM-4 application firmware
 *
 * Behaviour:  LRMP-FD-0612 rev C
 * Signals and setpoints: LRMP-SL-0612 rev C
 *
 * 2026-09-09  R. Brown   interface frozen for HPT-60 (io_scan and HMI build against this)
 */
#ifndef GENLOAD_H
#define GENLOAD_H

#include <stdbool.h>
#include <stdint.h>

#define GL_NFEEDERS   4u        /* index 0..3 = F1..F4 */

typedef enum {
    GL_MODE_OFF  = 0,
    GL_MODE_AUTO = 1,
    GL_MODE_HAND = 2
} gl_mode_t;

typedef enum {
    GL_OFF = 0,
    GL_PREHEAT,
    GL_CRANK,
    GL_REST,
    GL_WARMUP,
    GL_SYNC,
    GL_ONLINE,
    GL_UNLOAD,
    GL_COOLDOWN,
    GL_STOPPING,
    GL_LOCKOUT
} gl_state_t;

typedef enum {
    GL_START_NONE = 0,
    GL_START_HAND,
    GL_START_SOC,
    GL_START_LOAD,
    GL_START_TOPUP
} gl_start_t;

/* fault word, latched until reset */
#define GL_FLT_ESTOP          0x0001u
#define GL_FLT_OVERCRANK      0x0002u
#define GL_FLT_LOW_OIL        0x0004u
#define GL_FLT_HIGH_COOLANT   0x0008u
#define GL_FLT_OVERSPEED      0x0010u
#define GL_FLT_LOSS_OF_SPEED  0x0020u
#define GL_FLT_VOLT_FREQ      0x0040u
#define GL_FLT_SYNC_TIMEOUT   0x0080u
#define GL_FLT_KG_FAIL_CLOSE  0x0100u
#define GL_FLT_KG_FAIL_OPEN   0x0200u

typedef struct {
    uint32_t  dt_ms;                    /* time since last call, 100 nominal */
    uint16_t  tod_min;                  /* local time of day, 0..1439 */
    gl_mode_t mode;
    bool      estop_ok;
    bool      fault_reset;
    float     soc_pct;
    float     bms_chg_lim_kw;
    float     bms_dis_lim_kw;
    float     feeder_kw[GL_NFEEDERS];
    bool      pcs_in_sync;
    bool      kg_aux;
    float     gen_rpm;
    float     gen_oil_kpa;
    float     gen_coolant_c;
    float     gen_volts;
    float     gen_hz;
    float     gen_kw;
} gl_in_t;

typedef struct {
    bool       glow_cmd;
    bool       fuel_cmd;
    bool       crank_cmd;
    bool       sync_req;
    bool       kg_cmd;
    bool       feeder_cmd[GL_NFEEDERS];
    float      pcs_chg_kw;              /* + charge, - discharge */
    gl_state_t state;
    gl_start_t start_reason;            /* reason for the latest start */
    uint16_t   faults;
} gl_out_t;

/* Setpoints, in SP number order. All float: they map 1:1 onto the HMI register block. */
typedef struct {
    float soc_start_pct;        /* SP-01 */
    float soc_start_quiet_pct;  /* SP-02 */
    float soc_start_s;          /* SP-03 */
    float load_start_kw;        /* SP-04 */
    float load_start_s;         /* SP-05 */
    float topup_soc_pct;        /* SP-06 */
    float topup_start_min;      /* SP-07 */
    float quiet_start_min;      /* SP-08 */
    float quiet_end_min;        /* SP-09 */
    float preheat_s;            /* SP-10 */
    float preheat_skip_c;       /* SP-11 */
    float crank_max_s;          /* SP-12 */
    float crank_rest_s;         /* SP-13 */
    float crank_attempts;       /* SP-14 */
    float crank_disc_rpm;       /* SP-15 */
    float crank_inhibit_rpm;    /* SP-16 */
    float warmup_min_s;         /* SP-17 */
    float warmup_temp_c;        /* SP-18 */
    float warmup_max_s;         /* SP-19 */
    float warmup_fail_s;        /* SP-20 */
    float v_ok_lo;              /* SP-21 */
    float v_ok_hi;              /* SP-22 */
    float f_ok_lo;              /* SP-23 */
    float f_ok_hi;              /* SP-24 */
    float vf_ok_s;              /* SP-25 */
    float sync_dwell_s;         /* SP-26 */
    float sync_max_s;           /* SP-27 */
    float kg_time_s;            /* SP-28 */
    float gen_target_kw;        /* SP-29 */
    float gen_max_kw;           /* SP-30 */
    float pcs_chg_max_kw;       /* SP-31 */
    float pcs_dis_max_kw;       /* SP-32 */
    float assist_on_pct;        /* SP-33 */
    float assist_off_pct;       /* SP-34 */
    float chg_ramp_kw_s;        /* SP-35 */
    float min_run_min;          /* SP-36 */
    float soc_stop_pct;         /* SP-37 */
    float soc_stop_quiet_pct;   /* SP-38 */
    float load_stop_kw;         /* SP-39 */
    float stop_delay_s;         /* SP-40 */
    float unload_ramp_kw_s;     /* SP-41 */
    float unload_kw;            /* SP-42 */
    float unload_max_s;         /* SP-43 */
    float cooldown_s;           /* SP-44 */
    float arm_delay_s;          /* SP-45 */
    float oil_trip_kpa;         /* SP-46 */
    float oil_trip_s;           /* SP-47 */
    float coolant_trip_c;       /* SP-48 */
    float coolant_trip_s;       /* SP-49 */
    float overspeed_rpm;        /* SP-50 */
    float overspeed_s;          /* SP-51 */
    float underspeed_rpm;       /* SP-52 */
    float underspeed_s;         /* SP-53 */
    float v_trip_lo;            /* SP-54 */
    float v_trip_hi;            /* SP-55 */
    float f_trip_lo;            /* SP-56 */
    float f_trip_hi;            /* SP-57 */
    float vf_trip_s;            /* SP-58 */
    float bus_max_kw;           /* SP-59 */
    float shed_delay_s;         /* SP-60 */
    float shed_soc_f2_pct;      /* SP-61 */
    float shed_soc_f3_pct;      /* SP-62 */
    float shed_soc_f4_pct;      /* SP-63 */
    float shed_soc_s;           /* SP-64 */
    float restore_min_s;        /* SP-65 */
    float restore_dwell_s;      /* SP-66 */
    float restore_margin_kw;    /* SP-67 */
    float restore_hyst_pct;     /* SP-68 */
} gl_params_t;

/*
 * Module data. The application allocates one of these statically and only ever
 * passes its address. Members after p belong to the module author.
 */
typedef struct {
    gl_params_t p;

    /* sequence */
    gl_state_t state;
    gl_start_t start_reason;
    uint16_t   faults;
    bool       kg_cmd;
    bool       reset_prev;              /* fault_reset on the last scan */
    uint8_t    cranks;                  /* attempts made in this start */
    uint32_t   state_ms;                /* time in state */
    uint32_t   run_ms;                  /* time since starter out, fuel on */
    uint32_t   req_soc_ms;
    uint32_t   req_load_ms;
    uint32_t   req_topup_ms;
    uint32_t   vf_ok_ms;
    uint32_t   sync_ms;
    uint32_t   kg_close_ms;
    uint32_t   stop_ms;

    /* faults */
    uint32_t   oil_ms;
    uint32_t   underspeed_ms;
    uint32_t   coolant_ms;
    uint32_t   overspeed_ms;
    uint32_t   vf_trip_ms;
    uint32_t   kg_open_ms;

    /* PCS setpoint */
    float      pcs_chg_kw;
    bool       assist_ok;               /* battery assist allowed */
    bool       unloaded;                /* UNLOAD ramp has reached minus the feeder total */

    /* feeders, index 0..3 = F1..F4 */
    bool       feeder_on[GL_NFEEDERS];
    float      stored_kw[GL_NFEEDERS];  /* reading at the moment it opened */
    uint32_t   off_ms[GL_NFEEDERS];
    uint32_t   shed_soc_ms[GL_NFEEDERS];
    uint32_t   overload_ms;
    uint32_t   dwell_ms;
} gl_t;

/* Fill p with the default column of the setpoint list. */
void genload_defaults(gl_params_t *p);

/* 0 if every setpoint is inside its min..max, else the SP number of the first one that is not. */
int  genload_check_params(const gl_params_t *p);

/* Power-up. Copies p. No output is valid until the first genload_step(). */
void genload_init(gl_t *m, const gl_params_t *p);

/* One scan. Writes every member of out on every call. */
void genload_step(gl_t *m, const gl_in_t *in, gl_out_t *out);

#endif /* GENLOAD_H */
```
