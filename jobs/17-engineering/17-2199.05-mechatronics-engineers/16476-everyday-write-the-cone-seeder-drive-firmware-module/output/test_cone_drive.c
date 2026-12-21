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
    NV_CHECK(!board.motor);
    ticks(50);
    NV_CHECK_EQ(status().cone_steps, at_stop + 1140);
    NV_CHECK_EQ(status().plots_done, 0);
    CHECK_BOARD();
}

NV_TEST(CD50_stop_from_homing_and_ready)
{
    long t;

    for (t = 0; t < 20; t++) {        /* from the enable delay to the flag */
        power_up(&cfg_field);
        NV_CHECK_EQ(home(), CONE_OK);
        ticks(t);
        NV_CHECK_EQ(status().state, CONE_ST_HOMING);
        cone_drive_stop();
        NV_CHECK_EQ(status().state, CONE_ST_STOPPING);
        NV_CHECK(wait_for(CONE_ST_IDLE, 6) > 0);
        CHECK_BOARD();
    }
    make_ready(&cfg_field);
    cone_drive_stop();
    NV_CHECK_EQ(status().state, CONE_ST_STOPPING);
    NV_CHECK(wait_for(CONE_ST_IDLE, 3) > 0);
    NV_CHECK_EQ(board.steps, 0);
    NV_CHECK_EQ(status().plots_done, 0);
    CHECK_BOARD();
}

NV_TEST(CD50_stop_during_flag_check)
{
    make_run(&cfg_field);
    drive_to(16000);
    board_tick();
    cone_drive_stop();
    NV_CHECK(wait_for(CONE_ST_IDLE, 3) > 0);
    ticks(5);
    NV_CHECK_EQ(status().plots_done, 0);
    NV_CHECK_EQ(status().fault, CONE_FLT_NONE);
    CHECK_BOARD();
}

NV_TEST(CD50_no_effect_in_other_states)
{
    make_state(CONE_ST_IDLE);
    cone_drive_stop();
    NV_CHECK_EQ(status().state, CONE_ST_IDLE);
    ticks(2);
    NV_CHECK_EQ(status().state, CONE_ST_IDLE);

    make_state(CONE_ST_FAULT);
    cone_drive_stop();
    ticks(2);
    NV_CHECK_EQ(status().state, CONE_ST_FAULT);
    NV_CHECK_EQ(status().fault, CONE_FLT_DRIVER);

    make_state(CONE_ST_STOPPING);     /* a second stop does not restart it */
    cone_drive_stop();
    NV_CHECK_EQ(status().state, CONE_ST_STOPPING);
    NV_CHECK(wait_for(CONE_ST_IDLE, 20) > 0);
    CHECK_BOARD();
}

/* ---- Faults ------------------------------------------------------------ */

NV_TEST(CD60_fault_switches_off_and_latches)
{
    long n;

    make_run(&cfg_field);
    for (n = 0; (n < 20) && (board.batch < 40); n++) { /* funnel still up */
        move(40);
    }
    NV_CHECK(board.solenoid);
    board.drv_level = false;
    move(40);
    NV_CHECK(board.motor);
    move(40);
    NV_CHECK_EQ(board.aborts, 1);
    NV_CHECK(!board.motor);
    NV_CHECK(!board.solenoid);
    NV_CHECK_EQ(status().state, CONE_ST_FAULT);
    board.drv_level = true;           /* the cause goes away by itself */
    ticks(100);
    NV_CHECK_EQ(status().state, CONE_ST_FAULT);
    NV_CHECK_EQ(status().fault, CONE_FLT_DRIVER);
    NV_CHECK(!board.motor);
    NV_CHECK(!board.solenoid);
    CHECK_BOARD();
}

NV_TEST(CD60_first_fault_is_kept)
{
    power_up(&cfg_field);
    board.flag_mode = FLAG_ABSENT;
    NV_CHECK_EQ(home(), CONE_OK);
    NV_CHECK(wait_for(CONE_ST_FAULT, 1200) > 0);
    board.drv_level = false;
    ticks(10);
    NV_CHECK_EQ(status().fault, CONE_FLT_HOME);
    NV_CHECK_EQ(board.aborts, 0);
    CHECK_BOARD();
}

NV_TEST(CD61_one_tick_is_ignored_two_fault)
{
    int i;

    make_state(CONE_ST_RUN);
    for (i = 0; i < 10; i++) {
        board.drv_level = false;
        move(17);
        board.drv_level = true;
        move(17);
    }
    NV_CHECK_EQ(status().state, CONE_ST_RUN);
    board.drv_level = false;
    move(17);
    NV_CHECK_EQ(status().state, CONE_ST_RUN);
    move(17);
    NV_CHECK_EQ(status().state, CONE_ST_FAULT);
    NV_CHECK_EQ(status().fault, CONE_FLT_DRIVER);
    CHECK_BOARD();
}

NV_TEST(CD61_raised_in_every_state)
{
    size_t i;

    for (i = 0; i < STATE_COUNT; i++) {
        if (all_states[i] == CONE_ST_FAULT) {
            continue;                 /* see CD60_first_fault_is_kept */
        }
        make_state(all_states[i]);
        board.drv_level = false;
        board_tick();
        NV_CHECK_EQ(status().state, all_states[i]);
        board_tick();
        NV_CHECK_EQ(status().state, CONE_ST_FAULT);
        NV_CHECK_EQ(status().fault, CONE_FLT_DRIVER);
        CHECK_BOARD();
    }
}

/* In the same tick: driver fault and home fault, then driver fault and a good
 * end of plot. The driver fault wins, and the plot is not counted. */
NV_TEST(CD61_tested_first)
{
    long last_batch = 0;              /* tick with the last search steps */
    int run;

    for (run = 0; run < 2; run++) {   /* first to find the tick, then to use */
        power_up(&cfg_field);
        board.cone = 0;
        board.flag_mode = FLAG_ABSENT;
        NV_CHECK_EQ(home(), CONE_OK);
        while ((board.steps < 17600) && (board.tick < 1200)) {
            board.drv_level = !((run == 1) && (board.tick == last_batch));
            board_tick();
        }
        last_batch = board.tick - 1;
        NV_CHECK_EQ(status().state, CONE_ST_HOMING);
        board_tick();                 /* the tick of the home fault */
        NV_CHECK_EQ(status().fault,
                    (run == 1) ? CONE_FLT_DRIVER : CONE_FLT_HOME);
        CHECK_BOARD();
    }

    make_run(&cfg_field);
    drive_to(16000);
    board.drv_level = false;
    ticks(2);
    NV_CHECK_EQ(status().fault, CONE_FLT_DRIVER);
    NV_CHECK_EQ(status().plots_done, 0);
    CHECK_BOARD();
}

/*
 * Hold the lag at an exact value for n ticks. cfg_long has offset 0 and 2/3
 * of a step per count, so every target T can be set: travel = 1.5 T, rounded
 * up. The cone speeds up by 6 per tick to 120, because 1,600 steps are more
 * than the 1,260 it needs to stop from there.
 */
static void hold_lag(long lag_steps, int n)
{
    while (n-- > 0) {
        const long next = (board.batch + 6 > 120) ? 120 : board.batch + 6;
        const long target = board.steps + next + lag_steps;

        board.wheel = board.origin + (((target * 3) + 1) / 2);
        board_tick();
    }
}

NV_TEST(CD63_lag_limit_and_duration)
{
    make_ready(&cfg_long);
    trip(0);
    hold_lag(1600, 50);               /* at the limit: no fault */
    NV_CHECK_EQ(status().lag_steps, 1600);
    NV_CHECK_EQ(status().state, CONE_ST_RUN);
    hold_lag(1601, 9);                /* past it for nine ticks: no fault */
    NV_CHECK_EQ(status().lag_steps, 1601);
    NV_CHECK_EQ(status().state, CONE_ST_RUN);
    board_tick();                     /* below for one tick: starts again */
    NV_CHECK_EQ(status().lag_steps, 1481);
    hold_lag(1601, 9);
    NV_CHECK_EQ(status().state, CONE_ST_RUN);
    hold_lag(1601, 1);
    NV_CHECK_EQ(status().state, CONE_ST_FAULT);
    NV_CHECK_EQ(status().fault, CONE_FLT_LAG);
    NV_CHECK_EQ(board.aborts, 1);
    NV_CHECK_EQ(status().lag_steps, 0);
    NV_CHECK_EQ(status().plots_done, 0);
    CHECK_BOARD();

    /* Nine ticks over the limit in one plot and one in the next: no fault. */
    make_ready(&cfg_long);
    trip(0);
    hold_lag(1600, 50);
    hold_lag(1601, 9);
    cone_drive_stop();
    NV_CHECK(wait_for(CONE_ST_IDLE, 30) > 0);
    board.tracking = false;
    NV_CHECK_EQ(home(), CONE_OK);
    NV_CHECK(wait_for(CONE_ST_READY, 1200) > 0);
    trip(0);
    hold_lag(1601, 9);
    NV_CHECK_EQ(status().state, CONE_ST_RUN);
    CHECK_BOARD();
}

/* Also CD-10. Parameters sheet, row 9: the maximum step rate is reached at
 * 1.125 m/s on a 1,500 mm plot and 11.25 m/s on 15,000 mm. The module must
 * follow right up to that speed, with no offset to help, and fault when the
 * speed is clearly above it. */
NV_TEST(CD63_no_fault_at_maximum_step_rate)
{
    static const uint16_t plot_mm[] = { 1500U, 5000U, 15000U };
    long worst = 0;
    int i;

    for (i = 0; i < 30; i++) {
        cone_cfg_t cfg = cfg_field;
        long lag;

        cfg.plot_length_mm = plot_mm[i % 3];
        cfg.start_offset_mm = 0U;
        lag = steady_plot(&cfg, 12000.0, (i / 3) * 0.1);
        NV_CHECK_EQ(board.rate_max, 120);
        if (lag > worst) {
            worst = lag;
        }
    }
    printf("    largest lag at 12,000 steps/s, offset 0: %ld steps, "
           "fault above 1,600\n", worst);

    make_run(&cfg_field);
    NV_CHECK_EQ(finish_plot(80), CONE_ST_FAULT); /* 6.2 m/s, 5,000 mm plot */
    NV_CHECK_EQ(status().fault, CONE_FLT_LAG);
    CHECK_BOARD();
}

/* The cone rests 180 steps past the leading edge. If it loses 180 steps it
 * stops on the first step of the flag, and at 181 it is off the flag. */
NV_TEST(CD64_slip_at_and_past_flag_edge)
{
    long slip;

    for (slip = 180; slip <= 181; slip++) {
        make_ready(&cfg_field);
        NV_CHECK_EQ(board.cone, 180);
        trip(17);
        drive_to(8000);
        board.cone -= slip;
        NV_CHECK_EQ(finish_plot(17),
                    (slip == 180) ? CONE_ST_READY : CONE_ST_FAULT);
        NV_CHECK_EQ(status().fault,
                    (slip == 180) ? CONE_FLT_NONE : CONE_FLT_INDEX);
        NV_CHECK_EQ(status().plots_done, (slip == 180) ? 1 : 0);
        NV_CHECK_EQ(status().cone_steps, 16000);
        CHECK_BOARD();
    }
}

NV_TEST(CD65_clear_fault)
{
    size_t i;

    for (i = 0; i < STATE_COUNT; i++) {
        if (all_states[i] != CONE_ST_FAULT) {
            make_state(all_states[i]);
            NV_CHECK_EQ(cone_drive_clear_fault(), CONE_ERR_STATE);
            NV_CHECK_EQ(status().state, all_states[i]);
        }
    }

    make_state(CONE_ST_FAULT);
    board.drv_level = false;
    NV_CHECK_EQ(cone_drive_clear_fault(), CONE_ERR_ACTIVE);
    NV_CHECK_EQ(status().state, CONE_ST_FAULT);
    NV_CHECK_EQ(status().fault, CONE_FLT_DRIVER);
    board.drv_level = true;
    NV_CHECK_EQ(cone_drive_clear_fault(), CONE_OK);
    NV_CHECK_EQ(status().state, CONE_ST_IDLE);
    NV_CHECK_EQ(status().fault, CONE_FLT_NONE);
    ticks(5);
    NV_CHECK_EQ(status().state, CONE_ST_IDLE);

    /* The machine can be used again: home, then a full plot. */
    NV_CHECK_EQ(home(), CONE_OK);
    NV_CHECK(wait_for(CONE_ST_READY, 1200) > 0);
    trip(17);
    NV_CHECK_EQ(finish_plot(17), CONE_ST_READY);
    NV_CHECK_EQ(status().plots_done, 1);
    CHECK_BOARD();
}

/* ---- Status ------------------------------------------------------------ */

/* The running values are compared in every tick by bad_status and
 * bad_target. This test covers what they are set to at each change. */
NV_TEST(CD70_cone_steps_and_lag)
{
    cone_drive_get_status(NULL);      /* SWP-012 rule 2.5: no crash */

    power_up(&cfg_field);
    NV_CHECK_EQ(home(), CONE_OK);
    NV_CHECK_EQ(status().cone_steps, 0);
    /* Delay, 6 + 12 + 18 + 20: counted during homing as well. */
    while ((board.batch < 20) && (board.tick < 100)) {
        board_tick();
    }
    NV_CHECK_EQ(status().cone_steps, 56);
    NV_CHECK(wait_for(CONE_ST_READY, 100) > 0);
    NV_CHECK_EQ(status().cone_steps, 0);

    trip(17);
    NV_CHECK_EQ(finish_plot(17), CONE_ST_READY);
    ticks(20);
    NV_CHECK_EQ(status().cone_steps, 16000); /* kept in READY */
    NV_CHECK_EQ(status().lag_steps, 0);
    trip(17);
    NV_CHECK_EQ(status().cone_steps, 0);     /* new plot */

    drive_to(3000);
    NV_CHECK(status().lag_steps > 0);
    cone_drive_stop();
    NV_CHECK_EQ(status().lag_steps, 0);      /* not RUN any more */
    NV_CHECK(wait_for(CONE_ST_IDLE, 30) > 0);
    NV_CHECK_EQ(status().cone_steps, board.steps);
    NV_CHECK(status().cone_steps > 3000U);
    NV_CHECK_EQ(home(), CONE_OK);
    NV_CHECK_EQ(status().cone_steps, 0);     /* new homing */
    CHECK_BOARD();
}

NV_TEST(CD70_counts_from_power_up)
{
    make_run(&cfg_field);
    board.tracking = false;
    trip_pattern("---PPP---");
    NV_CHECK_EQ(finish_plot(17), CONE_ST_READY);
    /* Homing, stop and a cleared fault leave both counts alone. */
    NV_CHECK_EQ(home(), CONE_OK);
    ticks(20);
    cone_drive_stop();
    NV_CHECK(wait_for(CONE_ST_IDLE, 10) > 0);
    board.drv_level = false;
    ticks(2);
    board.drv_level = true;
    NV_CHECK_EQ(cone_drive_clear_fault(), CONE_OK);
    NV_CHECK_EQ(status().plots_done, 1);
    NV_CHECK_EQ(status().missed_trips, 1);
    CHECK_BOARD();
}

/* ---- Field log --------------------------------------------------------- */

/*
 * Also CD-30, CD-31, CD-33, CD-40 to CD-45.
 *
 * Expected values. The log header gives 6 plots and one press by mistake in
 * plot 5. CD-44 gives 16,000 steps per plot. The table lists the first of
 * three low samples of TRIP_N for each plot, read from the log by hand. The
 * single low at 13,420 ms and the bounce at 13,820 and 33,870 ms are too short
 * to count. The press at 30,710 ms is the mistake.
 */
NV_TEST(CD91_field_log_2026_04_29)
{
    static const long origin_ms[] = { 3800, 8910, 13840, 18870, 28850, 33900 };
    const int plots = (int)(sizeof origin_ms / sizeof origin_ms[0]);
    char line[200];
    long t_ms, count, level;
    long last_count = 0;
    long long origin = 0;
    long rows = 0;
    long lag_max = 0;
    int started = 0;
    int finished = 0;
    cone_state_t before = CONE_ST_READY;
    FILE *log = fopen(LOG_FILE, "r");

    NV_CHECK(log != NULL);
    if (log == NULL) {
        printf("    %s must be in the folder the test runs in\n", LOG_FILE);
        return;
    }
    while (fgets(line, (int)sizeof line, log) != NULL) {
        if (sscanf(line, "%ld,%ld,%ld", &t_ms, &count, &level) != 3) {
            continue;                 /* comment and heading lines */
        }
        if (rows == 0) {
            board_reset();
            board.cfg = cfg_field;    /* as in the log header */
            board.wheel = count;
            NV_CHECK_EQ(cone_drive_init(&cfg_field), CONE_OK);
            NV_CHECK_EQ(home(), CONE_OK);
            NV_CHECK(wait_for(CONE_ST_READY, 1200) > 0);
        } else {                      /* unwrap for the check of the target */
            long diff = count - last_count;

            diff -= (diff > 32767) ? 65536 : 0;
            diff += (diff < -32768) ? 65536 : 0;
            board.wheel += diff;
        }
        last_count = count;
        rows++;
        board.trip_level = (level != 0);
        if ((started < plots) && (t_ms == origin_ms[started])) {
            origin = board.wheel;
        }
        if ((started < plots) && (t_ms == origin_ms[started] + 20)) {
            board.origin = origin;
            board.furthest = 0;
            board.tracking = true;
        }
        board_tick();

        if ((before == CONE_ST_READY) && (status().state == CONE_ST_RUN)) {
            NV_CHECK(started < plots);
            if (started < plots) {
                NV_CHECK_EQ(t_ms, origin_ms[started] + 20);
            }
            started++;
            board.lag_max = 0;
        }
        if ((before == CONE_ST_RUN) && (status().state != CONE_ST_RUN)) {
            finished++;
            printf("    plot %d: %ld steps, largest lag %ld, over at "
                   "%ld ms\n", finished, board.steps, board.lag_max, t_ms);
            NV_CHECK_EQ(status().state, CONE_ST_READY);
            NV_CHECK_EQ(board.steps, 16000);
            NV_CHECK_EQ(status().cone_steps, 16000);
            NV_CHECK_EQ(board.cone, 180 + (finished * REV));
            lag_max = (board.lag_max > lag_max) ? board.lag_max : lag_max;
        }
        before = status().state;
    }
    (void)fclose(log);

    NV_CHECK_EQ(rows, 4089);          /* 0 to 40,880 ms: nothing skipped */
    NV_CHECK_EQ(started, 6);
    NV_CHECK_EQ(finished, 6);
    NV_CHECK_EQ(status().plots_done, 6);
    NV_CHECK_EQ(status().missed_trips, 1);
    NV_CHECK_EQ(status().state, CONE_ST_READY);
    NV_CHECK_EQ(status().fault, CONE_FLT_NONE);
    NV_CHECK(lag_max <= 320);         /* the log stays below 5,000 steps/s */
    CHECK_BOARD();
}

int main(void)
{
    NV_RUN(CD01_one_issue_per_tick_in_every_state);
    NV_RUN(CD01_fault_tick_aborts_instead);
    NV_RUN(CD02_init_outputs_state_and_counters);
    NV_RUN(CD02_bad_config_blocks_homing);
    NV_RUN(CD03_limits_at_and_just_past);
    NV_RUN(CD03_accepted_in_idle_and_ready_only);
    NV_RUN(CD03_rejected_config_leaves_old_in_force);
    NV_RUN(CD10_planter_stops_dead_at_full_rate);
    NV_RUN(CD10_limits_hold_at_uneven_speed);
    NV_RUN(CD11_first_step_after_enable_delay);
    NV_RUN(CD20_home_accepted_in_idle_and_ready_only);
    NV_RUN(CD20_homing_speed);
    NV_RUN(CD21_start_on_flag_goes_round);
    NV_RUN(CD22_stops_180_after_edge);
    NV_RUN(CD23_edge_at_search_limit);
    NV_RUN(CD23_no_edge_within_limit);
    NV_RUN(CD30_three_active_ticks);
    NV_RUN(CD30_three_inactive_ticks_to_rearm);
    NV_RUN(CD30_held_at_power_up);
    NV_RUN(CD30_filtered_outside_ready);
    NV_RUN(CD31_origin_is_first_active_tick);
    NV_RUN(CD32_solenoid_250_ms);
    NV_RUN(CD33_missed_trips_counted_in_run_only);
    NV_RUN(CD40_target_against_travel);
    NV_RUN(CD40_no_rounding_build_up);
    NV_RUN(CD41_stop_and_roll_back);
    NV_RUN(CD41_peak_before_acceptance);
    NV_RUN(CD41_long_stop);
    NV_RUN(CD42_counter_wrap_forward);
    NV_RUN(CD42_counter_wrap_backward);
    NV_RUN(CD43_lag_at_steady_speed);
    NV_RUN(CD44_exact_steps_over_many_plots);
    NV_RUN(CD45_flag_read_in_second_tick);
    NV_RUN(CD50_stop_from_run);
    NV_RUN(CD50_stop_from_homing_and_ready);
    NV_RUN(CD50_stop_during_flag_check);
    NV_RUN(CD50_no_effect_in_other_states);
    NV_RUN(CD60_fault_switches_off_and_latches);
    NV_RUN(CD60_first_fault_is_kept);
    NV_RUN(CD61_one_tick_is_ignored_two_fault);
    NV_RUN(CD61_raised_in_every_state);
    NV_RUN(CD61_tested_first);
    NV_RUN(CD63_lag_limit_and_duration);
    NV_RUN(CD63_no_fault_at_maximum_step_rate);
    NV_RUN(CD64_slip_at_and_past_flag_edge);
    NV_RUN(CD65_clear_fault);
    NV_RUN(CD70_cone_steps_and_lag);
    NV_RUN(CD70_counts_from_power_up);
    NV_RUN(CD91_field_log_2026_04_29);
    return NV_SUMMARY();
}
