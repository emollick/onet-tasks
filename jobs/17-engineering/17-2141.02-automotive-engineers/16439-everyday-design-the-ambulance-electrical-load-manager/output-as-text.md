# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## load\_mgr.c

[Open the file](output/load_mgr.c) · C file, 16 KB

```
/* ------------------------------------------------------------------------
 * load_mgr.c    Electrical load manager, S153
 * Brightmoor Rescue Body Co.   Electrical & Controls
 *
 * Interface: load_mgr.h rev 3.0 (frozen).  Numbers: load_mgr_cal.h.
 * Requirements: FR-214 Rev C.  Tags such as [FR-07] below refer to it.
 *
 * How it decides
 *   Hold off   on amp-hours taken out of the battery since engine start,
 *              not on momentary voltage. A shortfall counts as lasting when
 *              fast idle is up and cannot cover it, or when it has run longer
 *              than a red light. Only a lasting shortfall gets a load held
 *              off, unless the battery is down to the floor or the voltage
 *              is low.
 *   Bring back on room worked out from the hot alternator curve and the
 *              measured load amps. Battery current cannot show room: once
 *              the battery is nearly full it takes the same amps whether
 *              10 A or 100 A is spare.
 *
 * Rev 1.0  2026-07-16  M. Gordon   first issue for S153, replaces v2.1
 * ------------------------------------------------------------------------ */
#include "load_mgr.h"
#include "load_mgr_cal.h"

#define TICKS(s)     ((uint32_t)(((s) / LM_CAL_DT_S) + 0.5f))
#define AH_PER_STEP  (LM_CAL_DT_S / 3600.0f)      /* Ah per A per step */
#define TICK_MAX     0xFFFFFFFFu

/* One entry per hold-off list row */
typedef enum {
    LD_FREE,        /* follows the crew switch                              */
    LD_HELD,        /* held off, comes back when there is room              */
    LD_WAIT         /* re-requested by crew, minimum off time still running */
} ld_state_t;

typedef struct {
    uint8_t ch;
    float   min_off_s;
} shed_row_t;

static const shed_row_t shed_list[LM_CAL_N_SHED] = LM_CAL_SHED_LIST;
static const float      ch_amps[LM_NUM_CH]       = LM_CAL_CH_A;
static const float      alt_rpm[LM_CAL_ALT_PTS]  = LM_CAL_ALT_RPM;
static const float      alt_a[LM_CAL_ALT_PTS]    = LM_CAL_ALT_A;

static ld_state_t ld_state[LM_CAL_N_SHED];
static uint32_t   ld_age[LM_CAL_N_SHED];    /* steps since last hold-off     */
static uint32_t   ld_lock[LM_CAL_N_SHED];   /* steps before it may come back */
static bool       ld_off_hold[LM_CAL_N_SHED]; /* held by the engine-off rule */

static uint32_t req_prev;
static uint32_t out_last;       /* what the drivers carried last step        */
static float    v_f;            /* V, filtered stud voltage                  */
static float    i_f;            /* A, filtered battery current               */
static bool     v_seen;
static bool     i_seen;
static float    v_pol;          /* V, slow part of the battery drop          */
static float    v_rest;         /* V, rest voltage learned from V and I       */
static float    q_out;          /* Ah out of the battery since engine start, */
                                /* charge put back is taken off              */
static bool     running;
static bool     off_latch;      /* engine-off hold-off has been triggered    */
static bool     critical;
static uint32_t t_run;
static uint32_t t_off;
static uint32_t t_permit;
static uint32_t t_fi;
static uint32_t t_step;         /* steps since the last hold-off or return   */
static uint32_t t_vlow;
static uint32_t t_short;        /* steps of unbroken discharge               */
static uint32_t t_room;
static uint32_t t_crit;
static uint32_t t_crit_clr;
static uint32_t t_off_vlow;
static uint32_t t_buzz;

/* ---- helpers ----------------------------------------------------------- */

static void count(uint32_t *t)
{
    if (*t < TICK_MAX) { (*t)++; }
}

/* Count while cond is true, otherwise start again. */
static void count_if(uint32_t *t, bool cond)
{
    if (cond) { count(t); } else { *t = 0u; }
}

static float min_f(float a, float b) { return (a < b) ? a : b; }

/* Hot alternator output at the stud for a crank speed, A */
static float alt_hot(float crank_rpm)
{
    const float x = crank_rpm * LM_CAL_PULLEY;
    uint32_t    i;

    if (x <= alt_rpm[0]) { return alt_a[0]; }
    for (i = 1u; i < LM_CAL_ALT_PTS; i++) {
        if (x <= alt_rpm[i]) {
            return alt_a[i - 1u] + ((alt_a[i] - alt_a[i - 1u])
                   * (x - alt_rpm[i - 1u]) / (alt_rpm[i] - alt_rpm[i - 1u]));
        }
    }
    return alt_a[LM_CAL_ALT_PTS - 1u];
}

/* Chassis base plus every output that is on, A */
static float load_amps(uint32_t on)
{
    float    a = LM_CAL_BASE_RUN_A;
    uint32_t n;

    for (n = 1u; n <= LM_NUM_CH; n++) {
        if ((on & LM_CH(n)) != 0u) { a += ch_amps[n - 1u]; }
    }
    return a;
}

/* Rear load lights are out of reach while a rear door is open [FR-15] */
static bool door_keeps_on(uint32_t i, const lm_in_t *in)
{
    return (shed_list[i].ch == LM_CAL_DOOR_CH) && in->rear_door;
}

static void hold_off(uint32_t i, bool engine_off)
{
    const uint32_t base = TICKS(LM_CAL_REHOLD_S);

    /* Same load held off again in the same spell of crew demand: double
     * the time it stays off, so a truck short of amps settles down.        */
    if (engine_off) {
        ld_lock[i] = 0u;
    } else if (ld_lock[i] == 0u) {
        ld_lock[i] = base;
    } else if (ld_lock[i] < (base * LM_CAL_REHOLD_MAX_MULT)) {
        ld_lock[i] *= 2u;
    } else {
        /* already at the limit */
    }
    ld_state[i]    = LD_HELD;
    ld_age[i]      = 0u;
    ld_off_hold[i] = engine_off;
    t_step = 0u;
    t_room = 0u;
}

/* ---- interface --------------------------------------------------------- */

void lm_init(void)
{
    uint32_t i;

    for (i = 0u; i < LM_CAL_N_SHED; i++) {
        ld_state[i]    = LD_FREE;
        ld_age[i]      = TICK_MAX;          /* never held off */
        ld_lock[i]     = 0u;
        ld_off_hold[i] = false;
    }
    req_prev = 0u;      out_last = 0u;
    v_f = 0.0f;         i_f = 0.0f;         v_pol = 0.0f;       q_out = 0.0f;
    v_rest = LM_CAL_V_REST_LOW;
    v_seen = false;     i_seen = false;
    running = false;    off_latch = false;  critical = false;
    t_run = 0u;         t_off = 0u;         t_permit = 0u;      t_fi = 0u;
    t_step = TICK_MAX;  t_vlow = 0u;        t_short = 0u;       t_room = 0u;
    t_crit = 0u;        t_crit_clr = 0u;    t_off_vlow = 0u;    t_buzz = 0u;
}

void lm_step(const lm_in_t *in, lm_out_t *out)
{
    const float    k     = LM_CAL_DT_S / (LM_CAL_FILT_TAU_S + LM_CAL_DT_S);
    const uint32_t req   = in->req;
    const bool     run   = (in->eng_state == LM_ENG_RUN);
    const bool     e_off = (in->eng_state == LM_ENG_OFF);
    /* Written so that a value that is not a number also counts as lost */
    const bool v_ok = in->v_stud_ok && (in->v_stud > LM_CAL_V_PLAUS_MIN)
                      && (in->v_stud < LM_CAL_V_PLAUS_MAX);
    const bool i_ok = in->i_batt_ok && (in->i_batt > -LM_CAL_I_PLAUS_ABS)
                      && (in->i_batt < LM_CAL_I_PLAUS_ABS);
    const bool one_ok = v_ok || i_ok;

    uint32_t i;
    uint32_t off = 0u;
    uint32_t next;              /* next load to hold off, N_SHED = none      */
    uint32_t back;              /* next load to bring back, N_SHED = none    */
    bool  permit, fi_req, fi_up, fi_pending, can_act, lasting, want;
    bool  low_v, q_over;
    float i_use, i_model, v_use;

    /* 1. Signals ------------------------------------------------- [FR-13] */
    if (v_ok) {
        v_f = v_seen ? (v_f + (k * (in->v_stud - v_f))) : in->v_stud;
    }
    if (i_ok) {
        i_f = i_seen ? (i_f + (k * (in->i_batt - i_f))) : in->i_batt;
    }
    v_seen = v_ok;              /* restart the filter after a dropout        */
    i_seen = i_ok;

    /* 2. Engine state and clocks ----------------------------------------- */
    if (run && !running) {      /* engine has just started                   */
        t_run  = 0u;
        q_out  = 0.0f;
        t_vlow = 0u;
        t_short = 0u;
        t_off  = 0u;
        off_latch = false;
    }
    running = run;
    if (run) { count(&t_run); }
    if (!run) { count(&t_off); }        /* a failed crank does not reset it  */
    count(&t_step);
    for (i = 0u; i < LM_CAL_N_SHED; i++) { count(&ld_age[i]); }

    /* 3. Battery current to use ------------------------------------------ */
    i_model = run ? (alt_hot((float)in->eng_rpm) - load_amps(out_last)) : 0.0f;
    if (i_ok) {
        i_use = i_f;
    } else if (v_ok) {
        if (v_f < LM_CAL_V_DISCH) {
            /* Discharging. Take the worse of the amp balance and what the
             * voltage drop says, so a weak alternator is caught too.       */
            i_use = min_f(i_model,
                          (v_f - LM_CAL_V_REST) / LM_CAL_R_SLOW_OHM);
            i_use = min_f(i_use, 0.0f);
        } else {
            i_use = (v_f > LM_CAL_V_CHARGED) ? LM_CAL_I_CREDIT_A : 0.0f;
        }
    } else {
        i_use = min_f(i_model, 0.0f);   /* keeps the count going, no action  */
    }
    if (run) {
        q_out -= i_use * AH_PER_STEP;
        if (q_out < 0.0f) { q_out = 0.0f; }
    }

    /* 4. Voltage to use. If the signal is lost, work it out from current and
     *    the rest voltage learned while both signals were good, moved with
     *    the amp-hours since. Never taken as better than 80 % charge.      */
    v_pol += (LM_CAL_DT_S / LM_CAL_TAU_POL_S)
             * ((min_f(i_use, 0.0f) * LM_CAL_R_POL_OHM) - v_pol);
    if (v_ok && i_ok && (i_f < -LM_CAL_LEARN_A)
        && (in->eng_state != LM_ENG_CRANK)) {
        v_rest += (LM_CAL_DT_S / LM_CAL_LEARN_TAU_S)
                  * ((v_f - (i_f * LM_CAL_R_FAST_OHM) - v_pol) - v_rest);
    }
    v_rest = min_f(v_rest + (i_use * AH_PER_STEP * LM_CAL_V_PER_AH),
                   LM_CAL_V_REST_FULL);
    v_use = v_ok ? v_f
                 : (min_f(v_rest, LM_CAL_V_REST_LOW)
                    + (min_f(i_use, 0.0f) * LM_CAL_R_FAST_OHM) + v_pol);

    /* 5. Fast idle ------------------------------------------ [FR-03, 04] */
    permit = run && in->in_park && in->park_brake && !in->svc_brake
             && !in->fi_inhibit && (in->veh_kph < LM_CAL_KPH_STOPPED)
             && (in->veh_kph > -LM_CAL_KPH_STOPPED);
    count_if(&t_permit, permit);
    fi_req = permit && (t_permit > TICKS(LM_CAL_FI_QUALIFY_S));
    count_if(&t_fi, fi_req);
    fi_up      = fi_req && (t_fi >= TICKS(LM_CAL_FI_SETTLE_S));
    fi_pending = permit && !fi_up;

    /* 6. Crew switches and rear door ------------------------- [FR-14, 15] */
    if (req != req_prev) { t_room = 0u; }   /* demand moved, judge room anew */
    for (i = 0u; i < LM_CAL_N_SHED; i++) {
        const uint32_t b    = LM_CH(shed_list[i].ch);
        const bool     rest = ld_age[i] < TICKS(shed_list[i].min_off_s);

        if ((req & ~req_prev & b) != 0u) {
            t_step = 0u;                    /* see its effect before acting  */
        }
        if ((req & b) == 0u) {
            ld_state[i] = LD_FREE;          /* switched off: released        */
            ld_lock[i]  = 0u;
        } else if (door_keeps_on(i, in)) {
            if (ld_state[i] != LD_FREE) { t_room = 0u; }
            ld_state[i] = LD_FREE;          /* on at once, whatever the mode */
        } else if (((req_prev & b) == 0u) && rest) {
            ld_state[i] = LD_WAIT;          /* new request, min off running  */
        } else if ((ld_state[i] == LD_WAIT) && !rest) {
            ld_state[i] = LD_FREE;
            t_step = 0u;
        } else {
            /* no change */
        }
    }

    /* 7. Who is next off, who is next back -------------------- [FR-06, 08] */
    next = LM_CAL_N_SHED;
    back = LM_CAL_N_SHED;
    for (i = 0u; i < LM_CAL_N_SHED; i++) {
        if (((req & LM_CH(shed_list[i].ch)) == 0u) || door_keeps_on(i, in)) {
            continue;
        }
        if ((ld_state[i] == LD_FREE) && (next == LM_CAL_N_SHED)) { next = i; }
        if (ld_state[i] == LD_HELD) { back = i; }
    }

    /* 8. Hold off, engine running ---------------------- [FR-03, 07, 10, 16] */
    count_if(&t_vlow,  run && one_ok && (v_use < LM_CAL_V_SHED));
    count_if(&t_short, run && (i_use < -LM_CAL_I_DISCH_A));
    can_act = run && one_ok && (t_run > TICKS(LM_CAL_START_BLANK_S));
    if (can_act && !fi_pending && (next < LM_CAL_N_SHED)) {
        low_v   = (t_vlow >= TICKS(LM_CAL_V_SHED_S));
        lasting = (i_use < -LM_CAL_I_DISCH_A)
                  && (fi_up || (t_short >= TICKS(LM_CAL_LASTING_S)));
        q_over  = (q_out >= LM_CAL_Q_FLOOR_AH) && (i_use < 0.0f);
        /* A load held off in the last 10 min is left alone until the battery
         * is at the floor. Its turn is not passed to the next one.    [08] */
        if (ld_age[next] >= TICKS(LM_CAL_REHOLD_S)) {
            q_over = q_over || (lasting && (q_out >= LM_CAL_Q_SHED_AH));
        }
        if ((low_v && (t_step >= TICKS(LM_CAL_STEP_VLOW_S)))
            || (q_over && (t_step >= TICKS(LM_CAL_STEP_S)))) {
            hold_off(next, false);
        }
    }

    /* 9. Hold off, engine off --------------------------------- [FR-11, 13] */
    count_if(&t_off_vlow, e_off && v_ok && (v_f < LM_CAL_OFF_V_SHED));
    count_if(&t_buzz,     e_off && v_ok && (v_f < LM_CAL_OFF_V_BUZZ));
    if (e_off && ((t_off >= TICKS(LM_CAL_OFF_TIME_S))
                  || (t_off_vlow >= TICKS(LM_CAL_OFF_V_SHED_S)))) {
        off_latch = true;
    }
    if (e_off && off_latch && one_ok && (next < LM_CAL_N_SHED)
        && (t_step >= TICKS(LM_CAL_STEP_S))) {
        hold_off(next, true);
    }

    /* 10. Bring back -------------------------------------- [FR-08, 09, 10] */
    want = false;
    if (can_act && (back < LM_CAL_N_SHED) && (i_use > 0.0f)
        && (!v_ok || (v_f > LM_CAL_V_DISCH))) {
        const float a_new = load_amps(out_last) + ch_amps[shed_list[back].ch - 1u];

        want = ((alt_hot((float)in->eng_rpm) - a_new) >= LM_CAL_ROOM_MARGIN_A);
        if (fi_up) {
            want = want && (q_out <= LM_CAL_Q_BACK_FI_AH);
        } else {
            /* On the road the next red light has to fit as well: with this
             * load on, a 60 s stop must leave 1 Ah to the floor and must
             * not pull the voltage down to the trip.                       */
            const float a_short = a_new - alt_hot(LM_CAL_CURB_RPM);
            want = want && ((q_out + (a_short * LM_CAL_STOP_S / 3600.0f))
                            <= LM_CAL_Q_BACK_ROAD_AH)
                        && ((v_rest - (a_short * LM_CAL_R_STOP_OHM))
                            >= LM_CAL_V_SHED);
        }
    }
    count_if(&t_room, want);
    if (want && (t_room >= TICKS(LM_CAL_ROOM_S))
        && (ld_age[back] >= TICKS(shed_list[back].min_off_s))
        && (ld_off_hold[back] || (ld_age[back] >= ld_lock[back]))) {
        ld_state[back] = LD_FREE;
        t_room = 0u;
        t_step = 0u;
    }

    /* 11. Outputs -------------------------------------------------- [FR-02] */
    next = LM_CAL_N_SHED;
    for (i = 0u; i < LM_CAL_N_SHED; i++) {
        const uint32_t b = LM_CH(shed_list[i].ch);
        if (ld_state[i] != LD_FREE) {
            off |= b;
        } else if (((req & b) != 0u) && !door_keeps_on(i, in)) {
            next = i;                       /* something is left to hold off */
        } else {
            /* not requested, or kept on by the door */
        }
    }
    off &= req;
    out->out_en = req & ~off;

    /* 12. Critical, engine running only ---------------------------- [FR-12] */
    if (run && one_ok && (next == LM_CAL_N_SHED)) {
        const bool drain = (i_use < -LM_CAL_CRIT_A);
        count_if(&t_crit, drain);
        count_if(&t_crit_clr, !drain);
        if (t_crit >= TICKS(LM_CAL_CRIT_S))           { critical = true; }
        if (t_crit_clr >= TICKS(LM_CAL_CRIT_CLEAR_S)) { critical = false; }
    } else {
        t_crit = 0u;
        t_crit_clr = 0u;
        critical = false;
    }

    out->fi_req = fi_req;
    out->fi_rpm = LM_CAL_FI_RPM;
    out->status = critical     ? LM_ST_CRITICAL
                : (off != 0u)  ? LM_ST_SHEDDING
                : fi_req       ? LM_ST_FAST_IDLE
                               : LM_ST_NORMAL;
    out->alarm  = critical || (t_buzz >= TICKS(LM_CAL_OFF_V_BUZZ_S));
    out->faults = (uint8_t)((v_ok ? 0u : LM_FLT_VSTUD) | (i_ok ? 0u : LM_FLT_IBATT));

    req_prev = req;
    out_last = out->out_en;
}
```

## load\_mgr\_cal.h

[Open the file](output/load_mgr_cal.h) · H file, 7 KB

```
/* ------------------------------------------------------------------------
 * load_mgr_cal.h   Electrical load manager - calibration, S153
 * Brightmoor Rescue Body Co.   Electrical & Controls
 *
 * Every number that can change between builds is here, with its unit.
 * The reason for each value is in the S153 load manager design sheet.
 *   [LL]  LL-S153 Rev F, measured amps
 *   [TR]  TR-0418 charging system test
 *   [FR]  fixed by FR-214 Rev C, do not change without a spec change
 *
 * Rev 1.0  2026-07-16  M. Gordon   first issue for S153
 * ------------------------------------------------------------------------ */
#ifndef LOAD_MGR_CAL_H
#define LOAD_MGR_CAL_H

/* --- timing base ------------------------------------------------------- */
#define LM_CAL_DT_S             0.1f    /* s, lm_step period           [FR] */

/* --- fast idle --------------------------------------------------------- */
#define LM_CAL_FI_RPM           1200u   /* rpm, set point        [LL] [TR] */
#define LM_CAL_FI_QUALIFY_S     2.0f    /* s, permissives unbroken     [FR] */
#define LM_CAL_FI_SETTLE_S      6.0f    /* s, request to "has worked"  [TR] */
#define LM_CAL_KPH_STOPPED      0.5f    /* km/h, below this is stopped      */

/* --- signal conditioning ----------------------------------------------- */
#define LM_CAL_FILT_TAU_S       0.3f    /* s, filter on V and I        [TR] */
#define LM_CAL_V_PLAUS_MIN      5.0f    /* V, below this treat as lost      */
#define LM_CAL_V_PLAUS_MAX      20.0f   /* V, above this treat as lost      */
#define LM_CAL_I_PLAUS_ABS      1500.0f /* A, beyond this treat as lost     */

/* --- hold-off, engine running ------------------------------------------ */
#define LM_CAL_Q_SHED_AH        1.0f    /* Ah out of battery, lasting shortfall */
#define LM_CAL_LASTING_S        75.0f   /* s, shortfall is lasting, no fast idle */
#define LM_CAL_Q_FLOOR_AH       3.5f    /* Ah out of battery, hold off regardless */
#define LM_CAL_I_DISCH_A        0.5f    /* A, more than this is discharging */
#define LM_CAL_V_SHED           12.20f  /* V, low voltage hold-off          */
#define LM_CAL_V_SHED_S         2.0f    /* s, low voltage persistence       */
#define LM_CAL_STEP_S           2.0f    /* s, between hold-offs             */
#define LM_CAL_STEP_VLOW_S      1.0f    /* s, the same, voltage low         */
#define LM_CAL_START_BLANK_S    10.0f   /* s, no hold-off after start  [FR] */

/* --- return ------------------------------------------------------------ */
#define LM_CAL_REHOLD_S         600.0f  /* s, off time and re-hold guard [FR] */
#define LM_CAL_REHOLD_MAX_MULT  4u      /* x, limit of the doubling         */
#define LM_CAL_ROOM_MARGIN_A    5.0f    /* A, spare after the load is back  */
#define LM_CAL_ROOM_S           5.0f    /* s, room must last this long      */
#define LM_CAL_Q_BACK_FI_AH     0.5f    /* Ah, or less, to return at FI     */
#define LM_CAL_Q_BACK_ROAD_AH   2.5f    /* Ah, limit after one more stop     */
#define LM_CAL_STOP_S           60.0f   /* s, design traffic stop      [FR] */
#define LM_CAL_CURB_RPM         650.0f  /* rpm, curb idle              [TR] */

/* --- critical ---------------------------------------------------------- */
#define LM_CAL_CRIT_A           5.0f    /* A, discharge                [FR] */
#define LM_CAL_CRIT_S           30.0f   /* s, to set                   [FR] */
#define LM_CAL_CRIT_CLEAR_S     5.0f    /* s, below 5 A to clear            */

/* --- engine off, key on ------------------------------------------------ */
#define LM_CAL_OFF_TIME_S       300.0f  /* s, engine off               [FR] */
#define LM_CAL_OFF_V_SHED       12.0f   /* V                           [FR] */
#define LM_CAL_OFF_V_SHED_S     10.0f   /* s                           [FR] */
#define LM_CAL_OFF_V_BUZZ       11.8f   /* V                           [FR] */
#define LM_CAL_OFF_V_BUZZ_S     10.0f   /* s                           [FR] */

/* --- battery, two group 31 AGM ----------------------------------------- */
#define LM_CAL_V_DISCH          12.95f  /* V, below: discharging       [TR] */
#define LM_CAL_V_CHARGED        13.80f  /* V, above: regulator holding [TR] */
#define LM_CAL_I_CREDIT_A       8.0f    /* A, charge assumed, I lost   [TR] */
#define LM_CAL_V_REST           12.82f  /* V, at rest, 97 % charge     [TR] */
#define LM_CAL_R_SLOW_OHM       0.0044f /* ohm, 180 s value            [TR] */
#define LM_CAL_V_REST_LOW       12.64f  /* V, at rest, 80 % charge     [TR] */
#define LM_CAL_V_REST_FULL      12.85f  /* V, at rest, 100 % charge    [TR] */
#define LM_CAL_V_PER_AH         0.0052f /* V/Ah, rest V against charge [TR] */
#define LM_CAL_LEARN_A          20.0f   /* A, discharge needed to learn rest V */
#define LM_CAL_LEARN_TAU_S      10.0f   /* s, learning filter               */
#define LM_CAL_R_STOP_OHM       0.0037f /* ohm, 60 s value             [TR] */
#define LM_CAL_R_FAST_OHM       0.0026f /* ohm, 1 s value              [TR] */
#define LM_CAL_R_POL_OHM        0.0017f /* ohm, slow part              [TR] */
#define LM_CAL_TAU_POL_S        60.0f   /* s, slow part                [TR] */

/* --- alternator at the stud, 93 C air inlet ---------------------------- */
#define LM_CAL_PULLEY           3.00f   /* alternator rev per crank rev [TR] */
#define LM_CAL_ALT_PTS          11u
/* First point: output taken as nothing at 1200; not mapped below 1500.     */
#define LM_CAL_ALT_RPM  { 1200.0f, 1500.0f, 1800.0f, 2000.0f, 2500.0f, \
                          3000.0f, 3500.0f, 4000.0f, 5000.0f, 6000.0f, 7000.0f }
#define LM_CAL_ALT_A    {    0.0f,   88.0f,  148.0f,  178.0f,  226.0f, \
                           255.0f,  277.0f,  299.0f,  317.0f,  327.0f,  330.0f }

/* --- loads, A measured at 13.8 V --------------------------------------- */
#define LM_CAL_BASE_RUN_A       57.0f   /* A, chassis base, engine running  */
#define LM_CAL_CH_A { \
    31.5f,  8.5f, 12.0f,  4.2f,  8.8f,  1.4f, 17.5f, 11.0f, /* CH01-CH08 */ \
     5.6f,  5.5f, 23.0f,  6.0f, 46.0f,  8.0f,  0.0f, 11.5f, /* CH09-CH16 */ \
    11.5f,  6.5f,  9.0f, 34.0f,  7.5f,  3.0f,  0.0f,  0.0f  /* CH17-CH24 */ }

/* --- hold-off list, first off at the top. { channel, minimum off s } ---- */
/* A channel that is not in this list is never held off.                    */
#define LM_CAL_N_SHED           9u
#define LM_CAL_SHED_LIST { \
    { 21u,  10.0f },    /* C  convenience outlets, USB        */ \
    { 13u,  30.0f },    /* C  inverter                        */ \
    { 22u,  10.0f },    /* C  step and ground lights          */ \
    { 18u,  10.0f },    /* C  dome lights, high               */ \
    { 14u,  10.0f },    /* C  rear load lights, see FR-214-15 */ \
    { 19u,  10.0f },    /* B  warning lights, secondary       */ \
    { 17u,  10.0f },    /* B  scene lights, right             */ \
    { 16u,  10.0f },    /* B  scene lights, left              */ \
    { 20u, 180.0f } }   /* B  patient A/C clutch and fans     */
#define LM_CAL_DOOR_CH          14u     /* stays on with a rear door open   */

#endif
```

## S153\_Load\_Manager\_Design\_Sheet.pdf

[Open the file](output/S153_Load_Manager_Design_Sheet.pdf) · PDF, 358 KB

```
--- page 1 of 5 ---
S153 load manager design sheet   |   load_mgr.c Rev 1.0   |   Brightmoor Rescue Body Co., Electrical & Controls
Page 1
S153 Load Manager: Design Sheet
For design review, Friday, July 17, 2026. Covers load_mgr.c and load_mgr_cal.h Rev 1.0. Works to FR-214 Rev C, load list LL-S153
Rev F (measured amps), TR-0418 and load_mgr.h rev 3.0. All results are from the desktop bench and a check program. Nothing has
run on the truck yet.
Fast idle set point: 1200 rpm. The hot alternator makes 281 A there. Chassis base, class A and class B plus 20 A for
recharging need 278 A. The step below, 1150 rpm, makes 275 A and is 3 A short. 1200 is one step under the 1250 rpm
noise limit.
Hot night, parked, everything on: the crew loses the USB outlets and the inverter (120 V outlets, blanket warmer).
Demand is 329 A against 281 A. Both go off about a minute after the engine starts, once, and stay off. Patient A/C, scene
lights, all warning lights, dome and rear load lights stay on, with 6 A left for the battery. For the inverter to come back the
crew has to switch off 45 A, for example the A/C and one side of scene lights.
Hot, stuck in traffic in Drive, everything on: no fast idle, so the alternator makes 170 A. Every class B and C load goes
off in turn, A/C last, and class A alone still loses 21 A. See limit 1 below.
1 Amp balance behind 1200 rpm
Load, measured A
A
Running total
Chassis base, engine running
57.0
57.0
Class A, CH01 to CH12
135.0
192.0
Class B, CH16, 17, 19, 20
66.0
258.0
Recharging, FR-214-05
20.0
278.0
Class C, CH13, 14, 18, 21, 22
(not counted in 05)
71.0
329.0 without the
20
Crank rpm
Shaft rpm
Hot, A
Against 278
650
1950
170.5
-107.5
900 (S149)
2700
237.6
-40.4
1150
3450
274.8
-3.2
1200
3600
281.4
+3.4
1250
3750
288.0
+10.0
Output is read between TR-0418 points in a straight line: 277 A at 3500 shaft rpm, 299 A at 4000. Measured amps are used. With
nameplate amps the same sum is 346 A, which the hot alternator does not reach at any set point up to 1400 rpm. The margin over
the rule is thin at 3.4 A, but it sits on top of the 20 A for recharging.
2 Limits the review should decide on
What happens
Decision
1
Hot, standing in Drive, FR-214-07 cannot be met for long. With every B and C load off, base
and class A still exceed the 170 A available. 5 Ah is gone after 7 min with everything on at the start,
14 min with the responding load. No software setting changes this. Park and park brake do: they
bring fast idle.
Accept with a crew instruction, or ask the
chassis supplier about fast idle in Drive or
Neutral.
2
Critical buzzer at a long hot red light. As FR-214-12 reads, a truck running only class A is critical
30 s into a hot stop. Built as written.
Keep, or ask for a longer time in FR-214-12.
3
Both battery signals lost: FR-214-13 allows no new hold-off. On the bench call that took 13.5 Ah
out of the battery, and the 5 min engine-off rule does not act either.
Accept, or allow the 5 min rule on time alone.
4
FR-214-10 against 07. Started hot with the battery at 60 %, everything on and no fast idle, voltage
is below 12.1 V for 13 s, because nothing may go off in the first 10 s.
Accept. The start rule was given priority.

--- page 2 of 5 ---
S153 load manager design sheet   |   load_mgr.c Rev 1.0   |   Brightmoor Rescue Body Co., Electrical & Controls
Page 2
3 How it decides
Old logic. v2 watches stud voltage. The regulator holds 14.0 V when it can carry the load and the battery sits near 12.6 V when it
cannot, so dropping one load always looks like recovery and bringing it back always looks like trouble. That is the cycling Otis saw at
Wexmere. It also idles at 900 rpm, where the hot alternator is 20 A short of base, A and B alone.
Hold off on amp-hours. The new logic counts amp-hours out of the battery since engine start, and takes off what is put back. A red
light costs up to about 2 Ah and is ridden through. A load is held off only when the shortfall is a lasting one: fast idle is up and still
cannot cover it, or it has run longer than a red light. The 3.5 Ah floor and the 12.2 V trip act regardless.
Bring back on worked-out room. Battery current cannot show room, because a nearly full battery takes the same amps whether
10 or 100 A is spare. Room is the hot alternator curve at the present rpm, less the list amps of what is on, less the load coming back,
and must be 5 A or more. On the road one more 60 s red light must also fit. After a hold-off with the engine running a load stays off at
least 10 min. If it is held off again the time doubles to 20, then 40 min.
Crew control. Switching a held-off load off and on again brings it back after its minimum off time (FR-214-14), at the crew's choice.
Truck states
ENGINE OFF
Hold off C then B, 2 s apart,
once off 5 min, or below 12.0 V
for 10 s. Nothing comes back.
Buzzer: below 11.8 V for 10 s
CRANK / JUST STARTED
No hold-off, nothing comes back.
Amp-hour count starts from zero
when the engine runs.
RUNNING, NO FAST IDLE
Hold off if: short for 75 s and
1.0 Ah out, or 3.5 Ah out,
or below 12.2 V for 2 s
CRITICAL
All B and C off, still losing
over 5 A after 30 s.
Status 3 and buzzer
FAST IDLE ASKED
No hold-off for 8 s:
2 s permissives, then 6 s
to climb and settle
at 1200 rpm
FAST IDLE UP
Hold off if: still short and
1.0 Ah out, or 3.5 Ah out,
or below 12.2 V for 2 s
key to start
10 s after
start
engine stops,
any state
all
permissives
one lost
8 s
unbroken
one lost, same
0.1 s step
loss under 5 A for 5 s,
or a load can be held off
Each class B and C load
ON
follows the
crew switch
HELD OFF
status 2
off since its turn came
WAITING
minimum off time running
a hold-off rule is met and it is this load's turn in the list
room for it for 5 s, 10 min since hold-off, and every later load in the list is back
CH14 only: rear door opens, at once
crew switches it off and on
A/C 180 s, inverter 30 s, others 10 s
Hold-off order: CH21, 13, 22, 18, 14, then class B CH19, 17, 16, 20. Returns run the other way. Loads go off 2 s apart, 1 s apart
when the voltage is low. Loads held off by the engine-off rule do not wait 10 min after a start, so the secondary warning lights are
back for the run. At fast idle a return also needs the battery back within 0.5 Ah.
Signals
Current used
Voltage used
Both good
Measured
Measured
Current lost
If voltage says discharging, below 12.95 V: the worse of the amp balance
and the voltage drop. If charging: 8 A assumed.
Measured
Voltage lost
Measured
Worked out from current and the last known rest
voltage, never better than 80 % charge
Both lost
No hold-off and no return, except crew switch and rear door. Fast idle still asked for. Class A follows the switches. Both fault bits
set.

--- page 3 of 5 ---
S153 load manager design sheet   |   load_mgr.c Rev 1.0   |   Brightmoor Rescue Body Co., Electrical & Controls
Page 3
4 Calibration values
Every number in load_mgr_cal.h, without its LM_CAL_ prefix. Values marked FR are fixed by FR-214.
Name
Value
Why this number
DT_S
0.1 s
FR-01 step time.
FI_RPM
1200 rpm
Section 1. Lowest 50 rpm step that meets FR-05.
FI_QUALIFY_S
2.0 s
FR-04.
FI_SETTLE_S
6.0 s
2.2 s to climb from 650 at 250 rpm/s, 1 s for the filter, the rest is time to see the effect (FR-03).
KPH_STOPPED
0.5 km/h
Zero speed, allowing for a signal that is not exactly zero. Confirm against the chassis signal.
FILT_TAU_S
0.3 s
Brings noise of ±0.04 V and ±2 A down to about ±0.02 V and ±0.9 A, and still shows 95 % of a
step in 1 s.
V_PLAUS_MIN, MAX
I_PLAUS_ABS
5, 20 V
1500 A
Outside anything a 12 V truck can show, cranking included. A value beyond these is treated as a
lost signal even if its OK flag is set.
Q_SHED_AH
1.0 Ah
At fast idle waiting gains nothing. Hot with everything on it is reached in about 75 s, and it leaves
4 Ah for the drive that follows.
LASTING_S
75 s
FR-16 stop of 60 s, plus the slowing down and pulling away when the alternator is already short.
Q_FLOOR_AH
3.5 Ah
Leaves 1.5 Ah to the limit of 5. Taking all nine loads off uses at most 0.7 Ah. Highest seen on the
recorded call is 2.68 Ah.
I_DISCH_A
0.5 A
Near zero but clear of noise. A drain smaller than this would need 8 h to go from 1 to 5 Ah.
V_SHED
12.20 V
0.1 V above the FR-07 limit, for noise and for the time the steps take.
V_SHED_S
2.0 s
Rides through switching dips. With 1 s steps all nine loads are off in 10 s.
STEP_S
2.0 s
Over six filter time constants, so the effect of one step is fully seen (FR-06).
STEP_VLOW_S
1.0 s
Three time constants, 95 % seen. Faster because FR-07 allows 10 s in all.
START_BLANK_S
10 s
FR-10.
REHOLD_S
600 s
FR-08. Used as the off time and as the guard against a second hold-off.
REHOLD_MAX_MULT
4
Caps the doubling at 40 min. A truck that is short of amps settles instead of cycling.
ROOM_MARGIN_A
5 A
Unit 0001 and the load list agree within 1 A in total and 0.8 A on any one load. Under the 5.9 A
left on a hot scene, so the loads kept there can also return there.
ROOM_S
5 s
Outlasts a gear change.
Q_BACK_FI_AH
0.5 Ah
Half the hold-off level, so a return does not start at the edge.
Q_BACK_ROAD_AH
STOP_S, CURB_RPM
2.5 Ah
60 s, 650 rpm
With the load back, one more FR-16 stop at curb idle must end 1 Ah short of the floor.
CRIT_A, CRIT_S
5 A, 30 s
FR-12.
CRIT_CLEAR_S
5 s
Keeps the buzzer from chattering.
OFF_TIME_S, OFF_V_SHED(_S),
OFF_V_BUZZ(_S)
300 s, 12.0 V (10 s),
11.8 V (10 s)
FR-11.
V_DISCH
12.95 V
Above a full battery at rest, 12.85 V, and below 13.07 V, where charging starts in the bench
model at 97 %. A low battery on a weak charge can read as discharging, which errs on the safe
side.
V_CHARGED
13.80 V
Regulator holds 14.0 V. 0.2 V allowance.
I_CREDIT_A
8 A
Half the 16 A that TR-0418 gives at 97 % charge. Only used with the current signal lost.
V_REST, V_REST_LOW,
V_REST_FULL
12.82, 12.64, 12.85 V
TR-0418 rest voltage at 97, 80 and 100 % charge.
R_FAST, R_STOP, R_SLOW
(_OHM)
2.6, 3.7, 4.4 mohm
TR-0418 step discharge at 1, 60 and 180 s.
R_POL_OHM, TAU_POL_S
1.7 mohm, 60 s
Slow part of the drop, fitted between the 1 s and 180 s readings.
V_PER_AH
0.0052 V/Ah
TR-0418: 0.52 V from 100 to 50 % of 200 Ah.
LEARN_A, LEARN_TAU_S
20 A, 10 s
Ten times the sensor noise, and slow enough to ignore switching.
PULLEY, ALT_RPM, ALT_A,
ALT_PTS
3.00, table, 11
TR-0418 at 93 °C. Below 1500 shaft rpm, not mapped, a line to zero at 1200 is assumed. Curb
idle is 1950, so it is not used in service.
BASE_RUN_A, CH_A
57.0 A, table
LL-S153 Rev F measured amps.
SHED_LIST, N_SHED
table, 9
Order and minimum off times from LL-S153 Rev F.
DOOR_CH
14
FR-15, rear load lights.

--- page 4 of 5 ---
S153 load manager design sheet   |   load_mgr.c Rev 1.0   |   Brightmoor Rescue Body Co., Electrical & Controls
Page 4
5 Bench results, recorded call of June 30
Christian's bench_sim.c rev 5, unchanged. Signal loss is at 300 s, before anything is held off.
Recorded call, 3491 s
v2
New
v2, current
lost
New, current
lost
v2, voltage
lost
New, voltage
lost
Hold-offs, all loads
60
6
60
4
11
6
  of these, engine running
55
2
55
2
11
2
Inverter drops
18
2
18
1
5
2
Inverter off, engine running, min
28
18
28
30
46
18
Patient A/C drops
5
0
5
0
1
0
Secondary warning light drops
8
0
7
0
2
0
Shortest time between two drops of one load
8 s
2110 s
8 s
none twice
8 s
2110 s
Rear load lights off with a door open, s
476
0
472
0
573
0
Deepest discharge, running, Ah (limit 5)
0.82
2.68
0.89
1.43
0.36
2.68
Lowest voltage, running, V
12.25
11.96
12.25
11.96
12.25
11.96
Longest below 12.1 V, s (limit 10)
0.0
0.9
0.0
0.9
0.0
0.9
Class A mismatch, steps
0
0
0
0
0
0
Fast idle held after a permissive is lost, s
0.0
0.0
0.0
0.0
0.0
0.0
Green: fast idle requested by the new logic. Grey band: engine off or cranking. In the middle panels a thin bar means switched on by the crew, a thick bar
means held off.
Reading it. With the engine running the new logic holds off two loads once, at 621 and 623 s on scene, and brings both back when
the truck is under way to the hospital. It rides through all the red lights, the longest 45 s. The second group is FR-214-11 at 5 min
engine off. It uses more of the battery than v2, 2.68 Ah against 0.82, which is the design: the battery covers the stops. The 11.96 V is
the first second after the start, not a running condition.
With current lost, recharge is counted at a cautious 8 A, so the inverter stays off through the transport. With voltage lost, the result is
the same as with both signals. v2 with voltage lost reads 0 V and holds everything off, the A/C included, for the rest of the running
time.

--- page 5 of 5 ---
S153 load manager design sheet   |   load_mgr.c Rev 1.0   |   Brightmoor Rescue Body Co., Electrical & Controls
Page 5
Both signal losses were also started at every 60 s through the call. The deepest discharge was 2.68 Ah and no load was held off
twice in 10 min in any of those 116 runs.
6 FR-214 coverage
"Bench" is the recorded call. D-numbers are cases in check_fr214.c, which uses the bench's electrical model with hot air, low
battery, demand and failed signals set by hand. "Random" is 5000 made-up hours, 43,127 hold-offs, every step checked against its
own copy of the load list. Results are in support/.
FR-214
Shown by bench?
How covered, and result
01
Yes
Header unchanged. Builds with no warnings under -Wall -Wextra with gcc and clang. Cortex-M4F compile also
clean: 4 kB code, 0.2 kB RAM. The BCM-24 tool chain itself was not available.
02
Yes
No mismatch in any bench run or random hour, failed signals included.
03
Yes
Scene: permissives at 613 s, fast idle at 615 s, first hold-off at 621 s.
04
In part
Bench: request drops in the same step. The log only breaks some permissives, so D14 breaks each of the six in
turn: none missed, 2.0 to 2.2 s to return.
05
By calculation
Section 1. The bench does not hold 93 °C. D1 does: hot, everything on, 1 h at 1200 rpm ends at +5.9 A with two
loads off.
06
Yes
Order and spacing also checked in random hours: no breaks.
07
In part
Bench 2.68 Ah. Hot 5 min standstill 3.14 Ah (D4). Battery at 60 %: lowest 12.12 V (D7). Alternator 20 % weak: 1.12
Ah (D8). No random hour passed 5 Ah. Exceptions are limits 1 and 4 in section 2. With the voltage signal lost,
voltage is inferred: one random hour in 5000 was under 12.1 V for more than 10 s with loads still on.
08
Yes
No load was held off twice in 10 min with the engine running both times. It does happen around engine-off hold-offs:
FR-214-11 orders a second one (653 in random hours), or a low battery after the restart needs the load again (212,
of which 58 with current lost, where amp-hours are estimated).
09
Not reached
On the call every return comes later than the minimum. D12: inverter switched off and on again about 5 s after
hold-off returns at 30.0 s. Random: no breaks.
10
In part
The log has two starts and nothing is due then. D7s needs a hold-off at once and gets it after 10 s.
11
In part
Bench shows the 5 min rule on class C. D9 adds class B. D10: 12.0 V trip at 10.6 s, buzzer at 11.79 V.
12
Status 0 to 2 only
D2: fast idle refused, hot, everything on: all nine off, critical and buzzer at 91 s. D16: limit 2.
13
One signal lost: yes
Both lost, D13: nothing more off, nothing back, fast idle kept, both fault bits set.
14
Not reached
D12 above, and random crew switching.
15
Not reached
The lights are never held off with a door open on the call. D11: door opens after CH14 is held off, back in 0.1 s and
CH19 goes instead when needed.
16
Stops to 45 s
D3: 60 s stop, hot, responding load of the call: no hold-off with both signals, voltage lost or current lost. 1.79 Ah,
lowest 12.42 V.
7 Assumptions, and what to look at on 0001
• Fast idle is requested whenever it is permitted, as on S149, not only when amps are short. The truck therefore sits at 1200 rpm
whenever it is parked and running.
• An open rear door overrides the start and cranking rules as well as FR-214-09. A door closing does not count as steady demand,
so CH14 can be held off again afterwards.
• Critical applies with the engine running. With it off the FR-214-11 buzzer applies, otherwise the buzzer would sound all the time
after 5 min.
• Room is judged on the hot curve at all times. On a cool night loads come back somewhat later than they could.
On the truck, before release: 1200 rpm requested gives 1200 rpm; net battery amps on a hot soaked scene with everything on
(expect +6 A with inverter and USB off); the same with the A/C compressor cycling, which the bench does not model; and zero
reading of the speed and current signals.
```

## support/bench\_runs.txt

[Open the file](output/support/bench_runs.txt) · text, 21 KB

```
bench_sim.c rev 5, call_S153-0001_20260630.csv

==================== new load_mgr.c   both signals good
    0.0  status 0
   49.0  fast idle ON (1200)
   49.0  status 1
   99.0  fast idle off (1200)
   99.0  status 0
  615.0  fast idle ON (1200)
  615.0  status 1
  620.9  shed    CH21   V 12.72  I   -12.8  rpm 1200
  620.9  status 2
  622.9  shed    CH13   V 12.74  I    -5.5  rpm 1200
  848.0  fast idle off (1200)
  885.0  fast idle ON (1200)
 1659.0  fast idle off (1200)
 1671.4  restore CH13   V 14.00  I   +12.9  rpm 2039
 1676.4  restore CH21   V 14.00  I   +12.9  rpm 1711
 1676.4  status 0
 2335.0  fast idle ON (1200)
 2335.0  status 1
 2431.0  fast idle off (1200)
 2431.0  status 0
 2730.9  shed    CH21   V 12.20  I  -133.8  rpm    0
 2730.9  status 2
 2732.9  shed    CH13   V 12.22  I  -126.5  rpm    0
 2734.9  shed    CH18   V 12.34  I   -81.3  rpm    0
 2736.9  shed    CH14   V 12.35  I   -74.8  rpm    0
 2943.0  fast idle ON (1200)
 2955.9  restore CH18   V 14.00  I   +48.7  rpm 1200
 2960.9  restore CH13   V 14.00  I   +48.5  rpm 1200
 2965.9  restore CH21   V 14.00  I   +48.4  rpm 1200
 2965.9  status 1
 3016.0  fast idle off (1200)
 3016.0  status 0
 3421.0  fast idle ON (1200)
 3421.0  status 1
 3471.0  fast idle off (1200)
 3471.0  status 0

--- totals, 3491 s ---
lowest stud voltage, engine running   11.96 V at 47.7 s
longest time below 12.1 V, running    0.9 s
deepest net discharge, engine running 2.68 Ah
fast idle on                          1276 s
fast idle held after permissive lost  0.0 s max
class A request/output mismatch       0 steps
sheds by channel                      CH13:2 CH14:1 CH18:1 CH21:2

==================== new load_mgr.c   -ifault 300
    0.0  status 0
   49.0  fast idle ON (1200)
   49.0  status 1
   99.0  fast idle off (1200)
   99.0  status 0
  615.0  fast idle ON (1200)
  615.0  status 1
  620.9  shed    CH21   V 12.72  I   -12.8  rpm 1200
  620.9  status 2
  622.9  shed    CH13   V 12.74  I    -5.5  rpm 1200
  848.0  fast idle off (1200)
  885.0  fast idle ON (1200)
 1659.0  fast idle off (1200)
 2335.0  fast idle ON (1200)
 2431.0  fast idle off (1200)
 2730.9  shed    CH18   V 12.45  I   -81.3  rpm    0
 2732.9  shed    CH14   V 12.47  I   -74.8  rpm    0
 2943.0  fast idle ON (1200)
 2955.9  restore CH18   V 14.00  I   +35.6  rpm 1200
 2960.9  restore CH13   V 14.00  I   +35.5  rpm 1200
 2965.9  restore CH21   V 14.00  I   +35.4  rpm 1200
 2965.9  status 1
 3016.0  fast idle off (1200)
 3016.0  status 0
 3421.0  fast idle ON (1200)
 3421.0  status 1
 3471.0  fast idle off (1200)
 3471.0  status 0

--- totals, 3491 s ---
lowest stud voltage, engine running   11.96 V at 47.7 s
longest time below 12.1 V, running    0.9 s
deepest net discharge, engine running 1.43 Ah
fast idle on                          1276 s
fast idle held after permissive lost  0.0 s max
class A request/output mismatch       0 steps
sheds by channel                      CH13:1 CH14:1 CH18:1 CH21:1

==================== new load_mgr.c   -vfault 300
    0.0  status 0
   49.0  fast idle ON (1200)
   49.0  status 1
   99.0  fast idle off (1200)
   99.0  status 0
  615.0  fast idle ON (1200)
  615.0  status 1
  620.9  shed    CH21   V 12.72  I   -12.8  rpm 1200
  620.9  status 2
  622.9  shed    CH13   V 12.74  I    -5.5  rpm 1200
  848.0  fast idle off (1200)
  885.0  fast idle ON (1200)
 1659.0  fast idle off (1200)
 1671.4  restore CH13   V 14.00  I   +12.9  rpm 2039
 1676.4  restore CH21   V 14.00  I   +12.9  rpm 1711
 1676.4  status 0
 2335.0  fast idle ON (1200)
 2335.0  status 1
 2431.0  fast idle off (1200)
 2431.0  status 0
 2730.9  shed    CH21   V 12.20  I  -133.8  rpm    0
 2730.9  status 2
 2732.9  shed    CH13   V 12.22  I  -126.5  rpm    0
 2734.9  shed    CH18   V 12.34  I   -81.3  rpm    0
 2736.9  shed    CH14   V 12.35  I   -74.8  rpm    0
 2943.0  fast idle ON (1200)
 2955.9  restore CH18   V 14.00  I   +48.7  rpm 1200
 2960.9  restore CH13   V 14.00  I   +48.5  rpm 1200
 2965.9  restore CH21   V 14.00  I   +48.4  rpm 1200
 2965.9  status 1
 3016.0  fast idle off (1200)
 3016.0  status 0
 3421.0  fast idle ON (1200)
 3421.0  status 1
 3471.0  fast idle off (1200)
 3471.0  status 0

--- totals, 3491 s ---
lowest stud voltage, engine running   11.96 V at 47.7 s
longest time below 12.1 V, running    0.9 s
deepest net discharge, engine running 2.68 Ah
fast idle on                          1276 s
fast idle held after permissive lost  0.0 s max
class A request/output mismatch       0 steps
sheds by channel                      CH13:2 CH14:1 CH18:1 CH21:2

==================== v2 load_mgr_v2.c   both signals good
    0.0  status 0
    2.9  shed    CH21   V 12.51  I  -115.0  rpm    0
    2.9  status 2
    5.9  shed    CH13   V 12.52  I  -107.7  rpm    0
   47.0  fast idle ON (900)
   53.7  restore CH20   V 14.00  I   +18.0  rpm  900
   68.7  restore CH19   V 14.00  I   +17.9  rpm  900
   88.7  restore CH13   V 14.00  I   +17.7  rpm  900
   91.7  shed    CH13   V 12.76  I    -6.6  rpm  900
   96.7  restore CH13   V 14.00  I   +17.6  rpm  900
   99.0  fast idle off (900)
   99.7  shed    CH13   V 12.57  I   -79.4  rpm  654
  114.3  restore CH13   V 14.00  I   +17.7  rpm 1921
  119.3  restore CH21   V 14.00  I   +17.6  rpm 1640
  119.3  status 0
  170.9  shed    CH21   V 12.57  I   -87.3  rpm  659
  170.9  status 2
  173.9  shed    CH13   V 12.57  I   -82.9  rpm  653
  185.9  shed    CH19   V 12.69  I   -37.2  rpm  655
  200.2  restore CH19   V 14.00  I   +17.6  rpm 1888
  220.2  restore CH13   V 14.00  I   +17.4  rpm 1591
  225.2  restore CH21   V 14.00  I   +17.4  rpm 1587
  225.2  status 0
  280.9  shed    CH21   V 12.56  I   -91.0  rpm  659
  280.9  status 2
  283.9  shed    CH13   V 12.58  I   -83.8  rpm  659
  295.9  shed    CH19   V 12.68  I   -39.9  rpm  657
  304.9  shed    CH20   V 12.70  I   -30.3  rpm  659
  323.9  restore CH20   V 14.00  I   +17.6  rpm 1570
  338.9  restore CH19   V 14.00  I   +17.4  rpm 1701
  358.9  restore CH13   V 14.00  I   +17.2  rpm 1640
  363.9  restore CH21   V 14.00  I   +17.2  rpm 1640
  363.9  status 0
  396.5  shed    CH21   V 12.55  I   -96.8  rpm  653
  396.5  status 2
  399.5  shed    CH13   V 12.56  I   -89.5  rpm  653
  413.4  restore CH13   V 14.00  I   +17.2  rpm 1936
  418.4  restore CH21   V 14.00  I   +17.1  rpm 1860
  418.4  status 0
  514.5  shed    CH21   V 12.55  I  -100.9  rpm  649
  514.5  status 2
  517.5  shed    CH13   V 12.56  I   -91.8  rpm  653
  529.5  shed    CH19   V 12.67  I   -45.9  rpm  655
  538.5  shed    CH20   V 12.69  I   -37.1  rpm  655
  551.9  restore CH20   V 14.00  I   +17.0  rpm 1574
  566.9  restore CH19   V 14.00  I   +16.8  rpm 1693
  586.9  restore CH13   V 14.00  I   +16.6  rpm 1636
  591.9  restore CH21   V 14.00  I   +16.6  rpm 1640
  591.9  status 0
  606.6  shed    CH21   V 12.54  I   -99.5  rpm  655
  606.6  status 2
  609.6  shed    CH13   V 12.55  I   -94.1  rpm  651
  613.0  fast idle ON (900)
  663.0  shed    CH18   V 12.75  I   -18.4  rpm  900
  673.7  shed    CH14   V 12.77  I   -12.0  rpm  900
  848.0  fast idle off (900)
  851.0  shed    CH19   V 12.62  I   -69.8  rpm  661
  854.0  shed    CH17   V 12.63  I   -61.9  rpm  659
  879.2  shed    CH16   V 12.66  I   -52.5  rpm  655
  882.2  shed    CH20   V 12.68  I   -43.6  rpm  649
  883.0  fast idle ON (900)
  888.1  restore CH20   V 14.00  I   +17.8  rpm  900
  893.1  restore CH16   V 14.00  I   +17.7  rpm  900
  898.1  restore CH17   V 13.79  I   +13.7  rpm  900
 1633.0  restore CH19   V 13.78  I   +13.5  rpm  900
 1643.0  restore CH18   V 13.31  I    +4.6  rpm  900
 1659.0  fast idle off (900)
 1661.9  shed    CH18   V 12.63  I   -66.5  rpm  657
 1669.8  restore CH18   V 14.00  I   +17.7  rpm 1747
 1679.8  restore CH13   V 14.00  I   +17.6  rpm 1636
 1684.8  restore CH21   V 14.00  I   +17.5  rpm 1693
 1684.8  status 0
 1759.9  shed    CH21   V 12.70  I   -41.4  rpm  975
 1759.9  status 2
 1762.9  shed    CH13   V 12.50  I  -114.5  rpm  651
 1768.9  shed    CH18   V 12.62  I   -64.8  rpm  661
 1774.9  shed    CH19   V 12.63  I   -60.1  rpm  657
 1783.9  shed    CH20   V 12.64  I   -51.2  rpm  657
 1803.1  restore CH20   V 14.00  I   +17.9  rpm 1624
 1818.1  restore CH19   V 14.00  I   +17.7  rpm 1691
 1828.1  restore CH18   V 14.00  I   +17.6  rpm 1585
 1838.1  restore CH13   V 14.00  I   +17.5  rpm 1644
 1843.1  restore CH21   V 14.00  I   +17.5  rpm 1688
 1843.1  status 0
 1927.7  shed    CH21   V 12.70  I   -43.4  rpm  965
 1927.7  status 2
 1930.7  shed    CH13   V 12.51  I  -111.9  rpm  657
 1936.7  shed    CH18   V 12.62  I   -67.6  rpm  655
 1942.7  shed    CH19   V 12.63  I   -61.1  rpm  655
 1950.6  restore CH19   V 14.00  I   +17.4  rpm 1745
 1960.6  restore CH18   V 14.00  I   +17.3  rpm 1782
 1970.6  restore CH13   V 14.00  I   +17.2  rpm 1699
 1975.6  restore CH21   V 14.00  I   +17.2  rpm 1583
 1975.6  status 0
 2025.9  shed    CH21   V 12.72  I   -32.4  rpm 1037
 2025.9  status 2
 2028.9  shed    CH13   V 12.50  I  -114.6  rpm  651
 2034.9  shed    CH18   V 12.61  I   -70.3  rpm  649
 2040.9  shed    CH19   V 12.63  I   -60.2  rpm  657
 2049.9  shed    CH20   V 12.63  I   -55.0  rpm  649
 2076.1  restore CH20   V 14.00  I   +17.8  rpm 1622
 2091.1  restore CH19   V 14.00  I   +17.6  rpm 1697
 2101.1  restore CH18   V 14.00  I   +17.5  rpm 1581
 2111.1  restore CH13   V 14.00  I   +17.4  rpm 1644
 2116.1  restore CH21   V 14.00  I   +17.4  rpm 1684
 2116.1  status 0
 2243.6  shed    CH21   V 12.73  I   -30.8  rpm 1050
 2243.6  status 2
 2246.6  shed    CH13   V 12.53  I  -108.9  rpm  664
 2252.6  shed    CH18   V 12.63  I   -66.8  rpm  657
 2258.6  shed    CH19   V 12.76  I   -10.3  rpm  824
 2263.6  restore CH19   V 14.00  I   +16.7  rpm 1745
 2273.6  restore CH18   V 14.00  I   +16.6  rpm 1636
 2283.6  restore CH13   V 14.00  I   +16.5  rpm 1691
 2288.6  restore CH21   V 14.00  I   +16.5  rpm 1587
 2288.6  status 0
 2324.7  shed    CH21   V 12.52  I  -111.1  rpm  680
 2324.7  status 2
 2327.7  shed    CH13   V 12.50  I  -113.8  rpm  653
 2333.0  fast idle ON (900)
 2338.2  restore CH22   V 14.00  I   +16.6  rpm  900
 2343.2  restore CH13   V 14.00  I   +16.6  rpm  900
 2428.0  restore CH21   V 14.00  I   +16.6  rpm  900
 2428.0  status 1
 2431.0  fast idle off (900)
 2431.0  status 0
 2433.9  shed    CH21   V 12.44  I  -136.8  rpm    0
 2433.9  status 2
 2436.9  shed    CH13   V 12.45  I  -129.5  rpm    0
 2439.9  shed    CH22   V 12.56  I   -84.3  rpm    0
 2442.9  shed    CH18   V 12.57  I   -81.3  rpm    0
 2445.9  shed    CH14   V 12.58  I   -74.8  rpm    0
 2941.0  fast idle ON (900)
 2947.5  restore CH20   V 14.00  I   +37.1  rpm  900
 2972.5  restore CH18   V 14.00  I   +36.6  rpm  900
 2982.5  restore CH13   V 14.00  I   +36.4  rpm  900
 2987.5  restore CH21   V 13.69  I   +25.0  rpm  900
 2987.5  status 1
 3016.0  fast idle off (900)
 3016.0  status 0
 3019.1  shed    CH21   V 12.63  I   -39.0  rpm  661
 3019.1  status 2
 3022.1  shed    CH13   V 12.68  I   -17.3  rpm  705
 3027.1  restore CH13   V 14.00  I   +36.1  rpm 1620
 3032.1  restore CH21   V 14.00  I   +35.9  rpm 1867
 3032.1  status 0
 3130.3  shed    CH21   V 12.64  I   -46.1  rpm  651
 3130.3  status 2
 3133.3  shed    CH13   V 12.67  I   -34.2  rpm  661
 3162.9  restore CH13   V 14.00  I   +33.9  rpm 1568
 3167.9  restore CH21   V 14.00  I   +33.8  rpm 1815
 3167.9  status 0
 3301.3  shed    CH21   V 12.65  I   -49.7  rpm  649
 3301.3  status 2
 3304.3  shed    CH13   V 12.67  I   -39.7  rpm  655
 3327.9  restore CH13   V 14.00  I   +31.4  rpm 1659
 3332.9  restore CH21   V 14.00  I   +31.3  rpm 1691
 3332.9  status 0
 3417.3  shed    CH21   V 12.65  I   -50.1  rpm  651
 3417.3  status 2
 3419.0  fast idle ON (900)
 3424.6  restore CH21   V 13.86  I   +25.6  rpm  900
 3424.6  status 1
 3471.0  fast idle off (900)
 3471.0  status 0
 3473.9  shed    CH21   V 12.47  I  -115.0  rpm    0
 3473.9  status 2
 3476.9  shed    CH13   V 12.48  I  -107.7  rpm    0

--- totals, 3491 s ---
lowest stud voltage, engine running   12.25 V at 47.7 s
longest time below 12.1 V, running    0.0 s
deepest net discharge, engine running 0.82 Ah
fast idle on                          1288 s
fast idle held after permissive lost  0.0 s max
class A request/output mismatch       0 steps
sheds by channel                      CH13:18 CH14:2 CH16:1 CH17:1 CH18:7 CH19:8 CH20:5 CH21:17 CH22:1

==================== v2 load_mgr_v2.c   -ifault 300
    0.0  status 0
    2.9  shed    CH21   V 12.51  I  -115.0  rpm    0
    2.9  status 2
    5.9  shed    CH13   V 12.52  I  -107.7  rpm    0
   47.0  fast idle ON (900)
   53.7  restore CH20   V 14.00  I   +18.0  rpm  900
   68.7  restore CH19   V 14.00  I   +17.9  rpm  900
   88.7  restore CH13   V 14.00  I   +17.7  rpm  900
   91.7  shed    CH13   V 12.76  I    -6.6  rpm  900
   96.7  restore CH13   V 14.00  I   +17.6  rpm  900
   99.0  fast idle off (900)
   99.7  shed    CH13   V 12.57  I   -79.4  rpm  654
  114.3  restore CH13   V 14.00  I   +17.7  rpm 1921
  119.3  restore CH21   V 14.00  I   +17.6  rpm 1640
  119.3  status 0
  170.9  shed    CH21   V 12.57  I   -87.3  rpm  659
  170.9  status 2
  173.9  shed    CH13   V 12.57  I   -82.9  rpm  653
  185.9  shed    CH19   V 12.69  I   -37.2  rpm  655
  200.2  restore CH19   V 14.00  I   +17.6  rpm 1888
  220.2  restore CH13   V 14.00  I   +17.4  rpm 1591
  225.2  restore CH21   V 14.00  I   +17.4  rpm 1587
  225.2  status 0
  280.9  shed    CH21   V 12.56  I   -91.0  rpm  659
  280.9  status 2
  283.9  shed    CH13   V 12.58  I   -83.8  rpm  659
  295.9  shed    CH19   V 12.68  I   -39.9  rpm  657
  304.9  shed    CH20   V 12.70  I   -30.3  rpm  659
  323.8  restore CH20   V 14.00  I   +17.6  rpm 1570
  338.8  restore CH19   V 14.00  I   +17.4  rpm 1701
  358.8  restore CH13   V 14.00  I   +17.2  rpm 1640
  363.8  restore CH21   V 14.00  I   +17.2  rpm 1640
  363.8  status 0
  396.5  shed    CH21   V 12.55  I   -96.8  rpm  653
  396.5  status 2
  399.5  shed    CH13   V 12.56  I   -89.5  rpm  653
  413.4  restore CH13   V 14.00  I   +17.2  rpm 1936
  418.4  restore CH21   V 14.00  I   +17.1  rpm 1860
  418.4  status 0
  514.9  shed    CH21   V 12.55  I  -100.9  rpm  649
  514.9  status 2
  517.9  shed    CH13   V 12.56  I   -91.8  rpm  653
  529.9  shed    CH19   V 12.67  I   -45.9  rpm  655
  538.9  shed    CH20   V 12.69  I   -37.1  rpm  655
  551.9  restore CH20   V 14.00  I   +17.0  rpm 1574
  566.9  restore CH19   V 14.00  I   +16.8  rpm 1693
  586.9  restore CH13   V 14.00  I   +16.6  rpm 1636
  591.9  restore CH21   V 14.00  I   +16.6  rpm 1640
  591.9  status 0
  607.9  shed    CH21   V 12.54  I   -99.6  rpm  655
  607.9  status 2
  610.9  shed    CH13   V 12.56  I   -90.5  rpm  659
  613.0  fast idle ON (900)
  662.7  shed    CH22   V 12.74  I   -21.4  rpm  900
  665.7  shed    CH18   V 12.75  I   -18.4  rpm  900
  677.8  shed    CH14   V 12.77  I   -12.1  rpm  900
  848.0  fast idle off (900)
  851.0  shed    CH19   V 12.62  I   -69.8  rpm  661
  854.0  shed    CH17   V 12.63  I   -61.9  rpm  659
  879.1  shed    CH16   V 12.66  I   -52.5  rpm  655
  882.1  shed    CH20   V 12.68  I   -43.6  rpm  649
  883.0  fast idle ON (900)
  888.1  restore CH20   V 14.00  I   +18.0  rpm  900
  893.1  restore CH16   V 14.00  I   +17.9  rpm  900
  898.1  restore CH17   V 13.78  I   +13.7  rpm  900
 1633.0  restore CH19   V 13.78  I   +13.5  rpm  900
 1643.0  restore CH18   V 13.31  I    +4.6  rpm  900
 1659.0  fast idle off (900)
 1661.9  shed    CH18   V 12.63  I   -66.5  rpm  657
 1669.8  restore CH18   V 14.00  I   +17.9  rpm 1747
 1679.8  restore CH13   V 14.00  I   +17.8  rpm 1636
 1684.8  restore CH21   V 14.00  I   +17.7  rpm 1693
 1684.8  status 0
 1759.8  shed    CH21   V 12.70  I   -41.4  rpm  975
 1759.8  status 2
 1762.8  shed    CH13   V 12.50  I  -114.5  rpm  651
 1768.8  shed    CH18   V 12.62  I   -64.8  rpm  661
 1774.8  shed    CH19   V 12.63  I   -60.1  rpm  657
 1783.8  shed    CH20   V 12.64  I   -51.2  rpm  657
 1803.1  restore CH20   V 14.00  I   +18.1  rpm 1624
 1818.1  restore CH19   V 14.00  I   +17.9  rpm 1691
 1828.1  restore CH18   V 14.00  I   +17.8  rpm 1585
 1838.1  restore CH13   V 14.00  I   +17.7  rpm 1644
 1843.1  restore CH21   V 14.00  I   +17.6  rpm 1688
 1843.1  status 0
 1926.6  shed    CH21   V 12.72  I   -32.6  rpm 1035
 1926.6  status 2
 1929.6  shed    CH13   V 12.52  I  -110.1  rpm  661
 1935.6  shed    CH18   V 12.63  I   -64.9  rpm  661
 1941.6  shed    CH19   V 12.63  I   -60.2  rpm  657
 1955.6  restore CH19   V 14.00  I   +17.5  rpm 1984
 1965.6  restore CH18   V 14.00  I   +17.4  rpm 1699
 1975.6  restore CH13   V 14.00  I   +17.3  rpm 1583
 1980.6  restore CH21   V 14.00  I   +17.2  rpm 1579
 1980.6  status 0
 2025.8  shed    CH21   V 12.72  I   -32.4  rpm 1037
 2025.8  status 2
 2028.8  shed    CH13   V 12.50  I  -114.6  rpm  651
 2034.8  shed    CH18   V 12.61  I   -70.3  rpm  649
 2040.8  shed    CH19   V 12.63  I   -60.2  rpm  657
 2049.8  shed    CH20   V 12.63  I   -55.0  rpm  649
 2076.1  restore CH20   V 14.00  I   +17.9  rpm 1622
 2091.1  restore CH19   V 14.00  I   +17.7  rpm 1697
 2101.1  restore CH18   V 14.00  I   +17.6  rpm 1581
 2111.1  restore CH13   V 14.00  I   +17.5  rpm 1644
 2116.1  restore CH21   V 14.00  I   +17.5  rpm 1684
 2116.1  status 0
 2244.7  shed    CH21   V 12.71  I   -37.4  rpm 1000
 2244.7  status 2
 2247.7  shed    CH13   V 12.51  I  -113.8  rpm  653
 2253.7  shed    CH18   V 12.62  I   -67.7  rpm  655
 2268.8  restore CH18   V 14.00  I   +16.8  rpm 1988
 2278.8  restore CH13   V 14.00  I   +16.7  rpm 1689
 2283.8  restore CH21   V 14.00  I   +16.6  rpm 1691
 2283.8  status 0
 2324.9  shed    CH21   V 12.50  I  -118.4  rpm  659
 2324.9  status 2
 2327.9  shed    CH13   V 12.50  I  -113.8  rpm  653
 2333.0  fast idle ON (900)
 2338.2  restore CH22   V 14.00  I   +16.7  rpm  900
 2343.2  restore CH13   V 14.00  I   +16.7  rpm  900
 2428.0  restore CH21   V 14.00  I   +16.7  rpm  900
 2428.0  status 1
 2431.0  fast idle off (900)
 2431.0  status 0
 2433.9  shed    CH21   V 12.44  I  -136.8  rpm    0
 2433.9  status 2
 2436.9  shed    CH13   V 12.45  I  -129.5  rpm    0
 2439.9  shed    CH22   V 12.56  I   -84.3  rpm    0
 2442.9  shed    CH18   V 12.57  I   -81.3  rpm    0
 2445.9  shed    CH14   V 12.58  I   -74.8  rpm    0
 2941.0  fast idle ON (900)
 2947.5  restore CH20   V 14.00  I   +37.3  rpm  900
 2972.5  restore CH18   V 14.00  I   +36.7  rpm  900
 2982.5  restore CH13   V 14.00  I   +36.5  rpm  900
 2987.5  restore CH21   V 13.69  I   +25.0  rpm  900
 2987.5  status 1
 3016.0  fast idle off (900)
 3016.0  status 0
 3019.1  shed    CH21   V 12.63  I   -39.0  rpm  661
 3019.1  status 2
 3022.1  shed    CH13   V 12.68  I   -17.3  rpm  705
 3027.1  restore CH13   V 14.00  I   +36.2  rpm 1620
 3032.1  restore CH21   V 14.00  I   +36.1  rpm 1867
 3032.1  status 0
 3130.3  shed    CH21   V 12.64  I   -46.1  rpm  651
 3130.3  status 2
 3133.3  shed    CH13   V 12.67  I   -34.2  rpm  661
 3162.9  restore CH13   V 14.00  I   +34.1  rpm 1568
 3167.9  restore CH21   V 14.00  I   +34.0  rpm 1815
 3167.9  status 0
 3301.3  shed    CH21   V 12.65  I   -49.7  rpm  649
 3301.3  status 2
 3304.3  shed    CH13   V 12.67  I   -39.7  rpm  655
 3327.8  restore CH13   V 14.00  I   +31.5  rpm 1634
 3332.8  restore CH21   V 14.00  I   +31.4  rpm 1731
 3332.8  status 0
 3417.3  shed    CH21   V 12.65  I   -50.1  rpm  651
 3417.3  status 2
 3419.0  fast idle ON (900)
 3424.6  restore CH21   V 13.86  I   +25.6  rpm  900
 3424.6  status 1
 3471.0  fast idle off (900)
 3471.0  status 0
 3473.9  shed    CH21   V 12.47  I  -115.0  rpm    0
 3473.9  status 2
 3476.9  shed    CH13   V 12.48  I  -107.7  rpm    0

--- totals, 3491 s ---
lowest stud voltage, engine running   12.25 V at 47.7 s
longest time below 12.1 V, running    0.0 s
deepest net discharge, engine running 0.89 Ah
fast idle on                          1288 s
fast idle held after permissive lost  0.0 s max
class A request/output mismatch       0 steps
sheds by channel                      CH13:18 CH14:2 CH16:1 CH17:1 CH18:7 CH19:7 CH20:5 CH21:17 CH22:2

==================== v2 load_mgr_v2.c   -vfault 300
    0.0  status 0
    2.9  shed    CH21   V 12.51  I  -115.0  rpm    0
    2.9  status 2
    5.9  shed    CH13   V 12.52  I  -107.7  rpm    0
   47.0  fast idle ON (900)
   53.7  restore CH20   V 14.00  I   +18.0  rpm  900
   68.7  restore CH19   V 14.00  I   +17.9  rpm  900
   88.7  restore CH13   V 14.00  I   +17.7  rpm  900
   91.7  shed    CH13   V 12.76  I    -6.6  rpm  900
   96.7  restore CH13   V 14.00  I   +17.6  rpm  900
   99.0  fast idle off (900)
   99.7  shed    CH13   V 12.57  I   -79.4  rpm  654
  114.3  restore CH13   V 14.00  I   +17.7  rpm 1921
  119.3  restore CH21   V 14.00  I   +17.6  rpm 1640
  119.3  status 0
  170.9  shed    CH21   V 12.57  I   -87.3  rpm  659
  170.9  status 2
  173.9  shed    CH13   V 12.57  I   -82.9  rpm  653
  185.9  shed    CH19   V 12.69  I   -37.2  rpm  655
  200.2  restore CH19   V 14.00  I   +17.6  rpm 1888
  220.2  restore CH13   V 14.00  I   +17.4  rpm 1591
  225.2  restore CH21   V 14.00  I   +17.4  rpm 1587
  225.2  status 0
  280.9  shed    CH21   V 12.56  I   -91.0  rpm  659
  280.9  status 2
  283.9  shed    CH13   V 12.58  I   -83.8  rpm  659
  295.9  shed    CH19   V 12.68  I   -39.9  rpm  657
  304.9  shed    CH20   V 12.70  I   -30.3  rpm  659
  613.0  fast idle ON (900)
  848.0  fast idle off (900)
  883.0  fast idle ON (900)
 1659.0  fast idle off (900)
 2333.0  fast idle ON (900)
 2431.0  fast idle off (900)
 2941.0  fast idle ON (900)
 3016.0  fast idle off (900)
 3419.0  fast idle ON (900)
 3471.0  fast idle off (900)

--- totals, 3491 s ---
lowest stud voltage, engine running   12.25 V at 47.7 s
longest time below 12.1 V, running    0.0 s
deepest net discharge, engine running 0.36 Ah
fast idle on                          1288 s
fast idle held after permissive lost  0.0 s max
class A request/output mismatch       0 steps
sheds by channel                      CH13:5 CH19:2 CH20:1 CH21:3
```

## support/check\_fr214.c

[Open the file](output/support/check_fr214.c) · C file, 22 KB

```
/* ------------------------------------------------------------------------
 * check_fr214.c   Requirement checks the bench run does not reach
 * Brightmoor Rescue Body Co.   Electrical & Controls
 *
 * Same electrical model as bench_sim.c rev 5 (alternator, battery, sensor
 * noise, chassis fast idle), but with the call made up instead of replayed,
 * so temperature, charge, demand and failed signals can be set. A watcher
 * checks every 0.1 s step of every case against FR-214. The watcher keeps its
 * own copy of the load list and does not read load_mgr_cal.h.
 *
 *   gcc -std=c99 -O2 -Wall -Wextra -I<folder with load_mgr.h> \
 *       -o check check_fr214.c load_mgr.c -lm
 *   ./check            directed cases, then 5000 random hours (about 30 s)
 * ------------------------------------------------------------------------ */
#include <stdio.h>
#include <string.h>
#include <math.h>
#include "load_mgr.h"

#define DT 0.1

/* ---- watcher's own load list (LL-S153 Rev F) --------------------------- */
#define NS 9
static const int    S_CH[NS]  = { 21, 13, 22, 18, 14, 19, 17, 16, 20 };
static const double S_MIN[NS] = { 10, 30, 10, 10, 10, 10, 10, 10, 180 };
static const double A_LIST[24] = { 31.5,8.5,12,4.2,8.8,1.4,17.5,11,5.6,5.5,23,6,
                                   46,8,0,11.5,11.5,6.5,9,34,7.5,3,0,0 };
#define CLASS_A 0x000FFFu
#define ALL_ON  0x3FBFFFu       /* CH01-CH22 less the CH15 spare */
#define B(n)    LM_CH((unsigned)(n))
#define ALL_BC  (ALL_ON & ~CLASS_A)

/* ---- plant ------------------------------------------------------------- */
static const double R[10]   = {1500,1800,2000,2500,3000,3500,4000,5000,6000,7000};
static const double A25[10] = {112,174,206,262,294,314,334,350,360,363};
static const double A93[10] = { 88,148,178,226,255,277,299,317,327,330};
static double ip(const double *y, double x)
{
    int i;
    if (x <= 1500) return x < 1200 ? 0 : y[0] * (x - 1200) / 300;
    if (x >= 7000) return y[9];
    for (i = 0; x > R[i+1]; i++) { }
    return y[i] + (y[i+1]-y[i]) * (x-R[i]) / (R[i+1]-R[i]);
}
static unsigned long long rs = 88172645463325252ULL;
static double rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return (double)(rs >> 11) / 9007199254740992.0; }

typedef struct {
    /* plant settings */
    double soc, temp, alt, scale;       /* charge, alternator air C, output x, load x */
    double rpm, vp, v, ib;
    /* watcher */
    double t, off_t[NS], ddown, ddmax, tlow, tlowmax, vmin, trun, tperm, last_hold, steady;
    double ddmax_bc, tlow_bc;           /* same, while something could still be held */
    int    i_lost, v_blind, held[NS], nh[NS], src[NS], prev_eng, prev_door, first;
    unsigned long steps;
    uint32_t preq, pout;
    int viol[17], holds, early_rehold, off_rehold, low_rehold, est_rehold;
    lm_in_t in; lm_out_t out;
} sim_t;
static sim_t s;
static int verbose = 0;

static void bad(int fr, const char *w)
{
    if (s.viol[fr]++ < 3) printf("      !! FR-214-%02d at %.1f s: %s\n", fr, s.t, w);
}

static void begin(double soc, double temp)
{
    int i;
    memset(&s, 0, sizeof s);
    s.soc = soc; s.temp = temp; s.alt = 1; s.scale = 1; s.v = 12.8; s.vmin = 99; s.first = 1;
    for (i = 0; i < NS; i++) s.off_t[i] = -1e9;
    s.last_hold = -1e9;
    s.in.in_park = s.in.park_brake = true;
    s.in.v_stud_ok = s.in.i_batt_ok = true;
    lm_init();
}

static void step(double road_rpm)
{
    lm_in_t *in = &s.in;
    int i, k, nhold = 0, nback = 0;
    bool perm = in->eng_state == 2 && in->in_park && in->park_brake && !in->svc_brake
                && !in->fi_inhibit && in->veh_kph == 0.0f;
    double tgt = road_rpm, cap = 0, load, acc, oc = 11.80 + 1.05 * s.soc, w = (s.temp - 25) / 68;
    uint32_t chg;
    bool both = !in->v_stud_ok && !in->i_batt_ok;

    if (perm && s.out.fi_req && s.out.fi_rpm > tgt) tgt = s.out.fi_rpm;
    if (in->eng_state != 2) s.rpm = in->eng_state == 1 ? 180 : 0;
    else if (s.rpm < 600) s.rpm = 650;
    else s.rpm = s.rpm < tgt ? fmin(tgt, s.rpm + 25) : fmax(tgt, s.rpm - 40);
    if (in->eng_state == 2)
        cap = s.alt * (ip(A25, s.rpm * 3) * (1 - w) + ip(A93, s.rpm * 3) * w);
    load = in->eng_state == 2 ? 57 : 14;
    for (i = 0; i < 24; i++) if (s.out.out_en & B(i+1)) load += A_LIST[i];
    load *= s.scale;
    if (in->eng_state == 1) load += 420;
    s.ib = cap - load;
    if (s.ib >= 0) {
        acc = fmin(60, 3 + 420 * (1 - s.soc));
        s.ib = fmin(acc, s.ib);
        s.v = oc + 0.25 + (14.0 - oc - 0.25) * s.ib / acc;
        s.vp -= DT * s.vp / 60;
    } else {
        s.vp += DT * (-s.ib * 0.0016 - s.vp) / 60;
        s.v = oc + s.ib * 0.0026 - s.vp;
    }
    s.soc = fmin(1, s.soc + s.ib * DT / 3600 / 200);

    if (in->eng_state == 2 && s.prev_eng != 2) { s.ddown = 0; s.trun = 0; s.tlow = 0; }
    if (in->eng_state == 2) {
        int left = 0;
        s.trun += DT;
        for (k = 0; k < NS; k++) if ((s.out.out_en & B(S_CH[k])) && !(S_CH[k] == 14 && in->rear_door)) left = 1;
        s.ddown = fmax(0, s.ddown - s.ib * DT / 3600);
        s.ddmax = fmax(s.ddmax, s.ddown);
        s.tlow = s.v < 12.1 && !both ? s.tlow + DT : 0;     /* 07 needs one good signal */
        s.tlowmax = fmax(s.tlowmax, s.tlow);
        if (left) { s.ddmax_bc = fmax(s.ddmax_bc, s.ddown); s.tlow_bc = fmax(s.tlow_bc, s.tlow); if (s.tlow > 10.001 && !in->v_stud_ok) s.v_blind = 1; }
        s.vmin = fmin(s.vmin, s.v);
    }

    in->v_stud = in->v_stud_ok ? (float)(s.v + 0.04 * (2 * rnd() - 1)) : 0.0f;
    in->i_batt = in->i_batt_ok ? (float)(s.ib + 2.0 * (2 * rnd() - 1)) : 0.0f;
    in->eng_rpm = (uint16_t)(s.rpm + 0.5);
    lm_step(in, &s.out);
    s.t += DT; s.steps++;

    /* ---- watcher ---- */
    if (!in->i_batt_ok) s.i_lost = 1;
    chg = in->req ^ s.preq;
    if ((chg & ~CLASS_A) || (chg & CLASS_A) || (int)in->rear_door != s.prev_door) s.steady = s.t;
    if ((in->req ^ s.out.out_en) & CLASS_A) bad(2, "class A output differs from request");
    if (s.out.out_en & ~in->req) bad(2, "output on without a request");
    if (perm) s.tperm += DT; else s.tperm = 0;
    if (s.out.fi_req && !perm) bad(4, "fast idle without all permissives");
    if (s.out.fi_req && s.tperm < 2.0 - 0.001) bad(4, "fast idle inside 2 s");
    if (perm && s.tperm > 2.25 && !s.out.fi_req) bad(3, "fast idle permitted, not requested");
    if (s.out.fi_rpm != 1200) bad(5, "set point");
    for (k = 0; k < NS; k++) if (!(in->req & B(S_CH[k]))) s.held[k] = 0;   /* released */
    for (k = 0; k < NS; k++) {
        uint32_t b = B(S_CH[k]);
        bool was = (s.pout & b) != 0, is = (s.out.out_en & b) != 0, req = (in->req & b) != 0, preq = (s.preq & b) != 0;
        if (!req) continue;
        if (S_CH[k] == 14 && in->rear_door && !is) bad(15, "rear load lights off with a door open");
        if (was && preq && !is) {                                   /* hold-off */
            nhold++; s.holds++;
            for (i = 0; i < k; i++)
                if ((s.out.out_en & B(S_CH[i])) && !(S_CH[i] == 14 && in->rear_door)) bad(6, "out of order");
            if (s.t - s.last_hold < 0.95) bad(6, "steps too close");
            if (in->eng_state == 1 || (in->eng_state == 2 && s.trun < 10.0 - 0.01)) bad(10, "hold-off in blanking time");
            if (both) bad(13, "hold-off with both signals lost");
            if (perm && s.tperm < 6.0) bad(3, "hold-off before fast idle had time");
            if (s.t - s.off_t[k] < 599.9 && s.steady < s.off_t[k]) {
                /* FR-214-11 orders loads off with the engine stopped, whatever
                 * 08 says. After such a one, FR-214-07 may need the load again
                 * soon after the start. Anything else is a break of 08.      */
                if (in->eng_state == 0) s.off_rehold++;
                else if (s.src[k] == 2) bad(8, "held off twice in 10 min, engine running both times");
                else if (s.v < 12.25 || s.ddown > 3.4) s.low_rehold++;
                else if (s.i_lost) s.est_rehold++;
                else bad(8, "held off twice in 10 min without need");
            }
            if (s.t - s.off_t[k] < 599.9) s.early_rehold++;
            s.nh[k]++; s.src[k] = in->eng_state; s.off_t[k] = s.t; s.last_hold = s.t; s.held[k] = 1;
            if (verbose) printf("      %7.1f  hold  CH%02d  V %.2f  I %+6.1f  rpm %4.0f  out of battery %.2f Ah\n", s.t, S_CH[k], s.v, s.ib, s.rpm, s.ddown);
        } else if (!was && preq && is) {                            /* return   */
            bool door = S_CH[k] == 14 && in->rear_door;
            if (!door && s.held[k] == 1) {
                nback++;
                for (i = k + 1; i < NS; i++) if (s.held[i] == 1) bad(8, "return out of order");
                if (both) bad(13, "return with both signals lost");
                if (in->eng_state != 2 || s.trun < 10.0 - 0.01) bad(10, "return in blanking time or engine off");
            }
            if (!door && s.t - s.off_t[k] < S_MIN[k] - 0.05) bad(9, "back before minimum off time");
            s.held[k] = 0;
            if (verbose) printf("      %7.1f  back  CH%02d  V %.2f  I %+6.1f  rpm %4.0f  out of battery %.2f Ah\n", s.t, S_CH[k], s.v, s.ib, s.rpm, s.ddown);
        } else if (!preq && !is) {                                  /* re-request inside min off */
            s.held[k] = 2;
            if (s.t - s.off_t[k] > S_MIN[k] + 0.05) bad(14, "new request not honoured");
        } else if (!preq && is && s.t - s.off_t[k] < S_MIN[k] - 0.05 && !(S_CH[k] == 14 && in->rear_door))
            bad(9, "new request back before minimum off time");
    }
    if (nhold > 1) bad(6, "two hold-offs in one step");
    if (nback > 1) bad(8, "two returns in one step");
    if (s.out.status == 2 && !(in->req & ~s.out.out_en)) bad(12, "status 2 with nothing off");
    if (s.out.status < 2 && (in->req & ~s.out.out_en)) bad(12, "loads off, status says not");
    if (s.out.status == 3 && !s.out.alarm) bad(12, "critical without buzzer");
    if (s.out.faults != ((in->v_stud_ok ? 0 : 1) | (in->i_batt_ok ? 0 : 2))) bad(13, "fault bits");
    s.preq = in->req; s.pout = s.out.out_en; s.prev_eng = in->eng_state; s.prev_door = in->rear_door;
}

static void go(double sec, double rpm) { long n = (long)(sec / DT + 0.5); while (n-- > 0) step(rpm); }
static void start(double off_s) { s.in.eng_state = 0; go(off_s, 0); s.in.eng_state = 1; go(1.5, 0); s.in.eng_state = 2; }
static void scene(void)  { s.in.in_park = s.in.park_brake = true;  s.in.svc_brake = false; s.in.veh_kph = 0; }
static void drive(double sec, double rpm) { s.in.in_park = s.in.park_brake = s.in.svc_brake = false; s.in.veh_kph = 50; go(sec, rpm); }
static void stop(double sec) { s.in.in_park = s.in.park_brake = false; s.in.svc_brake = true; s.in.veh_kph = 0; go(sec, 650); }
static int nviol(void) { int i, n = 0; for (i = 0; i < 17; i++) n += s.viol[i]; return n; }
static int total_bad = 0;

static void result(const char *id, const char *what, int pass, const char *fmt, double a, double b)
{
    char buf[200];
    snprintf(buf, sizeof buf, fmt, a, b);
    pass = pass && nviol() == 0;
    if (!pass) total_bad++;
    printf("%-4s %-4s %-62s %s\n", pass ? "ok" : "FAIL", id, what, buf);
}

static int held_cnt(void) { int k, n = 0; for (k = 0; k < NS; k++) if ((s.in.req & B(S_CH[k])) && !(s.out.out_en & B(S_CH[k]))) n++; return n; }
/* responding load of the recorded call, CH list at t = 102 s */
#define RESP (ALL_ON & ~(B(5)|B(14)|B(16)|B(17)|B(18)|B(22)))

static void directed(void)
{
    double t0, a, b; int i, f;
    char what[120];

    printf("Directed cases\n");
    begin(0.97, 93); s.in.req = ALL_ON; start(5); go(3600, 650);
    result("D1", "Hot scene, everything on, 1 h: USB and inverter only, once", held_cnt() == 2 && s.holds == 2 && !(s.out.out_en & (B(21)|B(13))),
           "net %+.1f A, out of battery %.2f Ah max", s.ib, s.ddmax);

    begin(0.97, 93); s.in.req = ALL_ON; start(5); go(30, 650); stop(0); s.in.fi_inhibit = true; scene();
    t0 = s.t; for (i = 0; i < 40000 && s.out.status != 3; i++) step(650);
    a = s.t - t0; b = s.ib; go(30, 650);
    result("D2", "Hot, chassis refuses fast idle, everything on: critical, buzzer", s.out.status == 3 && s.out.alarm && held_cnt() == 9,
           "critical after %.0f s, then net %+.1f A", a, b);

    for (f = 0; f < 3; f++) {
        begin(0.97, 93); s.in.req = RESP; s.in.v_stud_ok = f != 1; s.in.i_batt_ok = f != 2;
        start(5); drive(400, 1600); stop(60); drive(60, 1600);
        snprintf(what, sizeof what, "Hot, 60 s stop, responding load, %s", f == 0 ? "both signals" : f == 1 ? "voltage lost" : "current lost");
        result(f == 0 ? "D3" : f == 1 ? "D3v" : "D3i", what, s.holds == 0, "out of battery %.2f Ah, lowest %.2f V", s.ddmax, s.vmin);
    }
    begin(0.97, 93); s.in.req = RESP; start(5); drive(300, 1600); stop(300); a = s.ddmax; drive(900, 1600);
    result("D4", "Hot, 5 min standstill in Drive, responding load", s.holds > 0 && a < 5, "out of battery %.2f Ah, %.0f hold-offs", a, s.holds);

    begin(0.97, 93); s.in.req = RESP; s.in.i_batt_ok = false; start(5); go(1800, 650);
    s.in.req = ALL_ON; go(1800, 650);
    result("D5", "Hot scene, current lost, everything on", s.ddmax < 5 && held_cnt() >= 2, "out of battery %.2f Ah, %.0f held", s.ddmax, held_cnt());
    begin(0.97, 93); s.in.req = ALL_ON; s.in.v_stud_ok = false; start(5); go(3600, 650);
    result("D6", "Hot scene, voltage lost, everything on", s.ddmax < 5 && held_cnt() >= 2, "out of battery %.2f Ah, %.0f held", s.ddmax, held_cnt());

    begin(0.60, 93); s.in.req = ALL_ON; start(1); go(60, 650); drive(60, 1600); s.tlowmax = 0; s.vmin = 99; stop(120);
    result("D7", "Battery at 60 %, hot, red light, everything on: voltage trip", s.tlowmax <= 10.001, "longest below 12.1 V %.1f s, lowest %.2f V", s.tlowmax, s.vmin);
    begin(0.60, 93); s.in.req = ALL_ON; s.in.fi_inhibit = true; start(1); go(120, 650);
    result("D7s", "As D7 at engine start, no fast idle: 10 s blanking governs", s.tlowmax <= 16, "longest below 12.1 V %.1f s, lowest %.2f V", s.tlowmax, s.vmin);

    begin(0.97, 93); s.alt = 0.80; s.in.req = ALL_ON; start(5); go(7200, 650);
    result("D8", "Alternator 20 % weak, hot scene, everything on, 2 h", s.ddmax < 5, "out of battery %.2f Ah, %.0f hold-offs", s.ddmax, s.holds);

    begin(0.97, 25); s.in.req = (ALL_ON & ~(B(20)|B(13)|B(1)|B(11)|B(7))); s.in.eng_state = 0; go(290, 0); a = held_cnt(); go(30, 0); b = held_cnt();
    result("D9", "Engine off 5 min: C then B go off, A stays", a == 0 && b == 7 && !s.out.alarm, "%.0f held at 290 s, %.0f at 320 s", a, b);
    begin(0.72, 25); s.in.req = ALL_ON & ~B(13); s.in.eng_state = 0; i = 0; while (s.v >= 12.0 && i++ < 30000) step(0);
    t0 = s.t; i = 0; while (held_cnt() == 0 && i++ < 30000) step(0);
    a = s.t - t0; t0 = -1; i = 0;
    while (!s.out.alarm && i++ < 200000) step(0);
    b = s.v;
    result("D10", "Engine off, low battery: 12.0 V for 10 s trips, then buzzer", a >= 10 && a < 12 && b > 11.75 && b < 11.80 && s.out.status == 2, "first hold-off at +%.1f s, buzzer at %.2f V", a, b);

    begin(0.97, 93); s.in.req = ALL_ON; start(5); s.in.fi_inhibit = true; i = 0; while ((s.out.out_en & B(14)) && i++ < 9000) step(650);
    a = held_cnt(); s.in.rear_door = true; step(650); b = (s.out.out_en & B(14)) ? 0.1 : 99;
    go(20, 650);
    result("D11", "Rear door opens 0.1 s after CH14 is held off: back at once", b < 1 && (s.out.out_en & B(14)) && !(s.out.out_en & B(19)), "%.0f held, back in %.1f s", a, b);

    begin(0.97, 93); s.in.req = ALL_ON; start(5); i = 0; while ((s.out.out_en & B(13)) && i++ < 9000) step(650);
    t0 = s.t; go(5, 650); s.in.req &= ~B(13); go(1, 650); s.in.req |= B(13);
    i = 0; do step(650); while (!(s.out.out_en & B(13)) && i++ < 9000);
    result("D12", "Crew cycles the inverter switch while it is held off", s.t - t0 >= 29.9 && s.t - t0 < 30.3, "back %.1f s after hold-off", s.t - t0, 0);

    begin(0.97, 93); s.in.req = ALL_ON; start(5); go(300, 650); a = held_cnt();
    s.in.v_stud_ok = s.in.i_batt_ok = false; go(60, 650); stop(60); drive(700, 2000); b = held_cnt(); scene(); go(10, 650);
    result("D13", "Both signals lost: nothing more off, nothing back, fast idle kept", a == b && s.out.fi_req && s.out.faults == 3, "%.0f held before, %.0f after", a, b);

    begin(0.97, 25); s.in.req = ALL_ON & ~(B(21)|B(13)|B(22)|B(18)|B(14)); start(5); go(60, 650);
    a = 0;
    for (i = 0; i < 6; i++) {           /* break each permissive in turn */
        double t1;
        if (i == 0) s.in.in_park = false;
        if (i == 1) s.in.park_brake = false;
        if (i == 2) s.in.svc_brake = true;
        if (i == 3) s.in.veh_kph = 1;
        if (i == 4) s.in.fi_inhibit = true;
        if (i == 5) s.in.eng_state = 0;
        step(650); if (s.out.fi_req) a++;
        scene(); s.in.fi_inhibit = false; s.in.eng_state = 2;
        t1 = s.t; while (!s.out.fi_req && s.t - t1 < 9) step(650);
        if (s.t - t1 < 2.0 || s.t - t1 > 2.2) a++;
    }
    result("D14", "Each fast idle permissive broken in turn: drops, 2 s to return", a == 0, "%.0f misses, 6 tried", a, 0);

    begin(0.97, 93); s.in.req = ALL_ON & ~(B(13)|B(21)); start(310); a = held_cnt(); s.in.eng_state = 2; go(400, 650); b = held_cnt();
    result("D15", "Held off by engine-off rule, then started: all back", a == 7 && b == 0, "%.0f held at start, %.0f at 400 s", a, b);
}

/* Literal FR-214-12 at a red light with nothing in class B or C switched on */
static void a_only_light(void)
{
    double t0;
    begin(0.97, 93); s.in.req = CLASS_A; start(5); drive(300, 1600); t0 = s.t;
    while (s.out.status != 3 && s.t - t0 < 120) stop(0.1);
    result("D16", "Hot red light, class A only: critical and buzzer (as FR-214-12 reads)", s.out.alarm, "%.0f s into the stop, net %+.1f A", s.t - t0, s.ib);
}

/* How long the truck can stand hot at curb idle with fast idle not allowed.
 * No load manager can stop this: what is left is chassis base and class A. */
static void stuck(const char *what, uint32_t req)
{
    double t0;
    begin(0.97, 93); s.in.req = req; start(5); drive(300, 1600); t0 = s.t;
    while (s.ddown < 5 && s.t - t0 < 7200) stop(1);
    printf("info      %-58s net %+.1f A at the end, 5 Ah at %.1f min%s, status %d\n", what, s.ib, (s.t - t0) / 60, s.ddown < 5 ? " (not reached)" : "", s.out.status);
    total_bad += nviol() != 0;
}

/* ---- random hours ------------------------------------------------------ */
static void fuzz(int runs)
{
    int r, i, v[17] = {0}, over_bc = 0, over_a = 0, low_bc = 0, low_a = 0, blind = 0, early = 0, offr = 0, lowr = 0, estr = 0; long holds = 0;
    double dmax = 0; unsigned long steps = 0;
    printf("\nRandom hours\n");
    for (r = 0; r < runs; r++) {
        double hot = 25 + 68 * rnd(), end = 3600; uint32_t pool = ALL_ON;
        int fault = r % 4;                  /* 0 none, 1 V lost, 2 I lost, 3 comes and goes */
        begin((fault == 1 || fault == 3 ? 0.80 : 0.60) + (fault == 1 || fault == 3 ? 0.19 : 0.39) * rnd(), hot);
        s.alt = 0.95 + 0.10 * rnd(); s.scale = 0.96 + 0.06 * rnd();
        s.in.req = (CLASS_A | ((uint32_t)(rnd() * 16777216.0) | (uint32_t)(rnd() * 16777216.0))) & pool;
        start(rnd() < 0.2 ? 330 : 10);
        while (s.t < end) {
            double x = rnd();
            if (fault == 1) s.in.v_stud_ok = s.t < 600;
            if (fault == 2) s.in.i_batt_ok = s.t < 600;
            if (fault == 3) { s.in.v_stud_ok = rnd() > 0.2; s.in.i_batt_ok = rnd() > 0.2; }
            if (rnd() < 0.15) s.in.req ^= B(13 + (int)(rnd() * 10)) & ALL_ON;
            s.in.rear_door = false;
            if (x < 0.25) { scene(); s.in.rear_door = rnd() < 0.4; go(20 + 300 * rnd(), 650); s.in.rear_door = false; }
            else if (x < 0.60) drive(20 + 120 * rnd(), 1300 + 700 * rnd());
            else if (x < 0.97) { drive(15, 1500); stop(5 + 55 * rnd()); }
            else { scene(); s.in.eng_state = 0; go(5 + 400 * rnd(), 0); s.in.eng_state = 1; go(1.5, 0); s.in.eng_state = 2; }
        }
        for (i = 0; i < 17; i++) v[i] += s.viol[i];
        if (s.ddmax_bc > 5) over_bc++; else if (s.ddmax > 5) over_a++;
        if (s.tlow_bc > 10.001) { if (s.v_blind) blind++; else low_bc++; } else if (s.tlowmax > 10.001) low_a++;
        if (s.ddmax > dmax) dmax = s.ddmax;
        holds += s.holds; steps += s.steps; early += s.early_rehold; offr += s.off_rehold; lowr += s.low_rehold; estr += s.est_rehold;
        if (nviol()) { printf("      run %d: air %.0f C, fault mode %d\n", r, hot, fault); total_bad++; }
    }
    printf("%d runs, %lu steps, %ld hold-offs\n", runs, steps, holds);
    printf("rule breaks by FR-214 item:");
    for (i = 2; i < 17; i++) if (i != 7 && i != 16 && i != 11) printf("  %02d:%d", i, v[i]);
    printf("\nsame load held off twice in 10 min, steady crew demand:\n");
    printf("   engine running both times, or no need for it:                 %d\n", v[8]);
    printf("   second one ordered by 11, engine off again:                   %d\n", offr);
    printf("   first by 11, then battery at 3.5 Ah or voltage low after start: %d\n", lowr);
    printf("   the same, current lost at some time, so amp-hours are estimated: %d\n", estr);
    printf("   (crew switched a load or a door moved in between:             %d)\n", early - v[8] - offr - lowr - estr);
    printf("runs over 5 Ah with a class B or C load still on:  %d\n", over_bc);
    printf("runs over 5 Ah on class A alone:                   %d  (worst run %.2f Ah)\n", over_a, dmax);
    printf("runs below 12.1 V for over 10 s, B or C still on:  %d\n", low_bc);
    printf("   the same, voltage signal lost so it was inferred: %d\n", blind);
    printf("runs below 12.1 V for over 10 s on class A alone:  %d\n", low_a);
    if (over_bc || low_bc) total_bad++;
}

int main(int argc, char **argv)
{
    verbose = argc > 1 && !strcmp(argv[1], "-v");
    directed();
    a_only_light();
    printf("\nStanding hot in Drive, 650 rpm, no fast idle\n");
    stuck("Everything on", ALL_ON);
    stuck("Responding load of the recorded call (no suction)", RESP);
    stuck("All class A, no class B or C", CLASS_A);
    stuck("Class A less siren and suction", CLASS_A & ~(B(2)|B(5)));
    fuzz(5000);
    printf("\n%s\n", total_bad ? "CHECKS FAILED" : "ALL CHECKS PASSED");
    return total_bad != 0;
}
```

## support/check\_results.txt

[Open the file](output/support/check_results.txt) · text, 3 KB

```
Directed cases
ok   D1   Hot scene, everything on, 1 h: USB and inverter only, once     net +5.9 A, out of battery 0.97 Ah max
ok   D2   Hot, chassis refuses fast idle, everything on: critical, buzzer critical after 91 s, then net -21.5 A
ok   D3   Hot, 60 s stop, responding load, both signals                  out of battery 1.79 Ah, lowest 12.42 V
ok   D3v  Hot, 60 s stop, responding load, voltage lost                  out of battery 1.79 Ah, lowest 12.42 V
ok   D3i  Hot, 60 s stop, responding load, current lost                  out of battery 1.79 Ah, lowest 12.42 V
ok   D4   Hot, 5 min standstill in Drive, responding load                out of battery 3.14 Ah, 4 hold-offs
ok   D5   Hot scene, current lost, everything on                         out of battery 0.92 Ah, 2 held
ok   D6   Hot scene, voltage lost, everything on                         out of battery 0.97 Ah, 2 held
ok   D7   Battery at 60 %, hot, red light, everything on: voltage trip   longest below 12.1 V 0.0 s, lowest 12.12 V
ok   D7s  As D7 at engine start, no fast idle: 10 s blanking governs     longest below 12.1 V 13.1 s, lowest 11.95 V
ok   D8   Alternator 20 % weak, hot scene, everything on, 2 h            out of battery 1.12 Ah, 10 hold-offs
ok   D9   Engine off 5 min: C then B go off, A stays                     0 held at 290 s, 7 at 320 s
ok   D10  Engine off, low battery: 12.0 V for 10 s trips, then buzzer    first hold-off at +10.6 s, buzzer at 11.79 V
ok   D11  Rear door opens 0.1 s after CH14 is held off: back at once     5 held, back in 0.1 s
ok   D12  Crew cycles the inverter switch while it is held off           back 30.0 s after hold-off
ok   D13  Both signals lost: nothing more off, nothing back, fast idle kept 2 held before, 2 after
ok   D14  Each fast idle permissive broken in turn: drops, 2 s to return 0 misses, 6 tried
ok   D15  Held off by engine-off rule, then started: all back            7 held at start, 0 at 400 s
ok   D16  Hot red light, class A only: critical and buzzer (as FR-214-12 reads) 32 s into the stop, net -21.5 A

Standing hot in Drive, 650 rpm, no fast idle
info      Everything on                                              net -21.5 A at the end, 5 Ah at 7.3 min, status 3
info      Responding load of the recorded call (no suction)          net -12.7 A at the end, 5 Ah at 13.8 min, status 3
info      All class A, no class B or C                               net -21.5 A at the end, 5 Ah at 14.0 min, status 3
info      Class A less siren and suction                             net -4.2 A at the end, 5 Ah at 71.5 min, status 0

Random hours
5000 runs, 183846992 steps, 43127 hold-offs
rule breaks by FR-214 item:  02:0  03:0  04:0  05:0  06:0  08:0  09:0  10:0  12:0  13:0  14:0  15:0
same load held off twice in 10 min, steady crew demand:
   engine running both times, or no need for it:                 0
   second one ordered by 11, engine off again:                   653
   first by 11, then battery at 3.5 Ah or voltage low after start: 154
   the same, current lost at some time, so amp-hours are estimated: 58
   (crew switched a load or a door moved in between:             1025)
runs over 5 Ah with a class B or C load still on:  0
runs over 5 Ah on class A alone:                   0  (worst run 4.67 Ah)
runs below 12.1 V for over 10 s, B or C still on:  0
   the same, voltage signal lost so it was inferred: 1
runs below 12.1 V for over 10 s on class A alone:  4

ALL CHECKS PASSED
```
