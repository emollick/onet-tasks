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
