# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## load\_mgr.c

[Open the file](output/load_mgr.c) · C file, 13 KB

```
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
```

## load\_mgr\_cal.h

[Open the file](output/load_mgr_cal.h) · H file, 7 KB

```
/* ------------------------------------------------------------------------
 * load_mgr_cal.h   Electrical load manager - calibration, S153 Type I
 * Brightmoor Rescue Body Co.   Electrical & Controls
 *
 * Every number that can change between builds is here, with its unit.
 * Include from load_mgr.c only. Why each number is what it is: see the
 * design sheet, section 3. Bracketed notes give the source.
 *   FR = FR-214 Rev C    LL = LL-S153 Rev F    TR = TR-0418
 *
 * Rev 1.0  2026-07-16  M. Gordon   first issue for S153-0001
 * ------------------------------------------------------------------------ */
#ifndef LOAD_MGR_CAL_H
#define LOAD_MGR_CAL_H

#include "load_mgr.h"

/* ---- time base --------------------------------------------------------- */
#define CAL_DT_S            0.1f        /* s     lm_step period        [FR-01]  */
#define CAL_STEPS(s)        ((uint16_t)((s) * 10.0f + 0.5f)) /* s to 100 ms steps;
                                           keep the 10 in line with CAL_DT_S    */

/* ---- fast idle --------------------------------------------------------- */
#define CAL_FI_RPM          1200u       /* rpm   fixed set point       [FR-05]  */
#define CAL_FI_ARM_S        2.0f        /* s     permissives unbroken  [FR-04]  */
#define CAL_FI_STOP_KPH     0.5f        /* km/h  at or below = stopped          */
#define CAL_FI_WORK_S       5.0f        /* s     fast idle gets this long
                                                 before any hold-off   [FR-03]  */

/* ---- signal conditioning ----------------------------------------------- */
#define CAL_FILT_TAU_S      1.0f        /* s     low-pass on V and I            */

/* ---- battery current worked out from voltage (current sensor lost) ----- */
#define CAL_EST_OCV_V       12.90f      /* V     rest voltage assumed           */
#define CAL_EST_R_OHM       0.0037f     /* ohm   60 s battery + cable  [TR 2]   */
#define CAL_EST_CHG_A       8.0f        /* A     charge credited when the stud
                                                 is at CAL_V_REG_OK_V or above  */

/* ---- hold-off, engine running ------------------------------------------ */
#define CAL_I_SHORT_A       5.0f        /* A     discharge that counts as a
                                                 shortage, also critical [FR-12]*/
#define CAL_RPM_UP          1125u       /* rpm   engine is at fast idle speed   */
#define CAL_T_SHORT_S       10.0f       /* s     shortage at that speed, per
                                                 step                           */
#define CAL_AH_SHED         3.0f        /* Ah    net discharge since start      */
#define CAL_I_DRAIN_A       1.0f        /* A     still discharging, Ah rule     */
#define CAL_V_HARD_V        12.20f      /* V     low-voltage rule               */
#define CAL_I_HARD_A        130.0f      /* A     used for it if stud V is lost  */
#define CAL_T_HARD_S        2.0f        /* s     low-voltage rule, confirm      */
#define CAL_GAP_HARD_S      2.0f        /* s     between steps, low voltage     */
#define CAL_GAP_STEP_S      4.0f        /* s     between steps, all other rules */
#define CAL_T_START_S       10.0f       /* s     no hold-off after start [FR-10]*/

/* ---- bringing loads back ----------------------------------------------- */
#define CAL_T_AGAIN_S       600.0f      /* s     one hold-off per this [FR-08]  */
#define CAL_RPM_ROOM_MAX    1200u       /* rpm   room is never worked out at
                                                 more than this                 */
#define CAL_RPM_CURB        650u        /* rpm   curb idle             [TR 1]   */
#define CAL_ROOM_MARGIN_A   10.0f       /* A     left over after the load is on */
#define CAL_V_REG_OK_V      13.80f      /* V     alternator is in regulation    */
#define CAL_I_CHG_OK_A      1.0f        /* A     used for it if stud V is lost  */
#define CAL_AH_BACK         1.0f        /* Ah    battery recovered to this      */
#define CAL_T_ROOM_S        10.0f       /* s     all of it true this long       */
#define CAL_I_RECH_A        16.0f       /* A     most the battery takes back
                                                 while moving          [TR 2]   */
#define CAL_TAU_SLOW_S      300.0f      /* s     averaging time for the share of
                                                 time spent at curb idle        */

/* ---- engine off, key on ------------------------------------------------ */
#define CAL_T_OFF_S         300.0f      /* s     engine off            [FR-11]  */
#define CAL_V_OFF_V         12.00f      /* V     low battery           [FR-11]  */
#define CAL_T_V_OFF_S       10.0f       /* s                           [FR-11]  */
#define CAL_V_BUZZ_V        11.80f      /* V     buzzer                [FR-11]  */
#define CAL_T_BUZZ_S        10.0f       /* s                           [FR-11]  */

/* ---- critical ----------------------------------------------------------- */
#define CAL_T_CRIT_S        30.0f       /* s                           [FR-12]  */

/* ---- alternator, 93 C inlet, read at the stud               [TR 1] ----- */
#define CAL_PULLEY          3.00f       /* -     alternator rpm / crank rpm     */
#define CAL_ALT_N           10u
#define CAL_ALT_RPM   { 1500.0f, 1800.0f, 2000.0f, 2500.0f, 3000.0f, \
                        3500.0f, 4000.0f, 5000.0f, 6000.0f, 7000.0f } /* rpm, shaft */
#define CAL_ALT_A     {   88.0f,  148.0f,  178.0f,  226.0f,  255.0f, \
                         277.0f,  299.0f,  317.0f,  327.0f,  330.0f } /* A          */

/* ---- loads, measured amps                               [LL Rev F] ----- */
#define CAL_BASE_A          57.0f       /* A     chassis base, engine running   */
#define CAL_LOAD_A { \
    31.5f,  8.5f, 12.0f,  4.2f,   /* CH01-04  A                              */ \
     8.8f,  1.4f, 17.5f, 11.0f,   /* CH05-08  A                              */ \
     5.6f,  5.5f, 23.0f,  6.0f,   /* CH09-12  A                              */ \
    46.0f,  8.0f,  0.0f, 11.5f,   /* CH13 inverter, 14 rear load, 15 spare, 16 */ \
    11.5f,  6.5f,  9.0f, 34.0f,   /* CH17-20                                 */ \
     7.5f,  3.0f,  0.0f,  0.0f }  /* CH21, CH22, 23-24 spare                 */

/* Hold-off list, first to go at the top. Class A and spare channels are not
 * in it, so they always follow the crew switch.   { channel, min off s }     */
#define CAL_SHED_N          9u
#define CAL_SHED_LIST { \
    { 21u, CAL_STEPS( 10.0f) },   /* C  convenience outlets, USB             */ \
    { 13u, CAL_STEPS( 30.0f) },   /* C  inverter                             */ \
    { 22u, CAL_STEPS( 10.0f) },   /* C  step and ground lights               */ \
    { 18u, CAL_STEPS( 10.0f) },   /* C  dome lights, high                    */ \
    { 14u, CAL_STEPS( 10.0f) },   /* C  rear load lights                     */ \
    { 19u, CAL_STEPS( 10.0f) },   /* B  warning lights, secondary            */ \
    { 17u, CAL_STEPS( 10.0f) },   /* B  scene lights, right                  */ \
    { 16u, CAL_STEPS( 10.0f) },   /* B  scene lights, left                   */ \
    { 20u, CAL_STEPS(180.0f) } }  /* B  patient A/C                          */
#define CAL_DOOR_CH         14u         /* kept on while a rear door is open
                                                                       [FR-15]  */
#endif
```

## S153\_load\_manager\_design.pdf

[Open the file](output/S153_load_manager_design.pdf) · PDF, 787 KB

```
--- page 1 of 5 ---
S153 load manager design sheet, rev 1.0
Page 1
S153 load manager: design sheet
For O. Mitchell, design review, Friday 17 July 2026.  Software load_mgr.c / load_mgr_cal.h rev 1.0, 16 July 2026.  Design: M. Gordon
Built to FR-214 Rev C, LL-S153 Rev F, TR-0418 and load_mgr.h rev 3.0. Measured amps, 93 °C alternator inlet unless stated.
Checked by: ______________________
1  The answers first
1.1  Fast idle is 1200 rpm
It is the lowest 50 rpm step that carries chassis base, all class A
and all class B with 20 A over for the battery. 1150 rpm misses by
3.2 A. 1200 rpm clears by 3.4 A and is 50 rpm under the customer
noise limit.
Load, A
Chassis base, engine running
57.0
Class A, 12 outputs
135.0
Class B, 4 outputs
66.0
258.0
Recharge (FR-214-05)
20.0
278.0
Class C, 5 outputs
71.0
Everything on, no recharge
329.0
Engine rpm
Alternator
rpm
Hot
output
Over
base+A+B
Everything
on
900 (S149)
2700
237.6
−20.4
−91.4
1150
3450
274.8
+16.8
−54.2
1200
3600
281.4
+23.4
−47.6
1250 (limit)
3750
288.0
+30.0
−41.0
Hot output from TR-0418 table 1, 3.00:1 pulley. Harness loss is already
in it.
1.2  Hot night, everything on: the crew loses the USB outlets and the inverter, and they stay off
At 1200 rpm the truck is 47.6 A short. The USB outlets go about 14 s after the truck is parked and the inverter 10 s later. Nothing
else goes. They do not come back until other load is switched off; with all of class A and B on there is never room for the inverter.
On scene, 1200 rpm, 93 °C
Load
Battery
What the crew sees
Everything on
329.0 A
−47.6 A
About 14 s of this, no alarm
USB outlets off (7.5 A)
321.5 A
−40.1 A
Phone chargers stop
Inverter off (46 A)
275.5 A
+5.9 A
Blanket warmer and laptop chargers dead. No buzzer
Still on
Patient care, A/C, all warning and scene lights, dome high, step, rear load
More fast idle would not save the inverter. At the 1250 limit the truck is still 33.5 A short with the USB outlets off, so the inverter
still goes. Carrying everything takes about 2200 rpm. The margin is thin the other way: a truck drawing more than about 2.7 %
over the load list also loses step and ground lights, then dome high. Recharge is 5.9 A, not 20, because 17.5 A of class C stays on;
FR-214-05 sizes fast idle without class C.
1.3  Decision needed: FR-214-07 cannot be met at curb idle, hot, without fast idle
At 650 rpm the hot alternator makes 170.5 A. Chassis base plus all class A is 192 A, and class A may never be held off. With every
B and C load off the battery still loses 21.5 A, so any logic passes 5 Ah if fast idle stays unavailable (foot on brake, not in Park,
chassis inhibit). At 25 °C the limit is held.
Curb idle held, 93 °C, 97 % charge
All B and C off
Buzzer (critical)
5 Ah passed
Everything on
1.6 min
2.1 min
5.2 min
Responding load of the June 30 call
1.8 min
2.3 min
10.8 min
Class A only
none to take
0.7 min
13.8 min
Recommendation: accept it, limit FR-214-07 to "until critical is shown", and tell crews the buzzer means Park, brake set, foot off the
pedal. 1200 rpm follows within 5 s. The alternative, letting some class A loads be held off, I do not recommend.

--- page 2 of 5 ---
S153 load manager design sheet, rev 1.0
Page 2
2  How it works
The S149 logic watched voltage. The stud reads 14.0 V when the alternator keeps up and about 12.7 V when it does not, so
dropping one load jumps straight past the restore level and five seconds later the load is back. The new logic works from battery
current and counts amp-hours. It brings a load back only when the sums say the truck can carry it.
Holds off one load
when
Condition
Meant for
Shortage
Engine at 1125 rpm or more and still discharging over 5 A
for 10 s
On scene with fast idle up, or cruising: the alternator
has nothing more to give
Drain
Net discharge since engine start at 3.0 Ah and still
discharging
Curb idle. A red light rides through, a long wait does not
Low voltage
Stud under 12.20 V for 2 s, then a step every 2 s
A weak battery
Where fast idle is permitted, none of the three can act until it has been requested for 5 s. CH14 is skipped while a rear door is open
and the next load goes instead.
Brings one load back when all of these hold for 10 s
Alternator in regulation (13.80 V or more) and net discharge back to 1.0 Ah or less
Hot alternator output at the present speed, taken at no more than 1200 rpm, covers the listed amps of everything on, plus this load, plus 10 A
With this load on, the battery would not lose ground over the recent mix of stops and driving
10 min have passed since it was held off. Sooner only if it fits at curb idle, where no stop could push it off again. Minimum off time always applies
If a shortage shows more load than the list accounts for, the difference is remembered until the next start and taken off the room.
The crew can override: switching a held load off and on releases it, and it comes back once its minimum off time is done. If there is
still no room it goes off again.
Current signal lost: battery current is worked out from stud voltage (rest voltage and resistance in section 3). Voltage lost: current
does everything, and 130 A discharge stands in for low voltage. Both lost: outputs freeze as FR-214-13 asks, so the battery is not
protected.

--- page 3 of 5 ---
S153 load manager design sheet, rev 1.0
Page 3
3  Calibration
Every name starts with CAL_ in the file.
Name in load_mgr_cal.h
Value
Why this number
Fast idle
FI_RPM
1200 rpm
Section 1.1
FI_ARM_S
2 s
FR-214-04
FI_STOP_KPH
0.5 km/h
Counts as stopped. Assumed: allows for a speed signal that does not read exactly
zero
FI_WORK_S
5 s
650 to 1200 rpm takes 2.2 s at 250 rpm/s; the rest lets the filtered signals settle
Signals
FILT_TAU_S
1 s
Cuts noise from ±0.04 V and ±2 A to about ±0.01 V and ±0.5 A, and still shows 86
% of a step in 2 s
EST_OCV_V
12.90 V
Full battery rests at 12.85 V; 0.05 V added for surface charge (assumed). Any
error counts too much discharge, not too little
EST_R_OHM
0.0037 ohm
TR-0418 table 2: 100 A for 60 s drops 12.82 V to 12.45 V
EST_CHG_A
8 A
Half the 16 A accepted at 97 % charge, because a fuller battery takes less
Holding off, engine running
I_SHORT_A
5 A
Same figure as "critical" in FR-214-12, and 2.5 times the sensor noise
RPM_UP
1125 rpm
75 rpm under the set point, so idle wander does not block the rule
T_SHORT_S
10 s
Rides out compressor starts and gear changes. Costs 0.13 Ah at 47.6 A
AH_SHED
3.0 Ah
Above the deepest 60 s light in section 4 (2.37 Ah). Below 5 by enough that taking
all nine loads off from everything-on ends at 3.7 Ah, leaving 3 min after the buzzer
I_DRAIN_A
1 A
Just above filtered noise. Catches a small steady loss that never reaches 5 A
V_HARD_V
12.20 V
0.10 V above the FR-214-07 limit to leave time to act. The 60 s responding stop
stays above it down to 76 % charge
I_HARD_A
130 A
Drops 0.48 V at 0.0037 ohm, so 12.1 V is held down to about 75 % charge. Clear
of the 109 A of the responding stop
T_HARD_S, GAP_HARD_S
2 s, 2 s
Four loads can be off within 8 s, inside the 10 s allowed
GAP_STEP_S
4 s
Four filter times: the effect of one step is fully seen before the next
T_START_S
10 s
FR-214-10
Bringing back
T_AGAIN_S
600 s
FR-214-08, 10 min. Makes a repeat inside 10 min impossible at steady demand
RPM_ROOM_MAX
1200 rpm
A load comes back only if fast idle could carry it too. Cruise output is not counted
(section 4, trade-off)
RPM_CURB
650 rpm
TR-0418 curb idle
ROOM_MARGIN_A
10 A
3.5 % of a 280 A load, for truck-to-truck spread against the load list
V_REG_OK_V
13.80 V
Regulator holds 14.0 V only when the alternator carries everything; 0.2 V is five
times the noise
I_CHG_OK_A
1 A
Stands in for the line above when voltage is lost: charging, clear of noise
AH_BACK
1.0 Ah
Leaves 2.0 Ah before AH_SHED. A 60 s responding stop at 93 °C uses 1.8
T_ROOM_S
10 s
Keeps a short burst of engine speed from counting as room
I_RECH_A
16 A
TR-0418: charge accepted at 97 %. Surplus beyond this does not reach the
battery
TAU_SLOW_S
300 s
Half the 10 min lock, so several light-to-light cycles are averaged
Engine off and critical
T_OFF_S; V_OFF_V,
T_V_OFF_S
300 s; 12.00 V, 10 s
FR-214-11
V_BUZZ_V, T_BUZZ_S
11.80 V, 10 s
FR-214-11
T_CRIT_S
30 s
FR-214-12
Tables
DT_S
0.1 s
FR-214-01
PULLEY, ALT_RPM, ALT_A
3.00; 10 points
TR-0418, 93 °C row. Hot row only, so room is never overstated. Below 1500
alternator rpm, unmapped, it counts as zero
BASE_A, LOAD_A
57 A; 24 values
LL-S153 Rev F measured amps. Nameplate would give 346 A for base + A + B +
20 and no permitted set point
SHED_LIST, DOOR_CH
9 loads; CH14
Order and minimum off times as LL-S153 Rev F: CH21, 13, 22, 18, 14, 19, 17, 16,
20. Off times 10 s, inverter 30 s, A/C 180 s

--- page 4 of 5 ---
S153 load manager design sheet, rev 1.0
Page 4
4  Bench results, June 30 call
Christian's bench_sim.c rev 5, unmodified, 3,491 s of log. Dropouts start at 600 s, just before the truck parks on scene.
v2 (S149 logic)
New
New, current lost
New, voltage lost
Hold-offs, all outputs
60
6
4
6
  with the engine running
51
2
2
2
Inverter hold-offs
18
2, 35 min apart
1
2
Inverter time off
37 min
39 min
40 min
39 min
Patient A/C, secondary warning
5 and 8 times
never
never
never
Rear load lights
off with the door open
engine off only
engine off only
engine off only
Deepest net discharge (limit 5 Ah)
0.82 Ah
1.46 Ah
1.46 Ah
1.46 Ah
Lowest stud voltage, engine running
12.25 V
11.96 V
11.96 V
11.96 V
Longest under 12.1 V (limit 10 s)
0 s
0.9 s, after crank
0.9 s
0.9 s
Class A mismatch / fast idle held late
0 / 0 s
0 / 0 s
0 / 0 s
0 / 0 s
Shaded: white is parked before setting off, grey driving, amber parked with the engine running, blue engine off. The rpm in the log was recorded
with fast idle disabled; the bench adds it.
What the new logic costs. It leans on the battery at red lights where v2 sheds, so net discharge is deeper. The inverter is off about
as long as with v2, but in two stretches rather than 18. It stays off through transport, and for nearly 7 min after the restart.
Trade-off to note. Setting RPM_ROOM_MAX to 1500 brings the inverter back for the transport leg. Net discharge then peaks at
2.67 Ah at the lights, close to the 3.0 that would push it off again. I kept 1200 because the crew asked for "stay off" over "keep
blinking".

--- page 5 of 5 ---
S153 load manager design sheet, rev 1.0
Page 5
Traffic stops
The longest light in the log is 45 s, so the recorded call does not prove FR-214-16. I stretched each of its ten traffic stops to 60 s in
turn and reran the bench: no hold-off in any of them, deepest 2.37 Ah. A 60 s stop at 93 °C uses 1.77 Ah with the responding load.
With all ten at 60 s in one call, USB, inverter, secondary warning lights and A/C do go off, at the third stop, and the A/C is off for 12
min. That is beyond the single stop FR-214-16 asks for, but the crew could meet it.
Dropouts
Beyond the 600 s case, each signal was dropped at 70 points, every 50 s through the call: never deeper than 1.46 Ah, no output
held off twice within 10 min. With both lost at 600 s nothing is held off, as FR-214-13 requires, and net discharge reaches 13.5 Ah.
5  FR-214, line by line
"Own check" is tests/test_fr214.c: same electrical model as the bench, alternator fixed at 93 °C unless stated (the bench tops out at
90), and rules written from FR-214 checked every 100 ms. It includes 400 random half-hour runs of switching, doors, gear, brake,
engine and signal faults. No failures outside section 1.3. Run on v2, the same checks fail.
FR-214-
Shown by
Result
01
Build
Header unchanged. Clean with -Wall -Wextra, gcc and clang
02
Bench + own check
Class A matched the request in every step, including with both signals lost
03
Bench + own check
No hold-off between fast idle being permitted and 5 s after the request
04
Own check; bench in part
Bench never sets chassis inhibit. Each of the six conditions tested: dropped in one step (100 ms),
back after 2 s unbroken
05
Section 1.1
By calculation, lowest step 1200 rpm
06
Bench + own check
One at a time, list order, at least 2 or 4 s apart
07
Bench + own check
Holds on scene for 2 h, 60 to 97 % charge, 25 to 93 °C, loads −10 to +10 %: worst 2.85 Ah, 3.4 s
under 12.1 V. Everything switched on at curb idle: 12.1 V limit held down to 59 % charge (69 %
with voltage lost). 5 Ah not held in section 1.3
08
Bench + own check
Same 2 h runs, each signal lost in turn: no load held off more than once. 2 h of 60 s stop / 60 s
moving: four loads, once each
09, 14
Own check
A/C held off, switched off and on by the crew: back at 180.0 s
10
Own check
12 s crank with a weak battery: first hold-off only after 10 s running
11
Bench + own check
5 min: both. 12.0 V, 11.8 V buzzer and class B going off: own check, the call has none
12
Own check
Critical and buzzer 30 s after the last load goes. Clears when fast idle returns
13
Bench + own check
Section 4
15
Own check
CH14 back in the same step 1 s after being held off; the next one taken is CH19
16
Bench, lights stretched + own
check
Section 4
How I read FR-214 where it leaves room
• Critical applies with the engine running only. Engine off, the buzzer follows FR-214-11; otherwise it would sound at every no-idle
bay.
• Fast idle is requested whenever it is permitted, not only when the battery needs it. Less hunting, more noise on light-load stops.
• Both signals lost also stops the engine-off hold-offs.
• CH14 may be held off again within 10 min if a door has brought it back in between.
Not covered on the desktop
Nothing has run on the BCM-24 or with its compiler. Check on 0001 after the flash: climb to 1200 rpm and settling, stud voltage and
current against the bench at a hot scene, and the zero reading of the speed signal. A cold battery was not modelled. Signals that are
wrong but still flagged good are not detected.
```

## tests/call\_60s\_lights.csv

[Open the file](output/tests/call_60s_lights.csv) · CSV table, 246 KB

| MODIFIED LOG: all ten traffic stops stretched to 60 s. Unit S153-0001 demo | Logger BCM-24 sn 00417 | 2026-06-30 20:52 local | 30C ambient | fast idle disabled | CHnn = switch request |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t\_s | eng | rpm | park | pbrk | svc\_brk | kph | rear\_door | CH01 | CH02 | CH03 | CH04 | CH05 | CH06 | CH07 | CH08 |
| 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 2 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 3 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 4 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 5 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 6 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 7 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 8 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 9 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 10 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 11 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 12 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 13 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 14 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 15 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 16 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 17 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 18 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 19 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 20 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 21 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 22 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 23 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 24 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 25 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 26 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 27 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 28 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 29 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 30 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 31 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 32 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 33 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 34 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 35 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 36 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 37 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 38 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 39 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 40 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 41 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 42 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 43 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 44 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 45 | 1 | 180 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 46 | 1 | 180 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 47 | 2 | 686 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| 48 | 2 | 678 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| 49 | 2 | 676 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| 50 | 2 | 682 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| 51 | 2 | 680 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| 52 | 2 | 680 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| 53 | 2 | 678 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| 54 | 2 | 684 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| 55 | 2 | 684 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| 56 | 2 | 676 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| 57 | 2 | 680 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |

… (3,749 more rows and more columns in the original file)

## tests/test\_fr214.c

[Open the file](output/tests/test_fr214.c) · C file, 18 KB

```
/* ------------------------------------------------------------------------
 * test_fr214.c   Desktop checks of load_mgr against FR-214 Rev C
 *
 * Covers what the recorded call does not reach. Same electrical model as
 * bench_sim.c, but alternator fixed at any temperature (93 C worst case),
 * load amps and battery charge set per test, and every step checked by rules
 * written from FR-214, not from load_mgr.c.
 *
 *   gcc -std=c99 -O2 -Wall -Wextra -I.. -o test_fr214 test_fr214.c ../load_mgr.c -lm
 *   (load_mgr.h must be on the include path)         ./test_fr214
 * ------------------------------------------------------------------------ */
#include <stdio.h>
#include <string.h>
#include <math.h>
#include "load_mgr.h"

/* ---- electrical model: TR-0418, LL-S153 Rev F ------------------------- */
static const float rpmx[10] = {1500,1800,2000,2500,3000,3500,4000,5000,6000,7000};
static const float a25[10]  = { 112, 174, 206, 262, 294, 314, 334, 350, 360, 363};
static const float a93[10]  = {  88, 148, 178, 226, 255, 277, 299, 317, 327, 330};
static const float amp[24]  = {31.5f,8.5f,12,4.2f,8.8f,1.4f,17.5f,11,5.6f,5.5f,23,6,
                               46,8,0,11.5f,11.5f,6.5f,9,34,7.5f,3,0,0};
static const int order[9]   = {21,13,22,18,14,19,17,16,20};
static const int minoff[25] = {0,0,0,0,0,0,0,0,0,0,0,0,0,30,10,0,10,10,10,10,180,10,10,0,0};
#define CL_A   0x000FFFu
#define CL_B   (LM_CH(16)|LM_CH(17)|LM_CH(19)|LM_CH(20))
#define CL_C   (LM_CH(13)|LM_CH(14)|LM_CH(18)|LM_CH(21)|LM_CH(22))
#define ALL_ON (CL_A|CL_B|CL_C)
#define RESP   ((CL_A & ~LM_CH(5)) | LM_CH(13) | LM_CH(19) | LM_CH(20) | LM_CH(21)) /* log, t = 102 s */

static float tab(const float *y, float x)
{
    int i = 0;
    if (x < 1500) return 0;
    if (x >= 7000) return y[9];
    while (x > rpmx[i+1]) i++;
    return y[i] + (y[i+1]-y[i])*(x-rpmx[i])/(rpmx[i+1]-rpmx[i]);
}

static lm_in_t in; static lm_out_t out, po; static lm_in_t pi;
static float soc, vp, rpm, v, ib, t, ah, ahmin, vmin, tlow, tlowmax, talt, scale, drive_rpm;
static float t_off[25], first_below5; static int held[25], nheld[25], win_bad;
static float tperm, trun; static int bad[17]; static int steady;
static int nfail;
static unsigned rs = 12345u;
static float rnd(void) { rs = rs*1103515245u + 12345u; return (float)((rs>>16)&0x7FFF)/32767.0f; }

static void start(float soc0, float alt_c, float sc)
{
    memset(&in,0,sizeof in); memset(&out,0,sizeof out); memset(&po,0,sizeof po); memset(&pi,0,sizeof pi);
    soc=soc0; vp=0; rpm=0; v=12.8f; ib=0; t=0; ah=ahmin=0; vmin=99; tlow=tlowmax=0; talt=alt_c; scale=sc;
    memset(held,0,sizeof held); memset(nheld,0,sizeof nheld); win_bad=0; memset(bad,0,sizeof bad);
    for (int c=0;c<25;c++) t_off[c]=-1e6f;
    tperm=0; trun=0; steady=1; drive_rpm=1500; first_below5=-1; 
    in.v_stud_ok=in.i_batt_ok=true; in.in_park=in.park_brake=true;
    lm_init();
}

static int permit(const lm_in_t *x)
{ return x->eng_state==LM_ENG_RUN && x->in_park && x->park_brake && !x->svc_brake && !x->fi_inhibit && x->veh_kph<0.5f; }

/* one 100 ms step: model, controller, rule check */
static void step(void)
{
    float tgt = in.eng_state==LM_ENG_RUN ? (in.veh_kph>0.5f ? drive_rpm : 650) : in.eng_state==LM_ENG_CRANK ? 180 : 0;
    float cap=0, load, net, oc=11.80f+1.05f*soc;
    if (permit(&in) && out.fi_req && out.fi_rpm>tgt) tgt=out.fi_rpm;
    if (in.eng_state!=LM_ENG_RUN) rpm=tgt;
    else rpm = rpm<tgt ? fminf(tgt,rpm+25) : fmaxf(tgt,rpm-40);
    if (in.eng_state==LM_ENG_RUN) { float w=(talt-25)/68; cap=tab(a25,rpm*3)*(1-w)+tab(a93,rpm*3)*w; }
    load = in.eng_state==LM_ENG_RUN ? 57 : 14;
    for (int c=0;c<24;c++) if (out.out_en>>c & 1) load+=amp[c]*scale;
    if (in.eng_state==LM_ENG_CRANK) load+=420;
    net=cap-load;
    if (net>=0 && in.eng_state==LM_ENG_RUN) {
        float acc=fminf(60,3+420*(1-soc)); ib=fminf(acc,net);
        v=oc+0.25f+(14-oc-0.25f)*ib/acc; vp-=0.1f*vp/60;
    } else { ib=net; vp+=0.1f*(-ib*0.0016f-vp)/60; v=oc+ib*0.0026f-vp; }
    soc=fminf(1,soc+ib*0.1f/3600/200);
    if (in.eng_state==LM_ENG_RUN) {
        if (pi.eng_state!=LM_ENG_RUN) ah=0;
        ah=fminf(0,ah+ib*0.1f/3600); ahmin=fminf(ahmin,ah); vmin=fminf(vmin,v);
        if (ah<-5 && first_below5<0) first_below5=t;
        tlow = v<12.1f ? tlow+0.1f : 0; tlowmax=fmaxf(tlowmax,tlow);
    }
    in.eng_rpm=(uint16_t)rpm;
    in.v_stud=in.v_stud_ok ? v+0.04f*(2*rnd()-1) : 0;
    in.i_batt=in.i_batt_ok ? ib+2*(2*rnd()-1) : 0;
    lm_step(&in,&out);

    /* ---- rules, each tagged with its FR-214 number ---- */
    int p=permit(&in), changes=0;
    trun = in.eng_state==LM_ENG_RUN ? trun+0.1f : 0;
    tperm = p ? tperm+0.1f : 0;
    if ((in.req&CL_A)!=(out.out_en&CL_A)) bad[2]++;
    if (out.fi_req && !p) bad[4]++;
    if (out.fi_req && !po.fi_req && tperm<2.05f) bad[4]++;
    if (p && tperm>2.25f && !out.fi_req) bad[4]++;
    if (out.fi_rpm!=1200) bad[5]++;
    if (out.out_en & ~in.req) bad[1]++;
    for (int k=0;k<9;k++) {
        int c=order[k]; uint32_t b=LM_CH(c);
        int was=(pi.req&b)&&(po.out_en&b), now=(in.req&b)&&(out.out_en&b);
        int door=(c==14&&in.rear_door);
        if (door && (in.req&b) && !now) bad[15]++;
        if (was && (in.req&b) && !now) {                              /* hold-off */
            changes++;
            if (t-t_off[c]<600 && steady && c!=14) win_bad++;
            t_off[c]=t; nheld[c]++; held[c]=1;
            for (int j=0;j<k;j++) {                                   /* order, class */
                uint32_t e=LM_CH(order[j]);
                if ((in.req&e)&&(out.out_en&e)&&!(order[j]==14&&in.rear_door)) bad[6]++;
            }
            if (in.eng_state==LM_ENG_CRANK || (in.eng_state==LM_ENG_RUN && trun<10.0f)) bad[10]++;
            if (!in.v_stud_ok && !in.i_batt_ok) bad[13]++;
            if (tperm>0.05f && tperm<6.5f) bad[3]++;
        }
        if (held[c] && now) {                                          /* back on */
            if (!door && t-t_off[c]<minoff[c]-0.06f) bad[9]++;
            if ((pi.req&b) && !door) {                                 /* by the manager */
                changes++;
                if (held[c]==1) for (int j=k+1;j<9;j++) if ((in.req&LM_CH(order[j])) && !(out.out_en&LM_CH(order[j])) && held[order[j]]==1) bad[8]++;
                if (held[c]==1 && !in.v_stud_ok && !in.i_batt_ok) bad[13]++;
                if (held[c]==1 && in.eng_state!=LM_ENG_RUN) bad[10]++;
            }
            held[c]=0;
        }
        if (held[c] && !(in.req&b)) held[c]=2;                         /* crew released */
    }
    if (changes>1 && steady) bad[6]++;
    if (out.faults != ((in.v_stud_ok?0:1)|(in.i_batt_ok?0:2))) bad[13]++;
    if (out.status==LM_ST_CRITICAL && !out.alarm) bad[12]++;
    if (in.eng_state==LM_ENG_RUN && out.alarm && out.status!=LM_ST_CRITICAL) bad[12]++;
    pi=in; po=out; t+=0.1f;
}
static void run(float s) { int n=(int)(s*10+0.5f); while(n-->0) step(); }
static void engine_on(float hold) { in.eng_state=LM_ENG_CRANK; run(2); in.eng_state=LM_ENG_RUN; run(hold); }
static void drive(float s) { in.in_park=in.park_brake=false; in.svc_brake=false; in.veh_kph=50; run(s); }
static void stop_light(float s) { in.in_park=in.park_brake=false; in.veh_kph=0; in.svc_brake=true; run(s); }
static void scene(float s) { in.veh_kph=0; in.in_park=in.park_brake=true; in.svc_brake=false; run(s); }
static int nbad(void) { int s=0; for (int i=0;i<17;i++) s+=bad[i]; return s; }
static int nh(void) { int s=0; for (int i=0;i<25;i++) s+=nheld[i]; return s; }
static int on(int c) { return (out.out_en & LM_CH(c))!=0; }
/* a case where FR-214-07 runs out of loads to hold off: reported, not passed */
static void limit(const char *id, const char *what) { printf("%-4s %-6s %s\n","LIM",id,what); if (nbad()) nfail++; }
static void verdict(const char *id, const char *what, int ok)
{
    int b=nbad(); if (!ok||b) nfail++;
    printf("%-4s %-6s %s", (ok&&!b)?"ok":"FAIL", id, what);
    if (b) { printf("   [rule hits:"); for (int i=0;i<17;i++) if (bad[i]) printf(" %02d:%d",i,bad[i]); printf("]"); }
    printf("\n");
}

int main(void)
{
    char m[300]; int i,ok;

    /* 04 each permissive */
    start(0.97f,93,1); in.req=CL_A; engine_on(0);
    run(1.9f); ok=!out.fi_req; run(0.3f); ok&=out.fi_req;
    for (i=0;i<6;i++) {
        for (int q=0;q<2;q++) {
            switch (i) {
            case 0:  in.in_park=q;                            break;
            case 1:  in.park_brake=q;                         break;
            case 2:  in.svc_brake=!q;                         break;
            case 3:  in.fi_inhibit=!q;                        break;
            case 4:  in.veh_kph=q?0:2.0f;                     break;
            default: in.eng_state=q?LM_ENG_RUN:LM_ENG_OFF;    break;
            }
            if(!q){ step(); ok&=!out.fi_req; run(1); } else { run(1.9f); ok&=!out.fi_req; run(0.3f); ok&=out.fi_req; }
        }
    }
    in.svc_brake=true; step(); in.svc_brake=false; run(1.5f); in.svc_brake=true; step(); in.svc_brake=false;
    run(1.9f); ok&=!out.fi_req; run(0.3f); ok&=out.fi_req;
    verdict("04","each of six permissives incl. chassis inhibit: drop in one 100 ms step, back after 2 s unbroken",ok);

    /* 05/07/08 hot night */
    start(0.97f,93,1); in.req=ALL_ON; engine_on(0); scene(7200);
    sprintf(m,"93 C, everything on, on scene 2 h: off=%s%s only, each once; battery %+.1f A; worst %.2f Ah; low V %.2f",
            on(21)?"":"USB ",on(13)?"":"inverter",ib,-ahmin,vmin);
    verdict("05-08",m,!on(21)&&!on(13)&&nh()==2&&!win_bad&&ahmin>-5&&tlowmax<10&&ib>=-1);

    /* tolerance spread, each signal loss */
    for (int f=0;f<3;f++) {
        float w=0,tl=0; int most=0,wb=0,rb=0;
        for (int s0=0;s0<3;s0++) for (int a=0;a<3;a++) for (int sc=0;sc<5;sc++) {
            start(0.60f+0.185f*(float)s0,25+34*(float)a,0.9f+0.05f*(float)sc); in.req=ALL_ON; engine_on(0); scene(60);
            if (f==1) in.i_batt_ok=false;
            if (f==2) in.v_stud_ok=false;
            scene(7200);
            w=fminf(w,ahmin); tl=fmaxf(tl,tlowmax); if(nh()>most)most=nh(); for(i=0;i<25;i++) if(nheld[i]>wb) wb=nheld[i]; rb+=nbad();
        }
        memset(bad,0,sizeof bad);
        sprintf(m,"on scene 2 h, everything on, 45 cases (60/78/97%% charge, 25/59/93 C, amps -10..+10%%), %s: worst %.2f Ah, %.1f s < 12.1 V, most loads held off %d, most times any one %d",
                f==0?"both signals":f==1?"current lost":"voltage lost",-w,tl,most,wb);
        verdict("07/08",m,w>-5&&tl<=10.05f&&wb<=1&&!rb);
    }

    /* 16 60 s stop, hot, responding load */
    for (int f=0;f<3;f++) {
        start(0.97f,93,1); in.req=RESP; engine_on(0); drive(120);
        if (f==1) in.i_batt_ok=false;
        if (f==2) in.v_stud_ok=false;
        drive(30); float a0=ah; stop_light(60); float used=a0-ah; float vm=v; drive(60);
        sprintf(m,"60 s stop, 93 C, responding load %.1f A, %s: used %.2f Ah, %.2f V at the end, hold-offs %d",
                279.7f,f==0?"both signals":f==1?"current lost":"voltage lost",used,vm,nh());
        verdict("16",m,nh()==0);
    }
    float lo=0; for (float s=0.97f;s>0.5f;s-=0.01f) { start(s,93,1); in.req=RESP; engine_on(0); drive(120); stop_light(60); if (nh()) break; lo=s; }
    sprintf(m,"same stop, lowest battery charge that still rides it out: %.0f %%",lo*100); verdict("16",m,lo<=0.80f);

    /* stop-and-go, 93 C */
    for (int f=0;f<3;f++) {
        start(0.97f,93,1); in.req=RESP; engine_on(0); float tfirst=-1;
        if (f==1) in.i_batt_ok=false;
        if (f==2) in.v_stud_ok=false;
        for (i=0;i<60;i++) { drive(60); stop_light(60); if (nh()&&tfirst<0) tfirst=t; }
        sprintf(m,"stop-and-go 2 h, 60 s stop / 60 s moving, 93 C, %s: first hold-off %.0f min, %d in 2 h, repeats in 10 min %d, worst %.2f Ah",
                f==0?"both signals":f==1?"current lost":"voltage lost",tfirst/60,nh(),win_bad,-ahmin);
        verdict("07/08",m,!win_bad&&ahmin>-5);
    }

    /* long curb idle: foot on brake / chassis inhibit */
    for (int k=0;k<6;k++) {
        uint32_t rq[3]={ALL_ON,RESP,CL_A}; const char *nm[3]={"everything","responding load","class A only"};
        start(0.97f,k<3?93:25,1); in.req=rq[k%3]; in.fi_inhibit=true; engine_on(0); scene(1); float tc=-1,ta=-1;
        for (i=0;i<36000;i++) { step(); if (tc<0&&out.status==LM_ST_CRITICAL) tc=t; if(ta<0&&!(out.out_en&(CL_B|CL_C))&&(in.req&(CL_B|CL_C))) ta=t; }
        sprintf(m,"curb idle 1 h, no fast idle, %d C, %s: B and C all off %.0f s, critical %.0f s, 5 Ah passed at %.0f s, steady %.1f A (-1 = never)",
                k<3?93:25,nm[k%3],ta,tc,first_below5,ib);
        if (first_below5>0) limit("07/12",m); else verdict("07/12",m,1);
    }
    for (int f=1;f<3;f++) {
        start(0.97f,93,1); in.req=ALL_ON; in.fi_inhibit=true; engine_on(0); if(f==1)in.i_batt_ok=false; else in.v_stud_ok=false;
        for (i=0;i<36000&&out.status!=LM_ST_CRITICAL;i++) step();
        sprintf(m,"same, everything on, %s: critical at %.0f s with %.2f Ah used",f==1?"current lost":"voltage lost",t,-ah);
        verdict("07/12",m,out.status==LM_ST_CRITICAL&&ah>-5);
    }

    /* weak battery at curb idle: 12.1 V for 10 s */
    for (int f=0;f<3;f++) { float smin=1;
        for (float s=0.97f;s>0.40f;s-=0.01f) { start(s,93,1); in.req=CL_A; in.fi_inhibit=true; engine_on(30);
            if(f==1)in.i_batt_ok=false;
            if(f==2)in.v_stud_ok=false;
            tlowmax=0; ah=0; steady=0; in.req=ALL_ON; step(); steady=1; run(240); if (tlowmax>10) break; smin=s; }
        sprintf(m,"everything switched on at curb idle, 93 C, %s: 12.1 V / 10 s held down to %.0f %% charge",f==0?"both signals":f==1?"current lost":"voltage lost",smin*100);
        verdict("07",m,smin<0.85f);
    }

    /* 09/14 crew toggles the A/C and the inverter while held off */
    start(0.97f,93,1); in.req=ALL_ON; in.fi_inhibit=true; engine_on(0); while(on(20)) step();
    float th=t-0.1f; run(5); steady=0; in.req&=~LM_CH(20); run(1); in.req|=LM_CH(20); step(); steady=1; in.fi_inhibit=false; while(!on(20)&&t<th+400) step();
    sprintf(m,"A/C held off, crew switches off and on 5 s later: back %.1f s after hold-off",t-0.1f-th);
    verdict("09/14",m,fabsf(t-0.1f-th-180)<0.35f);

    /* 10 low voltage through crank and 10 s */
    start(0.55f,93,1); in.req=ALL_ON; in.fi_inhibit=true; run(5); in.eng_state=LM_ENG_CRANK; run(12); in.eng_state=LM_ENG_RUN; run(9.9f);
    ok=nh()==0; run(6); sprintf(m,"12 s crank, 55%% battery, everything on: none held off until 10 s after start, then %d in 6 s",nh());
    verdict("10",m,ok&&nh()>0);

    /* 11 */
    start(0.97f,30,1); in.req=LM_CH(3)|LM_CH(7)|LM_CH(8)|LM_CH(10)|CL_C|CL_B; in.req&=~LM_CH(20); run(299.8f); ok=nh()==0; run(40);
    sprintf(m,"engine off, normal bay load: none before 5 min, C then B all off by %.0f s, class A on",t_off[16]); verdict("11",m,ok&&nh()==8&&!(out.out_en&(CL_B|CL_C)));
    start(0.40f,30,1); in.req=ALL_ON; while(nh()==0&&t<400) step();
    sprintf(m,"engine off, 40%% battery: first hold-off at %.1f s on voltage",t); run(60);
    verdict("11",m,t<90+60);
    start(0.25f,30,1); in.req=CL_A; run(9.5f); ok=!out.alarm; run(1.5f); ok&=out.alarm; 
    start(0.25f,30,1); in.req=CL_A; run(9.5f); ok&=!out.alarm; while(!out.alarm&&t<3600) step();
    sprintf(m,"engine off, buzzer %.1f s in, stud %.2f V",t,v); verdict("11",m,out.alarm&&v<11.85f);
    start(0.97f,30,1); in.req=ALL_ON; in.rear_door=true; run(400); ok=on(14)&&nh()==8; in.rear_door=false; run(10); ok&=!on(14);
    verdict("11/15","engine off 5 min, rear door open: CH14 stays on, goes off after the door shuts",ok);

    /* 12 clears */
    start(0.97f,93,1); in.req=ALL_ON; in.fi_inhibit=true; engine_on(0); while(out.status!=3&&t<900) step();
    float tb=fmaxf(t_off[20],0); sprintf(m,"critical %.1f s after last hold-off, buzzer on",t-tb); ok=out.alarm; in.fi_inhibit=false; scene(8); ok&=!out.alarm&&out.status==2;
    verdict("12",m,ok);

    /* 13 both lost */
    start(0.97f,93,1); in.req=ALL_ON; engine_on(0); scene(60); ok=nh()==2; in.v_stud_ok=in.i_batt_ok=false; stop_light(600); scene(900);
    ok&=nh()==2&&out.fi_req&&!on(13); steady=0; in.req&=~LM_CH(13); step(); in.req|=LM_CH(13); step(); ok&=on(13); steady=1;
    verdict("13","both signals lost 25 min incl. 10 min at curb idle: no change, fast idle still asked for, crew re-request honoured",ok);

    /* 15 */
    start(0.97f,93,1); in.req=ALL_ON; in.fi_inhibit=true; engine_on(0); while(on(14)&&t<900) step(); run(1); in.rear_door=true; step(); ok=on(14); int n0=nheld[14];
    run(120); ok&=on(14)&&!on(19)&&nheld[14]==n0; verdict("15","CH14 held off, door opens 1 s later: on in the same step, next hold-off is CH19",ok);

    /* random: everything moves */
    int tot[17]={0}; long hrs=0; int nho=0;
    for (int r=0;r<400;r++) {
        start(0.5f+0.5f*rnd(),25+68*rnd(),0.9f+0.2f*rnd()); steady=0; in.req=ALL_ON; engine_on(0);
        for (i=0;i<18000;i++) {
            float x=rnd()*rnd(), y=rnd(); uint32_t b=LM_CH(1+(int)(rnd()*23.9f));
            if (x<0.00006f) in.req^=b;
            if (y<0.0008f) in.svc_brake=!in.svc_brake; else if (y<0.0012f) in.in_park=!in.in_park;
            else if (y<0.0016f) in.park_brake=!in.park_brake; else if (y<0.0018f) in.fi_inhibit=!in.fi_inhibit;
            else if (y<0.0026f) in.veh_kph=in.veh_kph>0?0:40; else if (y<0.0030f) in.rear_door=!in.rear_door;
            else if (y<0.0031f) in.v_stud_ok=!in.v_stud_ok; else if (y<0.0032f) in.i_batt_ok=!in.i_batt_ok;
            else if (y<0.0033f) in.eng_state=(uint8_t)(rnd()*2.99f); else if (y<0.0045f) in.eng_state=LM_ENG_RUN;
            step();
        }
        hrs++; nho+=nh(); for (int q=0;q<17;q++) tot[q]+=bad[q];
    }
    memcpy(bad,tot,sizeof tot);
    sprintf(m,"random switching, gear, brake, door, engine and signal faults, %ld runs of 30 min, %d hold-offs: every rule above checked every 100 ms",hrs,nho);
    verdict("all",m,1);

    printf("\n%s  (LIM = 5 Ah passed with nothing left to hold off, see design sheet 1.3)\n", nfail?"FAILURES":"no failures");
    return nfail!=0;
}
```
