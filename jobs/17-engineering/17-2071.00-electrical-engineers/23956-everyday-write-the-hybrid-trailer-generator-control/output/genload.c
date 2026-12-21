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
