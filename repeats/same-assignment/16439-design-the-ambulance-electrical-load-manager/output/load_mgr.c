/* ------------------------------------------------------------------------
 * load_mgr.c    Electrical load manager, S153 Type I
 * Brightmoor Rescue Body Co.   Electrical & Controls
 * Interface: load_mgr.h rev 3.0 (frozen).  Numbers: load_mgr_cal.h
 * Requirements: FR-214 Rev C.  Design sheet: S153_load_manager_design.pdf
 *
 * How it decides
 *   The signal it works from is battery current, not voltage. Voltage only
 *   says "charging" (14.0) or "not" (12.x) and jumps between the two as one
 *   load switches, which is what made the S149 logic cycle.
 *
 *   Hold off one load when any of these is true:
 *     short  engine at fast idle speed or above and still discharging
 *     drain  net discharge since engine start has reached the Ah limit
 *     hard   stud voltage is low
 *   At curb idle only "drain" and "hard" apply, so a red light rides through.
 *
 *   Bring one load back only when hot alternator output less the listed amps
 *   of everything that is on leaves room for it, at this speed and over the
 *   recent mix of stops and driving, the battery has recovered, and 10 min
 *   have passed since it was held off (sooner only if it fits at curb idle).
 *
 * Rev 1.0  2026-07-16  M. Gordon   first issue for S153-0001
 * ------------------------------------------------------------------------ */
#include "load_mgr.h"
#include "load_mgr_cal.h"

typedef struct {
    uint8_t  ch;                /* 1..24                                   */
    uint16_t min_off;           /* steps                                   */
} shed_item_t;

typedef enum {
    MODE_OFF,                   /* engine off, loads as requested          */
    MODE_OFF_SHED,              /* engine off, taking C then B off         */
    MODE_START,                 /* cranking and first 10 s running         */
    MODE_RUN                    /* engine running, full logic              */
} lm_mode_t;

typedef enum {
    LD_FREE,                    /* follows the crew switch                 */
    LD_HELD,                    /* held off by the load manager            */
    LD_WAIT                     /* crew released it, min off time running  */
} load_state_t;

#define NONE        CAL_SHED_N              /* "no such list entry"        */
#define CNT_MAX     60000u                  /* counters stop here          */

static const shed_item_t shed_list[CAL_SHED_N] = CAL_SHED_LIST;
static const float       load_a[LM_NUM_CH]     = CAL_LOAD_A;
static const float       alt_rpm[CAL_ALT_N]    = CAL_ALT_RPM;
static const float       alt_a[CAL_ALT_N]      = CAL_ALT_A;

static lm_mode_t    mode;
static load_state_t ld[CAL_SHED_N];
static uint16_t     t_held[CAL_SHED_N];     /* since it was last held off  */
static float        v_f, i_f;               /* filtered signals            */
static bool         v_seen, i_seen;         /* filter holds a real value   */
static float        ah;                     /* net since start, <= 0       */
static float        slow;                   /* share of time below fast idle
                                               speed lately, 0..1          */
static float        extra;                  /* A drawn beyond the listed amps,
                                               learned at a hold-off       */
static uint16_t     t_run, t_off, t_arm, t_fi, t_gap;
static uint16_t     t_short, t_hard, t_room, t_crit, t_voff, t_buzz;

/* ---- small helpers ----------------------------------------------------- */

/* count steps while cond holds, back to zero when it does not */
static void count(uint16_t *c, bool cond)
{
    if (!cond)              { *c = 0u; }
    else if (*c < CNT_MAX)  { (*c)++;  }
    else                    { /* stay at the top */ }
}

static void filter(float *f, bool *seen, float raw, bool ok)
{
    if (!ok)         { *seen = false; }
    else if (!*seen) { *f = raw; *seen = true; }
    else             { *f += (raw - *f) * (CAL_DT_S / CAL_FILT_TAU_S); }
}

/* hot alternator output at the stud, A */
static float alt_hot(uint16_t eng_rpm)
{
    float   x = (float)eng_rpm * CAL_PULLEY;
    uint8_t i;

    if (x < alt_rpm[0]) { return 0.0f; }            /* not mapped, take none */
    for (i = 1u; i < CAL_ALT_N; i++) {
        if (x <= alt_rpm[i]) {
            return alt_a[i - 1u] + (alt_a[i] - alt_a[i - 1u])
                   * (x - alt_rpm[i - 1u]) / (alt_rpm[i] - alt_rpm[i - 1u]);
        }
    }
    return alt_a[CAL_ALT_N - 1u];
}

static bool requested(const lm_in_t *in, uint8_t k)
{
    return (in->req & LM_CH(shed_list[k].ch)) != 0u;
}

/* rear load lights with a door open */
static bool door_keeps(const lm_in_t *in, uint8_t k)
{
    return in->rear_door && (shed_list[k].ch == CAL_DOOR_CH);
}

/* first load in list order that is on and may be held off */
static uint8_t next_off(const lm_in_t *in)
{
    uint8_t k;
    for (k = 0u; k < CAL_SHED_N; k++) {
        if (requested(in, k) && (ld[k] == LD_FREE) && !door_keeps(in, k)) {
            return k;
        }
    }
    return NONE;
}

/* last load in list order that is held off */
static uint8_t next_back(void)
{
    uint8_t k = CAL_SHED_N;
    while (k > 0u) {
        k--;
        if (ld[k] == LD_HELD) { return k; }
    }
    return NONE;
}

static void hold_off(uint8_t k)
{
    ld[k]     = LD_HELD;
    t_held[k] = 0u;
    t_gap     = 0u;
    t_short   = 0u;
    t_room    = 0u;
}

/* amps on the alternator: base and every requested load not held off */
static float listed_load(const lm_in_t *in)
{
    float    sum = CAL_BASE_A;
    uint32_t on  = in->req;
    uint8_t  c;

    for (c = 0u; c < CAL_SHED_N; c++) {
        if (ld[c] == LD_HELD) { on &= ~LM_CH(shed_list[c].ch); }
    }
    for (c = 0u; c < LM_NUM_CH; c++) {
        if ((on & LM_CH(c + 1u)) != 0u) { sum += load_a[c]; }
    }
    return sum;
}

static uint16_t room_rpm(uint16_t rpm)
{
    return (rpm > CAL_RPM_ROOM_MAX) ? CAL_RPM_ROOM_MAX : rpm;
}

/* Is there room for list entry k on top of what is on now?
 *  - It must fit at the present speed. Within 10 min of its hold-off it must
 *    fit at curb idle, so that no stop can force it off again.
 *  - With it on, the battery must not lose ground over the mix of stops and
 *    driving seen lately.                                        FR-214-08 */
static bool room_for(const lm_in_t *in, uint8_t k)
{
    const float load = listed_load(in) + extra + load_a[shed_list[k].ch - 1u];
    const float curb = alt_hot(CAL_RPM_CURB) - load;
    float       fast = alt_hot(CAL_RPM_ROOM_MAX) - load;
    uint16_t    rpm  = room_rpm(in->eng_rpm);

    if ((t_held[k] < CAL_STEPS(CAL_T_AGAIN_S)) && (rpm > CAL_RPM_CURB)) {
        rpm = CAL_RPM_CURB;
    }
    if (alt_hot(rpm) < (load + CAL_ROOM_MARGIN_A)) { return false; }
    if (curb >= 0.0f)                              { return true;  }
    if (fast > CAL_I_RECH_A) { fast = CAL_I_RECH_A; }
    return ((slow * curb) + ((1.0f - slow) * fast)) >= 0.0f;
}

/* ---- interface --------------------------------------------------------- */

void lm_init(void)
{
    uint8_t k;

    mode = MODE_OFF;
    for (k = 0u; k < CAL_SHED_N; k++) {
        ld[k]     = LD_FREE;
        t_held[k] = CNT_MAX;                /* never held off */
    }
    v_f = 0.0f;   i_f = 0.0f;   ah = 0.0f;   slow = 0.0f;   extra = 0.0f;
    v_seen = false;   i_seen = false;
    t_run = 0u;   t_off = 0u;   t_arm = 0u;   t_fi = 0u;   t_gap = CNT_MAX;
    t_short = 0u; t_hard = 0u;  t_room = 0u;  t_crit = 0u;
    t_voff = 0u;  t_buzz = 0u;
}

void lm_step(const lm_in_t *in, lm_out_t *out)
{
    const bool running = (in->eng_state == LM_ENG_RUN);
    const bool v_ok    = in->v_stud_ok;
    const bool i_ok    = in->i_batt_ok;
    const bool blind   = !v_ok && !i_ok;                        /* FR-214-13 */
    bool     permit, fi_req, fi_trying, hard, lacking, drain, in_reg, any_off;
    float    i_now = 0.0f;                  /* battery current to act on, A */
    float    over;
    uint32_t off = 0u;
    uint8_t  k, next;

    /* 1. Signals. With the current sensor lost, work it out from voltage. */
    filter(&v_f, &v_seen, in->v_stud, v_ok);
    filter(&i_f, &i_seen, in->i_batt, i_ok);
    if (i_ok)                         { i_now = i_f; }
    else if (v_ok) {
        if (v_f < CAL_EST_OCV_V)      { i_now = (v_f - CAL_EST_OCV_V) / CAL_EST_R_OHM; }
        else if (v_f >= CAL_V_REG_OK_V) { i_now = CAL_EST_CHG_A; }
        else                          { i_now = 0.0f; }
    }
    else                              { i_now = 0.0f; }

    /* 2. Mode. */
    count(&t_run, running);
    if (running) {
        if (t_run == 1u) { ah = 0.0f; extra = 0.0f; }           /* new start */
        t_off = 0u;
        mode  = (t_run > CAL_STEPS(CAL_T_START_S)) ? MODE_RUN : MODE_START;
    } else if (in->eng_state == LM_ENG_CRANK) {
        mode  = MODE_START;
    } else {
        count(&t_off, true);
        if (mode != MODE_OFF_SHED) { mode = MODE_OFF; }
    }
    count(&t_voff, (mode == MODE_OFF) && v_ok && (v_f < CAL_V_OFF_V));
    if ((mode == MODE_OFF) && ((t_off > CAL_STEPS(CAL_T_OFF_S))
                               || (t_voff > CAL_STEPS(CAL_T_V_OFF_S)))) {
        mode = MODE_OFF_SHED;                                   /* FR-214-11 */
    }

    /* Net discharge since start. Never above zero: charge put in before a
     * discharge does not count against it. */
    if (running) {
        ah += i_now * (CAL_DT_S / 3600.0f);
        if (ah > 0.0f) { ah = 0.0f; }
        slow += (((in->eng_rpm < CAL_RPM_UP) ? 1.0f : 0.0f) - slow)
                * (CAL_DT_S / CAL_TAU_SLOW_S);
    }

    /* 3. Fast idle: whenever permitted, dropped in the same step. */
    permit = running && in->in_park && in->park_brake && !in->svc_brake
             && (in->veh_kph <= CAL_FI_STOP_KPH) && !in->fi_inhibit;
    count(&t_arm, permit);
    fi_req = t_arm > CAL_STEPS(CAL_FI_ARM_S);
    count(&t_fi, fi_req);
    fi_trying = permit && (t_fi <= CAL_STEPS(CAL_FI_WORK_S));   /* FR-214-03 */

    /* 4. Per-load housekeeping: minimum off time, crew release, rear door. */
    count(&t_gap, true);
    for (k = 0u; k < CAL_SHED_N; k++) {
        count(&t_held[k], true);
        if ((ld[k] == LD_HELD) && !requested(in, k)) {
            ld[k] = LD_WAIT;                                    /* FR-214-14 */
        }
        if ((ld[k] == LD_WAIT) && (t_held[k] >= shed_list[k].min_off)
            && (mode != MODE_START)) {
            ld[k] = LD_FREE;                                    /* FR-214-09 */
        }
        if ((ld[k] != LD_FREE) && door_keeps(in, k)) {
            ld[k] = LD_FREE;                                    /* FR-214-15 */
        }
    }

    /* 5. Hold one off, or bring one back. */
    hard   = v_ok ? (v_f < CAL_V_HARD_V) : (i_ok && (i_f < -CAL_I_HARD_A));
    count(&t_hard,  (mode == MODE_RUN) && hard);
    count(&t_short, (mode == MODE_RUN) && (in->eng_rpm >= CAL_RPM_UP)
                    && (i_now < -CAL_I_SHORT_A));
    hard    = (t_hard >= CAL_STEPS(CAL_T_HARD_S)) && (t_gap >= CAL_STEPS(CAL_GAP_HARD_S));
    lacking = (t_short >= CAL_STEPS(CAL_T_SHORT_S)) && (t_gap >= CAL_STEPS(CAL_GAP_STEP_S));
    drain   = (ah <= -CAL_AH_SHED) && (i_now < -CAL_I_DRAIN_A)
              && (t_gap >= CAL_STEPS(CAL_GAP_STEP_S));

    next = next_off(in);
    if (blind) {
        /* no new hold-off, nothing brought back */
        t_room = 0u;
    } else if (mode == MODE_OFF_SHED) {
        if ((next != NONE) && (t_gap >= CAL_STEPS(CAL_GAP_STEP_S))) { hold_off(next); }
    } else if (mode == MODE_RUN) {
        if ((next != NONE) && !fi_trying && (hard || lacking || drain)) {
            if (lacking && i_ok) {
                /* Alternator is flat out, so listed room less true room is
                 * load the list does not know about. Keep the largest. */
                over = alt_hot(room_rpm(in->eng_rpm)) - listed_load(in) - i_f;
                if (over > extra) { extra = over; }
            }
            hold_off(next);
        } else {
            k      = next_back();
            in_reg = v_ok ? (v_f >= CAL_V_REG_OK_V) : (i_f >= CAL_I_CHG_OK_A);
            count(&t_room, (k != NONE) && in_reg && (ah >= -CAL_AH_BACK)
                           && (t_gap >= CAL_STEPS(CAL_GAP_STEP_S))
                           && (t_held[k] >= shed_list[k].min_off) && room_for(in, k));
            if (t_room >= CAL_STEPS(CAL_T_ROOM_S)) {
                ld[k]  = LD_FREE;                               /* FR-214-08 */
                t_gap  = 0u;
                t_room = 0u;
            }
        }
    } else {
        t_room = 0u;                        /* off or starting: leave as is */
    }

    /* 6. Outputs. Only listed class B and C channels can ever be masked. */
    any_off = false;
    for (k = 0u; k < CAL_SHED_N; k++) {
        if (ld[k] != LD_FREE) {
            off |= LM_CH(shed_list[k].ch);
            if (requested(in, k)) { any_off = true; }
        }
    }
    count(&t_crit, (mode == MODE_RUN) && !blind && (next_off(in) == NONE)
                   && (i_now < -CAL_I_SHORT_A));                /* FR-214-12 */
    count(&t_buzz, ((mode == MODE_OFF) || (mode == MODE_OFF_SHED))
                   && v_ok && (v_f < CAL_V_BUZZ_V));            /* FR-214-11 */

    out->out_en = in->req & ~off;
    out->fi_req = fi_req;
    out->fi_rpm = CAL_FI_RPM;
    if (t_crit > CAL_STEPS(CAL_T_CRIT_S)) { out->status = LM_ST_CRITICAL;  }
    else if (any_off)                     { out->status = LM_ST_SHEDDING;  }
    else if (fi_req)                      { out->status = LM_ST_FAST_IDLE; }
    else                                  { out->status = LM_ST_NORMAL;    }
    out->alarm  = (out->status == LM_ST_CRITICAL) || (t_buzz > CAL_STEPS(CAL_T_BUZZ_S));
    out->faults = (uint8_t)((v_ok ? 0u : LM_FLT_VSTUD) | (i_ok ? 0u : LM_FLT_IBATT));
}
