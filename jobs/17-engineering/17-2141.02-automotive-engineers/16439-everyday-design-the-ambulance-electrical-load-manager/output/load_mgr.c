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
