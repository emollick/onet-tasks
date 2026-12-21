# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## cone\_drive.c

[Open the file](output/cone_drive.c) · C file, 20 KB

```
/*
 * File:     cone_drive.c
 * Product:  CS-400 four-row cone seeder, controller board PCB-2231 rev C
 * Document: SRS-0417 Issue B (requirements), CS-400_IO_and_scaling.xlsx,
 *           SWP-012 Issue 3 (coding rules)
 * Issue:    A, 2026-05-14, A. Morrison
 *
 * Gears the cone stepper to the ground wheel: one revolution per plot.
 *
 * Structure. cone_drive_tick() samples the inputs, then calls the handler for
 * the present state. The handler returns the steps it wants and a fault cause,
 * and the tick makes the single bsp_step_issue() or bsp_step_abort() call.
 *
 * Target. Wheel counts are summed as signed tick-to-tick differences, so the
 * 16-bit wrap has no effect. The target is worked out afresh in each tick from
 * the furthest travel since the trip, with one exact 64-bit division rounded
 * down. No rounding error is carried from tick to tick.
 *
 * Step planning. The cone does not copy the wheel speed. In each tick
 * step_plan() issues the largest batch n that is within 6 of the last one, is
 * not above the rate limit, and leaves room to ramp down to rest:
 *     n + (n - 6) + (n - 12) + ... <= target - steps issued so far
 * The cone can then always stop on the target, even if the planter stops dead
 * and the target does not move again. It follows that:
 *   - the cone is never ahead of the target, and ends on exactly 16,000;
 *   - the next batch down (n - 6) always fits, so the limit of 6 always holds;
 *   - the lag at steady speed is the stopping distance less one batch. That is
 *     184 steps at 50 steps per tick (limit 320) and about 1,140 at 120, which
 *     is below the 1,600 of the lag fault. Encoder resolution adds about one
 *     count, at most 11 steps. With less than 100 mm of start offset the plot
 *     can begin before the trip is accepted, and the lag is larger at first.
 *
 * Homing uses the same planner. Its end point is the search limit until the
 * flag edge is seen, and then 180 steps on from the edge.
 */
#include "cone_drive.h"
#include "bsp_cone.h"

#include <stddef.h>

/* Time base */
#define TICK_MS              10U      /* ms, CD-01                           */

/* Motion, in steps or in steps per tick */
#define CONE_REV_STEPS       16000U   /* steps, SRS-0417 section 1           */
#define RATE_MAX_STEPS       120U     /* steps per tick, CD-10               */
#define RATE_CHANGE_STEPS    6U       /* steps per tick per tick, CD-10      */
#define PLAN_TRIES_MAX       (2U * RATE_CHANGE_STEPS) /* width of the window */

/* Homing */
#define HOME_RATE_STEPS      20U      /* steps per tick, CD-20               */
#define HOME_STOP_STEPS      180U     /* steps after the leading edge, CD-22 */
#define HOME_SEARCH_STEPS    17600U   /* steps, CD-23                        */

/*
 * Driver enable to first step, CD-11 and IO list J4-3. The motor is enabled in
 * cone_drive_home(), between ticks, so 20 ms is two quiet ticks at the least.
 * The third covers jitter in when the task reaches the call and the tick.
 */
#define DRV_ENABLE_MS        20U      /* ms                                  */
#define DRV_ENABLE_TICKS     ((DRV_ENABLE_MS / TICK_MS) + 1U)

/* Trip and plot */
#define TRIP_FILTER_TICKS    3U       /* ticks, CD-30                        */
#define SOLENOID_MS          250U     /* ms, CD-32                           */
#define SOLENOID_TICKS       (SOLENOID_MS / TICK_MS)
#define INDEX_CHECK_TICKS    2U       /* ticks after the last steps, CD-45   */

/* Faults */
#define DRV_FAULT_TICKS      2U       /* ticks, CD-61                        */
#define LAG_LIMIT_STEPS      1600U    /* steps, CD-63                        */
#define LAG_FAULT_TICKS      10U      /* ticks, CD-63                        */

/* Configuration limits, inclusive, from the Parameters sheet */
#define COUNTS_PER_100M_MIN  100000U  /* counts                              */
#define COUNTS_PER_100M_MAX  160000U  /* counts                              */
#define PLOT_LENGTH_MIN_MM   1500U    /* mm                                  */
#define PLOT_LENGTH_MAX_MM   15000U   /* mm                                  */
#define START_OFFSET_MAX_MM  1000U    /* mm, the minimum is 0                */
#define CAL_LENGTH_MM        100000U  /* mm in the 100 m calibration run     */

/* Wheel counter, bsp_cone.h: 16 bits, free running */
#define WHEEL_SPAN_COUNTS    65536    /* counts                              */
#define WHEEL_HALF_COUNTS    (WHEEL_SPAN_COUNTS / 2)

/*
 * Ground travel since a trip origin. Largest value: the sum would overflow
 * only beyond 2^31 counts, which is 1,342 km at 160,000 counts per 100 m, net,
 * inside one plot. Vibration at standstill cancels out and does not add up.
 */
typedef struct {
    int32_t now_counts;
    int32_t furthest_counts;          /* never below 0                       */
} travel_t;

typedef struct {
    cone_cfg_t   cfg;
    travel_t     trip_travel;         /* from the first active tick, CD-31   */
    travel_t     plot_travel;         /* from the origin of the present plot */
    uint32_t     plots_done;
    uint32_t     missed_trips;
    cone_state_t state;
    cone_fault_t fault;
    uint16_t     wheel_last_counts;
    uint16_t     cone_steps;          /* CD-70                               */
    uint16_t     target_steps;        /* valid in RUN                        */
    uint16_t     home_end_steps;      /* where homing stops or gives up      */
    uint16_t     batch_steps;         /* issued in the previous tick         */
    uint8_t      enable_ticks;        /* still to wait before the first step */
    uint8_t      solenoid_ticks;      /* still to hold the funnel up         */
    uint8_t      rest_ticks;          /* since the last steps of the plot    */
    uint8_t      trip_ticks;          /* agreeing samples so far             */
    uint8_t      drv_fault_ticks;
    uint8_t      lag_ticks;
    bool         cfg_valid;
    bool         trip_armed;
    bool         flag_left;           /* flag seen absent in this homing     */
    bool         edge_found;
} cone_data_t;

static cone_data_t drive;             /* must stay within 128 bytes, CD-80   */

/* ---- Inputs, with the polarity from the IO list ------------------------ */

static bool trip_pressed(void)
{
    return !bsp_trip_level();         /* TRIP_N, low = pressed               */
}

static bool flag_present(void)
{
    return bsp_index_level();         /* INDEX, high = flag present          */
}

static bool drv_fault_active(void)
{
    return !bsp_drv_fault_level();    /* DRV_FAULT_N, low = fault            */
}

/* CD-61. Runs in every state so that the two ticks are always consecutive. */
static bool drv_fault_confirmed(void)
{
    if (!drv_fault_active()) {
        drive.drv_fault_ticks = 0U;
    } else if (drive.drv_fault_ticks < DRV_FAULT_TICKS) {
        drive.drv_fault_ticks++;
    } else {
        /* Saturated: the input may stay active for any length of time. */
    }
    return drive.drv_fault_ticks >= DRV_FAULT_TICKS;
}

/*
 * CD-42. Counts moved since the previous tick, negative backward. The modulo
 * 65536 difference is right through a wrap as long as the wheel moves less
 * than 32,768 counts in a tick. At 5 m/s it moves 80.
 */
static int32_t wheel_delta_counts(void)
{
    const uint16_t wheel_counts = bsp_wheel_count();
    int32_t delta_counts =
        (int32_t)(uint16_t)(wheel_counts - drive.wheel_last_counts);

    if (delta_counts >= WHEEL_HALF_COUNTS) {
        delta_counts -= WHEEL_SPAN_COUNTS;
    }
    drive.wheel_last_counts = wheel_counts;
    return delta_counts;
}

/* CD-41. Only the furthest point drives the cone, so rolling back holds it. */
static void travel_add(travel_t *travel, int32_t delta_counts)
{
    travel->now_counts += delta_counts;
    if (travel->now_counts > travel->furthest_counts) {
        travel->furthest_counts = travel->now_counts;
    }
}

/*
 * CD-30. Returns true in the tick that accepts a trip. While armed the filter
 * counts active samples, otherwise inactive ones, and a sample of the other
 * kind starts the count again. It is not armed at power-up, so a switch that
 * is already held down cannot start a plot.
 */
static bool trip_accepted(int32_t delta_counts)
{
    const bool pressed = trip_pressed();

    if (pressed != drive.trip_armed) {
        drive.trip_ticks = 0U;
        return false;
    }
    drive.trip_ticks++;
    if (drive.trip_ticks == 1U) {
        /* CD-31: the origin is this tick, not the one that accepts. */
        drive.trip_travel.now_counts = 0;
        drive.trip_travel.furthest_counts = 0;
    } else {
        travel_add(&drive.trip_travel, delta_counts);
    }
    if (drive.trip_ticks < TRIP_FILTER_TICKS) {
        return false;
    }
    drive.trip_ticks = 0U;
    drive.trip_armed = !drive.trip_armed;
    return pressed;
}

/* ---- Motion ------------------------------------------------------------ */

/*
 * Steps needed to issue batch_steps and then ramp down to rest, CD-10:
 * n + (n - 6) + ... over the k + 1 terms that are not negative, k = n / 6.
 * Largest value: 1,260 at n = 120.
 */
static uint32_t ramp_down_steps(uint32_t batch_steps)
{
    const uint32_t k = batch_steps / RATE_CHANGE_STEPS;

    return ((k + 1U) * batch_steps) -
           ((RATE_CHANGE_STEPS * k * (k + 1U)) / 2U);
}

/*
 * CD-10, CD-43, CD-44. Largest batch that still lets the cone stop within
 * remaining_steps. The method is explained in the file header. The search
 * cannot run out: the previous call left enough room for the lowest batch in
 * the window, and remaining_steps never shrinks except by what was issued.
 */
static uint16_t step_plan(uint32_t remaining_steps, uint32_t rate_max_steps)
{
    uint32_t batch_steps = (uint32_t)drive.batch_steps + RATE_CHANGE_STEPS;
    uint32_t tries;

    if (batch_steps > rate_max_steps) {
        batch_steps = rate_max_steps;
    }
    for (tries = 0U; tries < PLAN_TRIES_MAX; tries++) {
        if ((batch_steps == 0U) ||
            (ramp_down_steps(batch_steps) <= remaining_steps)) {
            break;
        }
        batch_steps--;
    }
    return (uint16_t)batch_steps;
}

/*
 * CD-40. Cone target for the furthest travel of this plot. Travel and lengths
 * are compared in counts x 100,000 mm, where both are whole numbers.
 * Largest values: travel 2^31 x 100,000 = 2.1e14, 64 bits. Offset
 * 1,000 x 160,000 = 1.6e8 and plot 15,000 x 160,000 = 2.4e9, both below
 * 2^32 = 4.29e9. Numerator of the division 2.4e9 x 16,000 = 3.8e13, 64 bits.
 * This is the only 64-bit division in the module (SWP-012 rule 2.4).
 */
static uint16_t plot_target_steps(void)
{
    const uint64_t travel =
        (uint64_t)drive.plot_travel.furthest_counts * CAL_LENGTH_MM;
    const uint32_t offset =
        drive.cfg.start_offset_mm * drive.cfg.counts_per_100m;
    const uint32_t plot =
        drive.cfg.plot_length_mm * drive.cfg.counts_per_100m;
    uint64_t target_steps;

    if (travel <= offset) {
        target_steps = 0U;
    } else if ((travel - offset) >= plot) {
        target_steps = CONE_REV_STEPS;
    } else {
        target_steps = ((travel - offset) * CONE_REV_STEPS) / plot;
    }
    return (uint16_t)target_steps;
}

/* ---- State handlers, called from the tick ------------------------------ */

/* CD-20 to CD-23. */
static cone_fault_t homing_tick(uint16_t *batch_steps)
{
    const bool on_flag = flag_present();
    uint16_t remaining_steps;

    /* CD-21: a flag the cone started on does not count until it was left. */
    if (!on_flag) {
        drive.flag_left = true;
    } else if (drive.flag_left && !drive.edge_found) {
        drive.edge_found = true;
        /* CD-22. Largest value: 17,600 + 180 = 17,780, fits 16 bits. */
        drive.home_end_steps = (uint16_t)(drive.cone_steps + HOME_STOP_STEPS);
    } else {
        /* Still on the starting flag, or already stopping on the right one. */
    }

    if (drive.enable_ticks > 0U) {    /* CD-11 */
        drive.enable_ticks--;
        return CONE_FLT_NONE;
    }

    /* All steps counted in cone_steps have been played out by this tick. */
    remaining_steps = (uint16_t)(drive.home_end_steps - drive.cone_steps);
    if (remaining_steps > 0U) {
        *batch_steps = step_plan(remaining_steps, HOME_RATE_STEPS);
        return CONE_FLT_NONE;
    }
    if (!drive.edge_found) {
        return CONE_FLT_HOME;         /* CD-23, CD-62 */
    }
    drive.cone_steps = 0U;            /* CD-70 */
    drive.state = CONE_ST_READY;
    return CONE_FLT_NONE;
}

/* CD-40 to CD-44, CD-63. One tick of following the ground wheel. */
static cone_fault_t plot_follow(uint16_t *batch_steps)
{
    uint32_t remaining_steps;
    uint16_t planned_steps;

    drive.target_steps = plot_target_steps();
    /* Never negative: targets only rise, and the cone never passes one. */
    remaining_steps = (uint32_t)drive.target_steps - drive.cone_steps;
    planned_steps = step_plan(remaining_steps, RATE_MAX_STEPS);

    if ((remaining_steps - planned_steps) > LAG_LIMIT_STEPS) {
        drive.lag_ticks++;
    } else {
        drive.lag_ticks = 0U;
    }
    if (drive.lag_ticks >= LAG_FAULT_TICKS) {
        return CONE_FLT_LAG;          /* the planned batch is not issued */
    }
    *batch_steps = planned_steps;
    return CONE_FLT_NONE;
}

/* CD-45, CD-64. The revolution has been issued. Wait, then check the flag. */
static cone_fault_t plot_check(void)
{
    drive.rest_ticks++;
    if (drive.rest_ticks < INDEX_CHECK_TICKS) {
        return CONE_FLT_NONE;
    }
    if (!flag_present()) {
        return CONE_FLT_INDEX;
    }
    drive.plots_done++;
    drive.state = CONE_ST_READY;
    return CONE_FLT_NONE;
}

/* CD-32. The wheel may have passed the start offset already, so follow now. */
static cone_fault_t plot_start(uint16_t *batch_steps)
{
    drive.state = CONE_ST_RUN;
    drive.plot_travel = drive.trip_travel; /* CD-31 */
    drive.cone_steps = 0U;            /* CD-70 */
    drive.rest_ticks = 0U;
    drive.lag_ticks = 0U;
    drive.solenoid_ticks = SOLENOID_TICKS;
    bsp_funnel_solenoid(true);
    return plot_follow(batch_steps);
}

static cone_fault_t run_tick(bool trip, int32_t delta_counts,
                             uint16_t *batch_steps)
{
    if (trip) {
        drive.missed_trips++;         /* CD-33 */
    }
    /* CD-32. Always done within RUN: a revolution takes over 130 ticks. */
    if (drive.solenoid_ticks > 0U) {
        drive.solenoid_ticks--;
        if (drive.solenoid_ticks == 0U) {
            bsp_funnel_solenoid(false);
        }
    }
    travel_add(&drive.plot_travel, delta_counts);
    if (drive.cone_steps >= CONE_REV_STEPS) {
        return plot_check();
    }
    return plot_follow(batch_steps);
}

/* CD-50. Ramp down. The batch of the previous tick has been played out. */
static void stopping_tick(uint16_t *batch_steps)
{
    if (drive.batch_steps > RATE_CHANGE_STEPS) {
        *batch_steps = (uint16_t)(drive.batch_steps - RATE_CHANGE_STEPS);
    } else {
        bsp_motor_enable(false);
        drive.state = CONE_ST_IDLE;
    }
}

static cone_fault_t state_tick(bool trip, int32_t delta_counts,
                               uint16_t *batch_steps)
{
    cone_fault_t cause = CONE_FLT_NONE;

    switch (drive.state) {
    case CONE_ST_HOMING:
        cause = homing_tick(batch_steps);
        break;
    case CONE_ST_READY:
        if (trip) {
            cause = plot_start(batch_steps);
        }
        break;
    case CONE_ST_RUN:
        cause = run_tick(trip, delta_counts, batch_steps);
        break;
    case CONE_ST_STOPPING:
        stopping_tick(batch_steps);
        break;
    case CONE_ST_IDLE:
    case CONE_ST_FAULT:
    default:
        /* At rest. CD-33: a trip here is ignored and not counted. */
        break;
    }
    return cause;
}

/* CD-60. */
static void fault_raise(cone_fault_t cause)
{
    bsp_step_abort();
    bsp_motor_enable(false);
    bsp_funnel_solenoid(false);
    drive.fault = cause;
    drive.state = CONE_ST_FAULT;
}

/* ---- Configuration ----------------------------------------------------- */

/* Limits are inclusive (Parameters sheet). */
static bool cfg_in_range(const cone_cfg_t *cfg)
{
    return (cfg != NULL) &&
           (cfg->counts_per_100m >= COUNTS_PER_100M_MIN) &&
           (cfg->counts_per_100m <= COUNTS_PER_100M_MAX) &&
           (cfg->plot_length_mm >= PLOT_LENGTH_MIN_MM) &&
           (cfg->plot_length_mm <= PLOT_LENGTH_MAX_MM) &&
           (cfg->start_offset_mm <= START_OFFSET_MAX_MM);
}

static cone_result_t cfg_accept(const cone_cfg_t *cfg)
{
    if (!cfg_in_range(cfg)) {
        return CONE_ERR_PARAM;        /* CD-03: the old one stays in force */
    }
    drive.cfg = *cfg;
    drive.cfg_valid = true;
    return CONE_OK;
}

/* ---- Public functions -------------------------------------------------- */

/* CD-02. */
cone_result_t cone_drive_init(const cone_cfg_t *cfg)
{
    static const cone_data_t power_up = { .state = CONE_ST_IDLE,
                                          .fault = CONE_FLT_NONE };

    bsp_motor_enable(false);
    bsp_funnel_solenoid(false);
    drive = power_up;                 /* everything not named is 0 or false */
    return cfg_accept(cfg);
}

/*
 * CD-03. No copy is needed to hold a change back until the next trip, because
 * the states that accept a change are never in the middle of a plot.
 */
cone_result_t cone_drive_configure(const cone_cfg_t *cfg)
{
    if ((drive.state != CONE_ST_IDLE) && (drive.state != CONE_ST_READY)) {
        return CONE_ERR_STATE;
    }
    return cfg_accept(cfg);
}

/* CD-20. */
cone_result_t cone_drive_home(void)
{
    if (!drive.cfg_valid) {
        return CONE_ERR_PARAM;        /* CD-02 */
    }
    if ((drive.state != CONE_ST_IDLE) && (drive.state != CONE_ST_READY)) {
        return CONE_ERR_STATE;
    }
    if (drive.state == CONE_ST_IDLE) {
        bsp_motor_enable(true);       /* CD-11, already on in READY */
        drive.enable_ticks = DRV_ENABLE_TICKS;
    }
    drive.cone_steps = 0U;            /* CD-70 */
    drive.home_end_steps = HOME_SEARCH_STEPS;
    drive.flag_left = false;
    drive.edge_found = false;
    drive.state = CONE_ST_HOMING;
    return CONE_OK;
}

/* CD-50. The ramp itself is run by the tick. */
void cone_drive_stop(void)
{
    if ((drive.state == CONE_ST_HOMING) || (drive.state == CONE_ST_READY) ||
        (drive.state == CONE_ST_RUN)) {
        bsp_funnel_solenoid(false);
        drive.state = CONE_ST_STOPPING;
    }
}

/* CD-65. */
cone_result_t cone_drive_clear_fault(void)
{
    if (drive.state != CONE_ST_FAULT) {
        return CONE_ERR_STATE;
    }
    if (drv_fault_active()) {
        return CONE_ERR_ACTIVE;
    }
    drive.fault = CONE_FLT_NONE;
    drive.state = CONE_ST_IDLE;
    return CONE_OK;
}

/* CD-01. */
void cone_drive_tick(void)
{
    cone_fault_t cause = CONE_FLT_NONE;
    uint16_t batch_steps = 0U;
    int32_t delta_counts;
    bool trip;

    /* CD-61: first in the tick. CD-60: a latched fault is not replaced. */
    if (drv_fault_confirmed() && (drive.state != CONE_ST_FAULT)) {
        cause = CONE_FLT_DRIVER;
    }

    /* Sampled in every state and in the fault tick too: CD-30, CD-42. */
    delta_counts = wheel_delta_counts();
    trip = trip_accepted(delta_counts);

    if (cause == CONE_FLT_NONE) {
        cause = state_tick(trip, delta_counts, &batch_steps);
    }
    if (cause == CONE_FLT_NONE) {
        bsp_step_issue(batch_steps);
        /* Largest value: 17,780 at the end of homing, fits 16 bits. */
        drive.cone_steps = (uint16_t)(drive.cone_steps + batch_steps);
    } else {
        fault_raise(cause);           /* batch_steps is 0 with any fault */
    }
    drive.batch_steps = batch_steps;
}

/* CD-70. */
void cone_drive_get_status(cone_status_t *out)
{
    if (out == NULL) {
        return;
    }
    out->state = drive.state;
    out->fault = drive.fault;
    out->cone_steps = drive.cone_steps;
    out->lag_steps = 0;
    if (drive.state == CONE_ST_RUN) {
        out->lag_steps =
            (int32_t)drive.target_steps - (int32_t)drive.cone_steps;
    }
    out->plots_done = drive.plots_done;
    out->missed_trips = drive.missed_trips;
}
```

## test\_cone\_drive.c

[Open the file](output/test_cone_drive.c) · C file, 56 KB

```
/*
 * File:     test_cone_drive.c
 * Product:  CS-400 four-row cone seeder, controller board PCB-2231 rev C
 * Document: SRS-0417 Issue B (requirements), CS-400_IO_and_scaling.xlsx,
 *           SWP-012 Issue 3 section 5 (unit test rules)
 * Issue:    A, 2026-05-14, A. Morrison
 *
 * Host unit tests of cone_drive.c through its public functions and the
 * simulated board below. Run with "make test" in a folder that also holds
 * field_log_2026-04-29.csv, which the CD-91 test replays.
 *
 * Simulated board. The cone has a real position, so the home flag appears and
 * disappears as it turns. A batch of steps is played out between one tick and
 * the next. board_tick() watches every tick of every test and counts breaches
 * of the rules that always hold:
 *   bad_calls  not exactly one bsp_step_issue(), or one abort in a fault tick
 *   bad_rate   more than 120 steps, or a change of more than 6 (CD-10)
 *   bad_motor  enable wrong for the state, steps within 20 ms of enabling, or
 *              switched off with steps still to play out (CD-11, CD-50)
 *   bad_status cone_steps or lag_steps wrong (CD-70)
 *   bad_target target not as worked out here from the wheel, or cone ahead of
 *              it (CD-40 to CD-43)
 * Every test that ticks ends with CHECK_BOARD(), which requires all five to be
 * zero. The table lists only the tests aimed at each requirement.
 *
 * Requirement  Tests
 * -----------  -----------------------------------------------------------
 * CD-01        CD01_one_issue_per_tick_in_every_state
 *              CD01_fault_tick_aborts_instead
 * CD-02        CD02_init_outputs_state_and_counters
 *              CD02_bad_config_blocks_homing
 * CD-03        CD03_limits_at_and_just_past
 *              CD03_accepted_in_idle_and_ready_only
 *              CD03_rejected_config_leaves_old_in_force
 * CD-10        CD10_planter_stops_dead_at_full_rate
 *              CD10_limits_hold_at_uneven_speed
 * CD-11        CD11_first_step_after_enable_delay
 *              CD01_one_issue_per_tick_in_every_state
 * CD-20        CD20_home_accepted_in_idle_and_ready_only
 *              CD20_homing_speed
 * CD-21        CD21_start_on_flag_goes_round
 * CD-22        CD22_stops_180_after_edge
 * CD-23        CD23_edge_at_search_limit, CD23_no_edge_within_limit
 * CD-30        CD30_three_active_ticks, CD30_three_inactive_ticks_to_rearm
 *              CD30_held_at_power_up, CD30_filtered_outside_ready
 * CD-31        CD31_origin_is_first_active_tick
 * CD-32        CD32_solenoid_250_ms
 * CD-33        CD33_missed_trips_counted_in_run_only
 * CD-40        CD40_target_against_travel
 *              CD40_no_rounding_build_up
 * CD-41        CD41_stop_and_roll_back, CD41_peak_before_acceptance
 *              CD41_long_stop
 * CD-42        CD42_counter_wrap_forward, CD42_counter_wrap_backward
 * CD-43        CD43_lag_at_steady_speed
 * CD-44        CD44_exact_steps_over_many_plots, CD43_lag_at_steady_speed
 * CD-45        CD45_flag_read_in_second_tick
 *              CD44_exact_steps_over_many_plots
 * CD-50        CD50_stop_from_run, CD50_stop_from_homing_and_ready
 *              CD50_stop_during_flag_check
 *              CD50_no_effect_in_other_states
 * CD-60        CD60_fault_switches_off_and_latches
 *              CD60_first_fault_is_kept
 * CD-61        CD61_one_tick_is_ignored_two_fault
 *              CD61_raised_in_every_state, CD61_tested_first
 * CD-62        CD23_edge_at_search_limit, CD23_no_edge_within_limit
 * CD-63        CD63_lag_limit_and_duration
 *              CD63_no_fault_at_maximum_step_rate
 * CD-64        CD64_slip_at_and_past_flag_edge
 * CD-65        CD65_clear_fault
 * CD-70        CD70_cone_steps_and_lag, CD70_counts_from_power_up
 * CD-91        CD91_field_log_2026_04_29
 */
#include <stdlib.h>
#include <string.h>

#include "bsp_cone.h"
#include "cone_drive.h"
#include "nv_test.h"

/* From SRS-0417 and the IO list, typed in here independently of the module. */
#define REV         16000L     /* steps per revolution                      */
#define FLAG_WIDTH  400L       /* steps                                     */
#define LOG_FILE    "field_log_2026-04-29.csv"

static const cone_cfg_t cfg_field = { 128342U, 5000U, 300U };
/* 1 count = 1 mm, and one count is 16,000 / 1,500 = 32/3 steps. */
static const cone_cfg_t cfg_short = { 100000U, 1500U, 300U };
/* 1.6 counts = 1 mm, so one count is 16,000 / 24,000 = 2/3 of a step. */
static const cone_cfg_t cfg_long = { 160000U, 15000U, 0U };

/* ---- Simulated board --------------------------------------------------- */

typedef enum { FLAG_CONE, FLAG_ABSENT, FLAG_PRESENT, FLAG_FROM } flag_mode_t;

typedef struct {
    long long   wheel;         /* true wheel position, counts               */
    bool        trip_level;
    bool        drv_level;
    bool        motor;
    bool        solenoid;
    long        cone;          /* true cone position, leading edge at 0     */
    flag_mode_t flag_mode;
    long        flag_from;     /* cone position from which FLAG_FROM is on  */
    long        tick;          /* number of ticks completed                 */
    long        motor_on_tick;
    bool        in_tick;
    int         issues;        /* calls in this tick                        */
    int         aborts;
    long        batch;         /* steps issued in the latest tick           */
    long        steps;         /* since homing or plot start, counted here  */
    long        rate_max;
    bool        tracking;      /* origin and cfg below are valid            */
    cone_cfg_t  cfg;
    long long   origin;
    long long   furthest;
    long        target;
    long        lag_max;
    int         bad_calls;
    int         bad_rate;
    int         bad_motor;
    int         bad_status;
    int         bad_target;
} board_t;

static board_t board;

uint16_t bsp_wheel_count(void)
{
    /* Conversion to an unsigned type is modulo 65,536, like the timer. */
    return (uint16_t)board.wheel;
}

bool bsp_trip_level(void) { return board.trip_level; }
bool bsp_drv_fault_level(void) { return board.drv_level; }

bool bsp_index_level(void)
{
    const long angle = ((board.cone % REV) + REV) % REV;

    switch (board.flag_mode) {
    case FLAG_ABSENT:  return false;
    case FLAG_PRESENT: return true;
    case FLAG_FROM:    return board.cone >= board.flag_from;
    case FLAG_CONE:
    default:           return angle < FLAG_WIDTH;
    }
}

void bsp_step_issue(uint16_t n)
{
    board.issues++;
    if (!board.in_tick) {
        board.bad_calls++;
    }
    if ((n > 120U) || (labs((long)n - board.batch) > 6L)) {
        board.bad_rate++;
    }
    if ((n > 0U) &&
        (!board.motor || ((board.tick - board.motor_on_tick) * 10L < 20L))) {
        board.bad_motor++;
    }
    board.batch = n;
}

void bsp_step_abort(void)
{
    board.aborts++;
    board.batch = 0;
}

void bsp_motor_enable(bool on)
{
    if (on && !board.motor) {
        board.motor_on_tick = board.tick;
    }
    board.motor = on;
}

void bsp_funnel_solenoid(bool on) { board.solenoid = on; }

/* ---- Helpers ----------------------------------------------------------- */

static cone_status_t status(void)
{
    cone_status_t s;

    memset(&s, 0xA5, sizeof s);
    cone_drive_get_status(&s);
    return s;
}

/* CD-40: 16,000 x (travel - offset) / plot length, rounded down, 0..16,000. */
static long target_for(const cone_cfg_t *cfg, long long travel_counts)
{
    const long long per_mm = (long long)cfg->counts_per_100m; /* x 1e-5 */
    const long long past =
        (travel_counts * 100000LL) - (cfg->start_offset_mm * per_mm);
    long long steps;

    if (past <= 0) {
        return 0;
    }
    steps = (past * REV) / (cfg->plot_length_mm * per_mm);
    return (steps > REV) ? REV : (long)steps;
}

static void check_target(const cone_status_t *s)
{
    const long long travel = board.wheel - board.origin;

    if (travel > board.furthest) {
        board.furthest = travel;
    }
    board.target = target_for(&board.cfg, board.furthest);
    if ((s->lag_steps != board.target - board.steps) ||
        (board.steps > board.target)) {
        board.bad_target++;
    }
    if (board.target - board.steps > board.lag_max) {
        board.lag_max = board.target - board.steps;
    }
}

/* One 10 ms tick, then the 10 ms in which its steps are played out. */
static void board_tick(void)
{
    const cone_state_t before = status().state;
    cone_status_t s;
    bool fault_tick;
    bool motor_due;

    board.issues = 0;
    board.aborts = 0;
    board.in_tick = true;
    cone_drive_tick();
    board.in_tick = false;
    s = status();

    fault_tick = (s.state == CONE_ST_FAULT) && (before != CONE_ST_FAULT);
    if ((board.issues != (fault_tick ? 0 : 1)) ||
        (board.aborts != (fault_tick ? 1 : 0))) {
        board.bad_calls++;
    }
    motor_due = (s.state == CONE_ST_HOMING) || (s.state == CONE_ST_READY) ||
                (s.state == CONE_ST_RUN) || (s.state == CONE_ST_STOPPING);
    if ((board.motor != motor_due) || (!board.motor && (board.batch > 0))) {
        board.bad_motor++;
    }

    if (((before == CONE_ST_READY) && (s.state == CONE_ST_RUN)) ||
        ((before == CONE_ST_HOMING) && (s.state == CONE_ST_READY))) {
        board.steps = 0;
    }
    board.steps += board.batch;
    if (board.batch > board.rate_max) {
        board.rate_max = board.batch;
    }
    if ((s.cone_steps != board.steps) ||
        ((s.state != CONE_ST_RUN) && (s.lag_steps != 0))) {
        board.bad_status++;
    }
    if (board.tracking && (s.state == CONE_ST_RUN)) {
        check_target(&s);
    }
    board.cone += board.batch;
    board.tick++;
}

static void ticks(long n)
{
    while (n-- > 0) {
        board_tick();
    }
}

static void move(long counts)
{
    board.wheel += counts;
    board_tick();
}

#define CHECK_BOARD()                                                       \
    do {                                                                    \
        NV_CHECK_EQ(board.bad_calls, 0);                                    \
        NV_CHECK_EQ(board.bad_rate, 0);                                     \
        NV_CHECK_EQ(board.bad_motor, 0);                                    \
        NV_CHECK_EQ(board.bad_status, 0);                                   \
        NV_CHECK_EQ(board.bad_target, 0);                                   \
    } while (0)

/* A fresh board with nothing pressed. The edge is 136 steps ahead: 6 + 12 +
 * 18 + 5 x 20, so homing sees it at exactly cone position 0. */
static void board_reset(void)
{
    memset(&board, 0, sizeof board);
    board.trip_level = true;
    board.drv_level = true;
    board.cone = -136;
}

static void power_up(const cone_cfg_t *cfg)
{
    board_reset();
    board.cfg = *cfg;
    NV_CHECK_EQ(cone_drive_init(cfg), CONE_OK);
}

static cone_result_t home(void)
{
    const cone_result_t result = cone_drive_home();

    if (result == CONE_OK) {
        board.steps = 0;
    }
    return result;
}

/* Tick until the state is reached. Returns the ticks taken, or -1. */
static long wait_for(cone_state_t state, long limit)
{
    long n;

    for (n = 0; n < limit; n++) {
        if (status().state == state) {
            return n;
        }
        board_tick();
    }
    return (status().state == state) ? n : -1;
}

static void make_ready(const cone_cfg_t *cfg)
{
    power_up(cfg);
    NV_CHECK_EQ(home(), CONE_OK);
    NV_CHECK(wait_for(CONE_ST_READY, 1200) > 0);
}

/* Press for three ticks with the wheel moving, then let go. */
static void trip(long counts_per_tick)
{
    int i;

    board.trip_level = false;
    for (i = 0; i < 3; i++) {
        board.wheel += counts_per_tick;
        if (i == 0) {
            board.origin = board.wheel;
            board.furthest = 0;
            board.tracking = true;
        }
        board_tick();
    }
    board.trip_level = true;
}

static void make_run(const cone_cfg_t *cfg)
{
    make_ready(cfg);
    trip(0);
    NV_CHECK_EQ(status().state, CONE_ST_RUN);
}

/* Drive on at a steady speed until the plot is over. Returns the state. */
static cone_state_t finish_plot(long counts_per_tick)
{
    long n;

    for (n = 0; (n < 100000) && (status().state == CONE_ST_RUN); n++) {
        move(counts_per_tick);
    }
    return status().state;
}

/* Drive on at field speed until the cone has made this many steps. */
static void drive_to(long steps)
{
    long n;

    for (n = 0; (n < 5000) && (board.steps < steps); n++) {
        move(17);
    }
    NV_CHECK(board.steps >= steps);
}

/* Put the module into any state. The trip switch is released. */
static void make_state(cone_state_t state)
{
    switch (state) {
    case CONE_ST_HOMING:
        power_up(&cfg_field);
        NV_CHECK_EQ(home(), CONE_OK);
        ticks(8);
        break;
    case CONE_ST_READY:
        make_ready(&cfg_field);
        break;
    case CONE_ST_RUN:
        make_run(&cfg_field);
        drive_to(2000);
        break;
    case CONE_ST_STOPPING:
        make_state(CONE_ST_RUN);
        cone_drive_stop();
        board_tick();
        break;
    case CONE_ST_FAULT:
        make_ready(&cfg_field);
        board.drv_level = false;
        ticks(2);
        board.drv_level = true;
        board_tick();
        break;
    case CONE_ST_IDLE:
    default:
        power_up(&cfg_field);
        ticks(5);
        break;
    }
    NV_CHECK_EQ(status().state, state);
}

static const cone_state_t all_states[] = {
    CONE_ST_IDLE, CONE_ST_HOMING, CONE_ST_READY,
    CONE_ST_RUN, CONE_ST_STOPPING, CONE_ST_FAULT
};
#define STATE_COUNT (sizeof all_states / sizeof all_states[0])

/* ---- General ----------------------------------------------------------- */

/* Also CD-11: board_tick() checks the motor enable against the state. */
NV_TEST(CD01_one_issue_per_tick_in_every_state)
{
    size_t i;
    int n;

    for (i = 0; i < STATE_COUNT; i++) {
        make_state(all_states[i]);
        for (n = 0; n < 4; n++) {
            board_tick();
            NV_CHECK_EQ(board.issues, 1);
            NV_CHECK_EQ(board.aborts, 0);
        }
        CHECK_BOARD();
    }
    make_state(CONE_ST_READY);        /* at rest: the batch is 0 */
    ticks(50);
    NV_CHECK_EQ(board.batch, 0);
    NV_CHECK_EQ(board.steps, 0);
}

NV_TEST(CD01_fault_tick_aborts_instead)
{
    make_state(CONE_ST_RUN);
    board.drv_level = false;
    move(17);
    NV_CHECK_EQ(board.issues, 1);
    move(17);
    NV_CHECK_EQ(board.issues, 0);
    NV_CHECK_EQ(board.aborts, 1);
    move(17);                         /* latched: back to one issue of 0 */
    NV_CHECK_EQ(board.issues, 1);
    NV_CHECK_EQ(board.aborts, 0);
    NV_CHECK_EQ(board.batch, 0);
    CHECK_BOARD();
}

NV_TEST(CD02_init_outputs_state_and_counters)
{
    cone_status_t s;

    /* Dirty everything first: a plot done, a missed trip, then a fault. */
    make_run(&cfg_field);
    move(17);
    move(17);
    move(17);
    board.tracking = false;
    board.trip_level = false;
    ticks(3);
    board.trip_level = true;
    NV_CHECK_EQ(finish_plot(17), CONE_ST_READY);
    NV_CHECK_EQ(status().plots_done, 1);
    NV_CHECK_EQ(status().missed_trips, 1);
    board.drv_level = false;
    ticks(2);
    board.drv_level = true;
    NV_CHECK_EQ(status().fault, CONE_FLT_DRIVER);

    board.motor = true;               /* as if left on by a boot loader */
    board.solenoid = true;
    NV_CHECK_EQ(cone_drive_init(&cfg_field), CONE_OK);
    s = status();
    NV_CHECK(!board.motor);
    NV_CHECK(!board.solenoid);
    NV_CHECK_EQ(s.state, CONE_ST_IDLE);
    NV_CHECK_EQ(s.fault, CONE_FLT_NONE);
    NV_CHECK_EQ(s.cone_steps, 0);
    NV_CHECK_EQ(s.lag_steps, 0);
    NV_CHECK_EQ(s.plots_done, 0);
    NV_CHECK_EQ(s.missed_trips, 0);
}

NV_TEST(CD02_bad_config_blocks_homing)
{
    cone_cfg_t bad = cfg_field;

    board_reset();
    NV_CHECK_EQ(cone_drive_init(NULL), CONE_ERR_PARAM);
    NV_CHECK_EQ(status().state, CONE_ST_IDLE);
    NV_CHECK_EQ(cone_drive_home(), CONE_ERR_PARAM);

    bad.plot_length_mm = 1499U;
    board.motor = true;
    board.solenoid = true;
    NV_CHECK_EQ(cone_drive_init(&bad), CONE_ERR_PARAM);
    NV_CHECK(!board.motor);
    NV_CHECK(!board.solenoid);
    NV_CHECK_EQ(cone_drive_home(), CONE_ERR_PARAM);
    NV_CHECK_EQ(cone_drive_configure(&bad), CONE_ERR_PARAM);
    NV_CHECK_EQ(cone_drive_home(), CONE_ERR_PARAM);
    ticks(3);
    NV_CHECK_EQ(status().state, CONE_ST_IDLE);

    NV_CHECK_EQ(cone_drive_configure(&cfg_field), CONE_OK);
    NV_CHECK_EQ(home(), CONE_OK);
    NV_CHECK_EQ(status().state, CONE_ST_HOMING);
    ticks(3);
    CHECK_BOARD();
}

/* Also CD-02, which applies the same limits. Values: Parameters sheet. */
NV_TEST(CD03_limits_at_and_just_past)
{
    static const struct { cone_cfg_t cfg; cone_result_t expected; } t[] = {
        { { 100000U,  5000U,  300U }, CONE_OK },
        { {  99999U,  5000U,  300U }, CONE_ERR_PARAM },
        { { 160000U,  5000U,  300U }, CONE_OK },
        { { 160001U,  5000U,  300U }, CONE_ERR_PARAM },
        { { 128342U,  1500U,  300U }, CONE_OK },
        { { 128342U,  1499U,  300U }, CONE_ERR_PARAM },
        { { 128342U, 15000U,  300U }, CONE_OK },
        { { 128342U, 15001U,  300U }, CONE_ERR_PARAM },
        { { 128342U,  5000U,    0U }, CONE_OK },
        { { 128342U,  5000U, 1000U }, CONE_OK },
        { { 128342U,  5000U, 1001U }, CONE_ERR_PARAM }
    };
    size_t i;

    for (i = 0; i < sizeof t / sizeof t[0]; i++) {
        power_up(&cfg_field);
        NV_CHECK_EQ(cone_drive_configure(&t[i].cfg), t[i].expected);
        NV_CHECK_EQ(cone_drive_init(&t[i].cfg), t[i].expected);
        NV_CHECK_EQ(cone_drive_home(), t[i].expected);
    }
    power_up(&cfg_field);
    NV_CHECK_EQ(cone_drive_configure(NULL), CONE_ERR_PARAM);
}

NV_TEST(CD03_accepted_in_idle_and_ready_only)
{
    size_t i;

    for (i = 0; i < STATE_COUNT; i++) {
        const bool ok = (all_states[i] == CONE_ST_IDLE) ||
                        (all_states[i] == CONE_ST_READY);

        make_state(all_states[i]);
        NV_CHECK_EQ(cone_drive_configure(&cfg_short),
                    ok ? CONE_OK : CONE_ERR_STATE);
        NV_CHECK_EQ(status().state, all_states[i]);
    }

    /* Accepted in READY, used by the next trip: the check in board_tick() now
     * works with the new plot length. */
    make_run(&cfg_field);
    NV_CHECK_EQ(finish_plot(17), CONE_ST_READY);
    NV_CHECK_EQ(cone_drive_configure(&cfg_short), CONE_OK);
    board.cfg = cfg_short;
    ticks(3);
    trip(0);
    NV_CHECK_EQ(finish_plot(4), CONE_ST_READY);
    NV_CHECK_EQ(status().plots_done, 2);
    CHECK_BOARD();
}

NV_TEST(CD03_rejected_config_leaves_old_in_force)
{
    cone_cfg_t bad = cfg_short;

    bad.start_offset_mm = 1001U;
    make_ready(&cfg_field);
    NV_CHECK_EQ(cone_drive_configure(&bad), CONE_ERR_PARAM);
    trip(0);
    NV_CHECK_EQ(cone_drive_configure(&cfg_short), CONE_ERR_STATE);
    NV_CHECK_EQ(finish_plot(17), CONE_ST_READY);
    CHECK_BOARD();                    /* target followed cfg_field */
}

/* ---- Motion ------------------------------------------------------------ */

/* Also CD-41, CD-43. 5,000 mm at 3.75 m/s is 120 steps per tick: 48.1 counts
 * per tick at 128,342 counts per 100 m. 49 is just above that. */
NV_TEST(CD10_planter_stops_dead_at_full_rate)
{
    long n;

    make_run(&cfg_field);
    for (n = 0; n < 60; n++) {
        move(49);
    }
    NV_CHECK_EQ(board.rate_max, 120);
    NV_CHECK_EQ(board.batch, 120);
    for (n = 0; n < 30; n++) {
        move(0);
    }
    NV_CHECK_EQ(board.batch, 0);
    NV_CHECK_EQ(status().lag_steps, 0); /* at rest on the target, no further */
    NV_CHECK_EQ(status().state, CONE_ST_RUN);
    NV_CHECK_EQ(finish_plot(49), CONE_ST_READY);
    NV_CHECK_EQ(status().cone_steps, 16000);
    NV_CHECK_EQ(board.rate_max, 120);
    CHECK_BOARD();
}

/* Also CD-43, CD-44. Fixed seed, so the run is the same every time. */
NV_TEST(CD10_limits_hold_at_uneven_speed)
{
    unsigned long seed = 417UL;
    int plot;

    make_ready(&cfg_field);
    for (plot = 0; plot < 200; plot++) {
        long speed = 0;
        long left = 0;
        long n;

        ticks(3);
        trip(0);
        for (n = 0; (n < 20000) && (status().state == CONE_ST_RUN); n++) {
            seed = ((seed * 1103515245UL) + 12345UL) & 0x7FFFFFFFUL;
            if (left-- <= 0) {        /* a new speed every 1 to 64 ticks */
                left = (long)((seed >> 8) & 63UL);
                speed = (long)((seed >> 16) % 60UL) - 10L;
            }
            move(speed);
        }
        NV_CHECK_EQ(status().state, CONE_ST_READY);
        NV_CHECK_EQ(board.steps, 16000);
    }
    NV_CHECK_EQ(status().plots_done, 200);
    CHECK_BOARD();
}

/* The 20 ms limit itself is watched by bad_motor. */
NV_TEST(CD11_first_step_after_enable_delay)
{
    long first;

    power_up(&cfg_field);
    ticks(7);
    NV_CHECK(!board.motor);
    NV_CHECK_EQ(home(), CONE_OK);
    NV_CHECK(board.motor);
    while (board.batch == 0 && board.tick < 100) {
        board_tick();
    }
    first = board.tick - 1 - board.motor_on_tick;
    NV_CHECK(first * 10 >= 20);
    NV_CHECK(first * 10 <= 50);       /* and homing does get under way */
    CHECK_BOARD();

    /* The delay applies again each time the motor has been off. */
    cone_drive_stop();
    NV_CHECK(wait_for(CONE_ST_IDLE, 10) > 0);
    NV_CHECK(!board.motor);
    NV_CHECK_EQ(home(), CONE_OK);
    ticks(10);
    NV_CHECK(board.batch > 0);
    CHECK_BOARD();
}

/* ---- Homing ------------------------------------------------------------ */

NV_TEST(CD20_home_accepted_in_idle_and_ready_only)
{
    size_t i;

    for (i = 0; i < STATE_COUNT; i++) {
        const bool ok = (all_states[i] == CONE_ST_IDLE) ||
                        (all_states[i] == CONE_ST_READY);

        make_state(all_states[i]);
        NV_CHECK_EQ(home(), ok ? CONE_OK : CONE_ERR_STATE);
        NV_CHECK_EQ(status().state, ok ? CONE_ST_HOMING : all_states[i]);
        ticks(5);
        CHECK_BOARD();
    }
}

NV_TEST(CD20_homing_speed)
{
    long n;

    power_up(&cfg_field);
    board.cone = -4000;
    NV_CHECK_EQ(home(), CONE_OK);
    ticks(10);                        /* enable delay, then 6, 12, 18, 20 */
    for (n = 0; n < 150; n++) {
        board_tick();
        NV_CHECK_EQ(board.batch, 20);
    }
    NV_CHECK(wait_for(CONE_ST_READY, 100) > 0);
    NV_CHECK_EQ(board.rate_max, 20);
    CHECK_BOARD();
}

/* Also CD-22. The home position is always near 180 steps past the edge. */
NV_TEST(CD21_start_on_flag_goes_round)
{
    static const long start[] = { 0, 1, 200, 399, 400 };
    size_t i;

    for (i = 0; i < sizeof start / sizeof start[0]; i++) {
        power_up(&cfg_field);
        board.cone = start[i];
        NV_CHECK_EQ(home(), CONE_OK);
        NV_CHECK(wait_for(CONE_ST_READY, 1200) > 0);
        /* One turn on: the edge is seen 0 to 19 steps late. */
        NV_CHECK(board.cone >= REV + 180);
        NV_CHECK(board.cone <= REV + 180 + 19);
        CHECK_BOARD();
    }

    /* From READY the cone is on the flag too. 16,000 more steps. */
    make_ready(&cfg_field);
    NV_CHECK_EQ(board.cone, 180);
    NV_CHECK_EQ(home(), CONE_OK);
    NV_CHECK(wait_for(CONE_ST_READY, 1200) > 0);
    NV_CHECK(board.cone >= REV + 180);
    NV_CHECK(board.cone <= REV + 180 + 19);
    CHECK_BOARD();
}

/* Also CD-10: the ramp on to the stop. All 20 phases of edge against tick,
 * and edges met during the first ramp up. */
NV_TEST(CD22_stops_180_after_edge)
{
    long ahead;

    for (ahead = 1; ahead <= 160; ahead++) {
        bool was_on = false;
        long seen_at = -1;

        power_up(&cfg_field);
        board.cone = -ahead;
        NV_CHECK_EQ(home(), CONE_OK);
        while (status().state == CONE_ST_HOMING && board.tick < 100) {
            const bool on = bsp_index_level(); /* what this tick will read */

            if (on && !was_on) {
                seen_at = board.cone;
            }
            was_on = on;
            board_tick();
        }
        NV_CHECK_EQ(status().state, CONE_ST_READY);
        NV_CHECK_EQ(board.cone, seen_at + 180);
        NV_CHECK_EQ(board.batch, 0);
        NV_CHECK_EQ(status().cone_steps, 0);
        CHECK_BOARD();
    }
}

/* Also CD-62. Edge first seen when exactly 17,600 steps have been made. */
NV_TEST(CD23_edge_at_search_limit)
{
    power_up(&cfg_field);
    board.cone = 0;
    board.flag_mode = FLAG_FROM;
    board.flag_from = 17600;
    NV_CHECK_EQ(home(), CONE_OK);
    NV_CHECK(wait_for(CONE_ST_READY, 1200) > 0);
    NV_CHECK_EQ(status().fault, CONE_FLT_NONE);
    NV_CHECK_EQ(board.cone, 17600 + 180);
    CHECK_BOARD();
}

/* Also CD-62. Flag one step too far, missing, and stuck on. */
NV_TEST(CD23_no_edge_within_limit)
{
    static const flag_mode_t mode[] = { FLAG_FROM, FLAG_ABSENT, FLAG_PRESENT };
    size_t i;

    for (i = 0; i < sizeof mode / sizeof mode[0]; i++) {
        power_up(&cfg_field);
        board.cone = 0;
        board.flag_mode = mode[i];
        board.flag_from = 17601;
        NV_CHECK_EQ(home(), CONE_OK);
        NV_CHECK(wait_for(CONE_ST_FAULT, 1200) > 0);
        NV_CHECK_EQ(status().fault, CONE_FLT_HOME);
        NV_CHECK_EQ(board.cone, 17600);
        NV_CHECK_EQ(board.aborts, 1);
        NV_CHECK(!board.motor);
        CHECK_BOARD();
    }
}

/* ---- Trip -------------------------------------------------------------- */

static void trip_pattern(const char *pattern) /* P = pressed, - = released */
{
    for (; *pattern != '\0'; pattern++) {
        board.trip_level = (*pattern != 'P');
        board_tick();
    }
}

NV_TEST(CD30_three_active_ticks)
{
    make_ready(&cfg_field);
    trip_pattern("PP-PP-P-PP-");      /* never three in a row */
    NV_CHECK_EQ(status().state, CONE_ST_READY);
    trip_pattern("PP");
    NV_CHECK_EQ(status().state, CONE_ST_READY);
    trip_pattern("P");
    NV_CHECK_EQ(status().state, CONE_ST_RUN);
    CHECK_BOARD();
}

/* Also CD-33: in RUN each accepted trip shows up in missed_trips. */
NV_TEST(CD30_three_inactive_ticks_to_rearm)
{
    make_run(&cfg_field);
    board.tracking = false;
    trip_pattern("PPPPPP");           /* still held: no second trip */
    NV_CHECK_EQ(status().missed_trips, 0);
    trip_pattern("--PPPP-P--PPPP");   /* released for two at most */
    NV_CHECK_EQ(status().missed_trips, 0);
    trip_pattern("---PP");
    NV_CHECK_EQ(status().missed_trips, 0);
    trip_pattern("P");
    NV_CHECK_EQ(status().missed_trips, 1);
    trip_pattern("PPPP");
    NV_CHECK_EQ(status().missed_trips, 1);
    CHECK_BOARD();
}

/* The switch is stuck down at power-up and through homing. */
NV_TEST(CD30_held_at_power_up)
{
    power_up(&cfg_field);
    board.trip_level = false;
    NV_CHECK_EQ(home(), CONE_OK);
    NV_CHECK(wait_for(CONE_ST_READY, 1200) > 0);
    ticks(10);
    trip_pattern("--PPP");
    NV_CHECK_EQ(status().state, CONE_ST_READY);
    trip_pattern("---PPP");
    NV_CHECK_EQ(status().state, CONE_ST_RUN);
    CHECK_BOARD();
}

/* A press that begins in HOMING is used up there. If the filter ran only in
 * READY, the cone would start by itself on reaching READY. */
NV_TEST(CD30_filtered_outside_ready)
{
    power_up(&cfg_field);
    ticks(3);
    NV_CHECK_EQ(home(), CONE_OK);
    board.trip_level = false;
    NV_CHECK(wait_for(CONE_ST_READY, 1200) > 3);
    ticks(10);
    NV_CHECK_EQ(status().state, CONE_ST_READY);
    NV_CHECK_EQ(status().missed_trips, 0);
    trip_pattern("---PPP");
    NV_CHECK_EQ(status().state, CONE_ST_RUN);

    /* Released in RUN's last ticks and pressed again: armed across states. */
    board.tracking = false;
    board.trip_level = true;
    NV_CHECK_EQ(finish_plot(17), CONE_ST_READY);
    trip_pattern("PPP");
    NV_CHECK_EQ(status().state, CONE_ST_RUN);
    CHECK_BOARD();
}

/* cfg_short: 1 count = 1 mm, 32/3 steps. Offset 300 mm. The wheel reads W in
 * the first active tick, W + 10 and W + 20 in the next two. The target leaves
 * 0 at W + 301, floor(32/3) = 10, not at W + 311 or W + 321. */
NV_TEST(CD31_origin_is_first_active_tick)
{
    cone_status_t s;

    make_ready(&cfg_short);
    board.wheel += 500;               /* travel before the trip is not used */
    trip(10);
    NV_CHECK_EQ(board.wheel - board.origin, 20);
    move(280);
    s = status();
    NV_CHECK_EQ(s.cone_steps + s.lag_steps, 0);
    move(1);
    s = status();
    NV_CHECK_EQ(s.cone_steps + s.lag_steps, 10);
    CHECK_BOARD();

    /* Bounce: the origin is the first of the three, not the first contact. */
    make_ready(&cfg_short);
    board.trip_level = false;
    move(10);
    move(10);
    board.trip_level = true;
    move(10);
    trip(10);
    NV_CHECK_EQ(status().state, CONE_ST_RUN);
    move(280);
    s = status();
    NV_CHECK_EQ(s.cone_steps + s.lag_steps, 0);
    move(1);
    s = status();
    NV_CHECK_EQ(s.cone_steps + s.lag_steps, 10);
    CHECK_BOARD();
}

NV_TEST(CD32_solenoid_250_ms)
{
    long on_ticks = 0;

    make_ready(&cfg_field);
    NV_CHECK(!board.solenoid);
    board.trip_level = false;
    ticks(2);
    NV_CHECK(!board.solenoid);
    board_tick();
    board.trip_level = true;
    NV_CHECK_EQ(status().state, CONE_ST_RUN);
    while (board.solenoid && on_ticks < 100) {
        on_ticks++;
        board_tick();
    }
    NV_CHECK_EQ(on_ticks * 10, 250);
    ticks(100);
    NV_CHECK(!board.solenoid);
    CHECK_BOARD();
}

NV_TEST(CD33_missed_trips_counted_in_run_only)
{
    size_t i;

    for (i = 0; i < STATE_COUNT; i++) {
        if (all_states[i] == CONE_ST_READY) {
            continue;                 /* starts a plot, see CD-32 */
        }
        make_state(all_states[i]);
        board.tracking = false;
        ticks(3);                     /* arm the filter */
        NV_CHECK_EQ(status().state, all_states[i]);
        trip_pattern("PPP");
        NV_CHECK_EQ(status().missed_trips,
                    (all_states[i] == CONE_ST_RUN) ? 1 : 0);
        NV_CHECK_EQ(status().state, all_states[i]);
        NV_CHECK(!board.solenoid || (all_states[i] == CONE_ST_RUN));
        CHECK_BOARD();
    }

    /* The plot in progress is not disturbed, and the count adds up. */
    make_run(&cfg_field);
    drive_to(8000);
    board.trip_level = false;
    move(17);
    move(17);
    move(17);
    board.trip_level = true;
    move(17);
    move(17);
    move(17);
    board.trip_level = false;
    move(17);
    move(17);
    move(17);
    board.trip_level = true;
    NV_CHECK_EQ(status().missed_trips, 2);
    NV_CHECK(!board.solenoid);
    NV_CHECK_EQ(finish_plot(17), CONE_ST_READY);
    NV_CHECK_EQ(status().plots_done, 1);
    NV_CHECK_EQ(status().cone_steps, 16000);
    CHECK_BOARD();
}

/* ---- Plot -------------------------------------------------------------- */

/* cfg_short, one count (1 mm) at a time: 0 up to 300 mm, then 32/3 steps per
 * mm, 16,000 at 1,800 mm. Travel 301 gives 10, 1,799 gives 15,989. */
NV_TEST(CD40_target_against_travel)
{
    long mm;

    make_run(&cfg_short);
    for (mm = 1; mm <= 1799; mm++) {
        const long expected = (mm <= 300) ? 0 : ((mm - 300) * 32) / 3;
        cone_status_t s;

        move(1);
        s = status();
        if (s.cone_steps + s.lag_steps != expected) {
            NV_CHECK_EQ(s.cone_steps + s.lag_steps, expected);
            break;
        }
    }
    ticks(20);
    NV_CHECK_EQ(status().cone_steps, 15989);
    NV_CHECK_EQ(status().state, CONE_ST_RUN);
    move(1);
    ticks(1);
    NV_CHECK_EQ(status().state, CONE_ST_RUN);
    move(5000);                       /* stays at 16,000 in the alley */
    ticks(10);
    NV_CHECK_EQ(status().cone_steps, 16000);
    NV_CHECK_EQ(status().state, CONE_ST_READY);
    CHECK_BOARD();
}

/* cfg_field. Offset 300 x 1.28342 = 385.03 counts, end 5,300 x 1.28342 =
 * 6,802.13 counts. One count is 16,000 / 6,417.1 = 2.4933 steps, so the target
 * is 0 at 385 and 0.974 x 2.4933 = 2 at 386. At 6,802 it is 0.126 x 2.4933 =
 * 0.31 short of the end, 15,999, and at 6,803 it is 16,000. */
NV_TEST(CD40_no_rounding_build_up)
{
    long n;

    make_run(&cfg_field);
    for (n = 0; n < 385; n++) {
        move(1);
    }
    NV_CHECK_EQ(status().cone_steps + status().lag_steps, 0);
    move(1);
    NV_CHECK_EQ(status().cone_steps + status().lag_steps, 2);
    for (n = 386; n < 6802; n++) {
        move(1);
    }
    ticks(20);
    NV_CHECK_EQ(status().cone_steps, 15999);
    NV_CHECK_EQ(status().state, CONE_ST_RUN);
    move(1);
    NV_CHECK_EQ(status().cone_steps, 16000);
    CHECK_BOARD();
}

/* cfg_short: 1 count = 1 mm. */
NV_TEST(CD41_stop_and_roll_back)
{
    long n;
    long held;

    make_run(&cfg_short);
    for (n = 0; n < 200; n++) {
        move(4);                      /* to 800 mm: 500 x 32/3 = 5,333 */
    }
    ticks(30);
    held = board.cone;
    NV_CHECK_EQ(status().cone_steps, 5333);
    for (n = 0; n < 1000; n++) {
        move(-2);                     /* back to -1,200, behind the origin */
    }
    for (n = 0; n < 2000; n++) {
        move(1);                      /* up to 800 again, not past it */
    }
    NV_CHECK_EQ(board.cone, held);
    NV_CHECK_EQ(status().lag_steps, 0);
    move(1);                          /* 801 mm: 501 x 32/3 = 5,344 */
    ticks(10);
    NV_CHECK_EQ(status().cone_steps, 5344);
    NV_CHECK_EQ(finish_plot(4), CONE_ST_READY);
    NV_CHECK_EQ(status().plots_done, 1);
    CHECK_BOARD();
}

/* Also CD-31. Offset 0. Travel is +6 in the second active tick and +1 in the
 * third. The furthest point since the origin is 6 mm: 64 steps. */
NV_TEST(CD41_peak_before_acceptance)
{
    cone_cfg_t cfg = cfg_short;

    cfg.start_offset_mm = 0U;
    make_ready(&cfg);
    board.trip_level = false;
    board_tick();
    move(6);
    move(-5);
    board.trip_level = true;
    NV_CHECK_EQ(status().state, CONE_ST_RUN);
    ticks(20);
    NV_CHECK_EQ(status().cone_steps, 64);
    CHECK_BOARD();
}

/* 1,000,000 ticks, 2 h 46 min, with the wheel rocking by one count. */
NV_TEST(CD41_long_stop)
{
    long n;
    long held;

    make_run(&cfg_field);
    drive_to(8000);
    ticks(50);
    held = board.cone;
    for (n = 0; n < 500000; n++) {
        move(-1);
        move(1);
    }
    NV_CHECK_EQ(board.cone, held);
    NV_CHECK_EQ(status().state, CONE_ST_RUN);
    NV_CHECK_EQ(finish_plot(17), CONE_ST_READY);
    NV_CHECK_EQ(status().cone_steps, 16000);
    CHECK_BOARD();
}

/* The wrap falls in every part of the plot in turn, from inside the trip
 * filter to after the end. A plot takes 6,803 counts. */
NV_TEST(CD42_counter_wrap_forward)
{
    long before;

    for (before = 1; before < 7500; before += 83) {
        make_ready(&cfg_field);
        board.wheel = 65536 - before;
        board_tick();
        trip(17);
        NV_CHECK_EQ(finish_plot(17), CONE_ST_READY);
        NV_CHECK(board.wheel >= 65536 || before > 6803);
        NV_CHECK_EQ(status().cone_steps, 16000);
        CHECK_BOARD();
    }
}

/* Over 65535 forward, back over 0, then 40,000 counts further back, which is
 * more than half the range of the counter, and forward again. */
NV_TEST(CD42_counter_wrap_backward)
{
    long n;
    long held;

    make_ready(&cfg_field);
    board.wheel = 65536 - 2000;
    board_tick();
    trip(17);
    while (board.wheel < 65536 + 500) {
        move(17);
    }
    ticks(30);
    held = board.cone;
    for (n = 0; n < 1000; n++) {
        move(-41);
    }
    NV_CHECK(board.wheel < 65536 - 40000);
    NV_CHECK_EQ(board.cone, held);
    for (n = 0; n < 999; n++) {
        move(41);
    }
    NV_CHECK_EQ(board.cone, held);
    NV_CHECK_EQ(finish_plot(17), CONE_ST_READY);
    NV_CHECK_EQ(status().cone_steps, 16000);
    CHECK_BOARD();
}

/* One plot at a steady ground speed. The wheel position is worked out from
 * the start each tick so that the speed is exact. Returns the largest lag. */
static long steady_plot(const cone_cfg_t *cfg, double steps_per_s,
                        double phase)
{
    const double counts_per_tick = steps_per_s * 0.01 *
        cfg->plot_length_mm * cfg->counts_per_100m / 100000.0 / 16000.0;
    long n = 0;

    make_ready(cfg);
    while ((n < 4) || ((n < 20000) && (status().state == CONE_ST_RUN))) {
        board.wheel = (long long)(phase + ((double)n * counts_per_tick));
        board.trip_level = !((n >= 1) && (n <= 3));
        if (n == 1) {
            board.origin = board.wheel;
            board.tracking = true;
        }
        board_tick();
        n++;
    }
    NV_CHECK_EQ(status().state, CONE_ST_READY);
    NV_CHECK_EQ(board.steps, 16000);
    CHECK_BOARD();
    return board.lag_max;
}

/* Also CD-44. Ends of every parameter range, offset from 100 mm, ten phases
 * of wheel count against tick. bad_target shows the cone never ahead. */
NV_TEST(CD43_lag_at_steady_speed)
{
    static const uint16_t plot_mm[] = { 1500U, 5000U, 15000U };
    static const uint32_t cal[] = { 100000U, 128342U, 160000U };
    static const uint16_t offset_mm[] = { 100U, 300U, 1000U };
    static const double rate[] = { 500.0, 2000.0, 3500.0, 5000.0 };
    long worst = 0;
    int i;

    for (i = 0; i < 3 * 3 * 3 * 4 * 10; i++) {
        cone_cfg_t cfg;
        long lag;

        cfg.plot_length_mm = plot_mm[i % 3];
        cfg.counts_per_100m = cal[(i / 3) % 3];
        cfg.start_offset_mm = offset_mm[(i / 9) % 3];
        lag = steady_plot(&cfg, rate[(i / 27) % 4], (i / 108) * 0.1);
        if (lag > worst) {
            worst = lag;
        }
    }
    printf("    largest lag up to 5,000 steps/s: %ld steps, limit 320\n",
           worst);
    NV_CHECK(worst <= 320);
    NV_CHECK(worst > 0);
}

/* Also CD-45: plots follow each other without homing. */
NV_TEST(CD44_exact_steps_over_many_plots)
{
    int plot;

    make_ready(&cfg_field);
    NV_CHECK_EQ(board.cone, 180);
    for (plot = 1; plot <= 50; plot++) {
        ticks(3);
        trip(17);
        NV_CHECK_EQ(finish_plot(17), CONE_ST_READY);
        NV_CHECK_EQ(board.cone, 180 + (plot * REV)); /* as counted outside */
        NV_CHECK_EQ(status().cone_steps, 16000);
        NV_CHECK_EQ(status().plots_done, plot);
    }
    CHECK_BOARD();
}

NV_TEST(CD45_flag_read_in_second_tick)
{
    int present_in;

    for (present_in = 1; present_in <= 3; present_in++) {
        make_run(&cfg_field);         /* a good plot first, then the check */
        NV_CHECK_EQ(finish_plot(17), CONE_ST_READY);
        trip(17);
        drive_to(16000);
        NV_CHECK(board.batch > 0);    /* this tick issued the last steps */
        NV_CHECK_EQ(status().state, CONE_ST_RUN);

        board.flag_mode = (present_in == 1) ? FLAG_PRESENT : FLAG_ABSENT;
        board_tick();
        NV_CHECK_EQ(status().state, CONE_ST_RUN);
        NV_CHECK_EQ(status().plots_done, 1);

        board.flag_mode = (present_in == 2) ? FLAG_PRESENT : FLAG_ABSENT;
        board_tick();
        NV_CHECK_EQ(status().state,
                    (present_in == 2) ? CONE_ST_READY : CONE_ST_FAULT);

        board.flag_mode = (present_in == 3) ? FLAG_PRESENT : FLAG_ABSENT;
        board_tick();
        NV_CHECK_EQ(status().plots_done, (present_in == 2) ? 2 : 1);
        CHECK_BOARD();
    }
}

/* ---- Stop -------------------------------------------------------------- */

/* At 120 steps per tick: 114 + 108 + ... + 6 = 6 x 19 x 20 / 2 = 1,140 steps
 * in 19 ticks, and the 20th tick, with everything played out, enters IDLE. */
NV_TEST(CD50_stop_from_run)
{
    long n;
    long at_stop;

    make_run(&cfg_field);
    for (n = 0; n < 24; n++) {        /* 24 ticks: solenoid still on */
        move(49);
    }
    NV_CHECK(board.solenoid);
    cone_drive_stop();
    NV_CHECK_EQ(status().state, CONE_ST_STOPPING);
    move(49);
    NV_CHECK(!board.solenoid);
    NV_CHECK(wait_for(CONE_ST_IDLE, 50) >= 0);
    CHECK_BOARD();

    make_run(&cfg_field);
    for (n = 0; n < 60; n++) {
        move(49);
    }
    NV_CHECK_EQ(board.batch, 120);
    at_stop = board.steps;
    cone_drive_stop();
    for (n = 0; n < 19; n++) {
        move(49);
        NV_CHECK_EQ(status().state, CONE_ST_STOPPING);
        NV_CHECK(board.motor);
    }
    NV_CHECK_EQ(board.steps, at_stop + 1140);
    NV_CHECK_EQ(status().cone_steps, at_stop + 1140); /* CD-70 */
    move(49);
    NV_CHECK_EQ(status().state, CONE_ST_IDLE);

… (the rest is in the original file)
```

## test\_results.txt

[Open the file](output/test_results.txt) · text, 2 KB

```
PASS  CD01_one_issue_per_tick_in_every_state
PASS  CD01_fault_tick_aborts_instead
PASS  CD02_init_outputs_state_and_counters
PASS  CD02_bad_config_blocks_homing
PASS  CD03_limits_at_and_just_past
PASS  CD03_accepted_in_idle_and_ready_only
PASS  CD03_rejected_config_leaves_old_in_force
PASS  CD10_planter_stops_dead_at_full_rate
PASS  CD10_limits_hold_at_uneven_speed
PASS  CD11_first_step_after_enable_delay
PASS  CD20_home_accepted_in_idle_and_ready_only
PASS  CD20_homing_speed
PASS  CD21_start_on_flag_goes_round
PASS  CD22_stops_180_after_edge
PASS  CD23_edge_at_search_limit
PASS  CD23_no_edge_within_limit
PASS  CD30_three_active_ticks
PASS  CD30_three_inactive_ticks_to_rearm
PASS  CD30_held_at_power_up
PASS  CD30_filtered_outside_ready
PASS  CD31_origin_is_first_active_tick
PASS  CD32_solenoid_250_ms
PASS  CD33_missed_trips_counted_in_run_only
PASS  CD40_target_against_travel
PASS  CD40_no_rounding_build_up
PASS  CD41_stop_and_roll_back
PASS  CD41_peak_before_acceptance
PASS  CD41_long_stop
PASS  CD42_counter_wrap_forward
PASS  CD42_counter_wrap_backward
    largest lag up to 5,000 steps/s: 193 steps, limit 320
PASS  CD43_lag_at_steady_speed
PASS  CD44_exact_steps_over_many_plots
PASS  CD45_flag_read_in_second_tick
PASS  CD50_stop_from_run
PASS  CD50_stop_from_homing_and_ready
PASS  CD50_stop_during_flag_check
PASS  CD50_no_effect_in_other_states
PASS  CD60_fault_switches_off_and_latches
PASS  CD60_first_fault_is_kept
PASS  CD61_one_tick_is_ignored_two_fault
PASS  CD61_raised_in_every_state
PASS  CD61_tested_first
PASS  CD63_lag_limit_and_duration
    largest lag at 12,000 steps/s, offset 0: 1267 steps, fault above 1,600
PASS  CD63_no_fault_at_maximum_step_rate
PASS  CD64_slip_at_and_past_flag_edge
PASS  CD65_clear_fault
PASS  CD70_cone_steps_and_lag
PASS  CD70_counts_from_power_up
    plot 1: 16000 steps, largest lag 137, over at 7990 ms
    plot 2: 16000 steps, largest lag 145, over at 13070 ms
    plot 3: 16000 steps, largest lag 144, over at 17950 ms
    plot 4: 16000 steps, largest lag 123, over at 27970 ms
    plot 5: 16000 steps, largest lag 137, over at 33130 ms
    plot 6: 16000 steps, largest lag 147, over at 37950 ms
PASS  CD91_field_log_2026_04_29
49 tests, 0 failed
```
