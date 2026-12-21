/*
 * batt_heater.c   HPT-45 / HPT-60 battery enclosure heater
 * Lolo Ridge Mobile Power, PCM-4 application firmware
 *
 * Behaviour:  LRMP-FD-0587 rev B    Setpoints: LRMP-SL-0587 rev B
 *
 * 2026-02-11  R. Brown    first release
 * 2026-03-03  T. Johnston BH-14: fan ran on after a thermostat trip, now tied to contactor (4.3)
 * 2026-05-19  R. Brown    range check on setpoints, HMI writes were not being checked
 */
#include "batt_heater.h"

#include <stddef.h>

/* ---- setpoint table: SP number order, values from LRMP-SL-0587 ------------ */

typedef struct {
    size_t offset;
    float  def;
    float  min;
    float  max;
} bh_sp_row_t;

#define BH_SP(member, def, min, max)  { offsetof(bh_params_t, member), (def), (min), (max) }

static const bh_sp_row_t bh_sp[] = {
    BH_SP(t_on_c,         4.0f,   0.0f,  10.0f),    /* SP-01 */
    BH_SP(t_off_c,        9.0f,   5.0f,  20.0f),    /* SP-02 */
    BH_SP(soc_min_pct,   12.0f,   8.0f,  40.0f),    /* SP-03 */
    BH_SP(on_delay_s,    30.0f,   1.0f, 300.0f),    /* SP-04 */
    BH_SP(fan_run_on_s,  90.0f,  30.0f, 600.0f),    /* SP-05 */
    BH_SP(no_rise_s,   1200.0f, 300.0f, 3600.0f),   /* SP-06 */
    BH_SP(no_rise_c,      1.5f,   0.5f,   5.0f),    /* SP-07 */
};

#define BH_SP_COUNT  (sizeof bh_sp / sizeof bh_sp[0])

/* ---- helpers -------------------------------------------------------------- */

/* On-delay. True once cond has held for limit_s without a break. */
static bool bh_on_delay(uint32_t *acc_ms, bool cond, uint32_t dt_ms, float limit_s)
{
    if (!cond) {
        *acc_ms = 0u;
        return false;
    }
    if (*acc_ms < UINT32_MAX - dt_ms) {
        *acc_ms += dt_ms;
    }
    return (float)*acc_ms >= limit_s * 1000.0f;
}

static void bh_enter(bh_t *m, bh_state_t next)
{
    m->state = next;
    m->state_ms = 0u;
    m->delay_ms = 0u;
}

/* ---- public --------------------------------------------------------------- */

void batt_heater_defaults(bh_params_t *p)
{
    for (size_t i = 0u; i < BH_SP_COUNT; i++) {
        *(float *)((char *)p + bh_sp[i].offset) = bh_sp[i].def;
    }
}

int batt_heater_check_params(const bh_params_t *p)
{
    for (size_t i = 0u; i < BH_SP_COUNT; i++) {
        float v = *(const float *)((const char *)p + bh_sp[i].offset);
        if (!(v >= bh_sp[i].min && v <= bh_sp[i].max)) {    /* written this way round so NaN fails */
            return (int)i + 1;
        }
    }
    return 0;
}

void batt_heater_init(bh_t *m, const bh_params_t *p)
{
    *m = (bh_t){ 0 };
    m->p = *p;
    bh_enter(m, BH_IDLE);
}

void batt_heater_step(bh_t *m, const bh_in_t *in, bh_out_t *out)
{
    const bh_params_t *p = &m->p;
    bool supply_ok = in->soc_pct >= p->soc_min_pct || in->gen_online;    /* 4.1 */

    m->state_ms += in->dt_ms;

    /* 5.1 thermostat trip: any state, no delay */
    if (!in->tstat_ok && m->state != BH_FAULT) {
        m->faults |= BH_FLT_TSTAT;
        bh_enter(m, BH_FAULT);
    }

    switch (m->state) {

    case BH_IDLE:                                                        /* 4.2 */
        if (bh_on_delay(&m->delay_ms, in->cell_min_c <= p->t_on_c && supply_ok,
                        in->dt_ms, p->on_delay_s)) {
            m->t_start_c = in->cell_min_c;
            bh_enter(m, BH_HEAT);
        }
        break;

    case BH_HEAT:                                                        /* 4.3 */
        if (in->cell_min_c >= p->t_off_c || !supply_ok) {
            bh_enter(m, BH_RUN_ON);
        } else if ((float)m->state_ms >= p->no_rise_s * 1000.0f &&
                   in->cell_min_c < m->t_start_c + p->no_rise_c) {       /* 5.2 element open */
            m->faults |= BH_FLT_NO_RISE;
            bh_enter(m, BH_FAULT);
        }
        break;

    case BH_RUN_ON:                                                      /* 4.4 */
        if ((float)m->state_ms >= p->fan_run_on_s * 1000.0f) {
            bh_enter(m, BH_IDLE);
        }
        break;

    case BH_FAULT:                                                       /* 5.3 */
        if (in->fault_reset && in->tstat_ok) {
            m->faults = 0u;
            bh_enter(m, BH_IDLE);
        }
        break;

    default:
        bh_enter(m, BH_FAULT);
        break;
    }

    out->heater_cmd = (m->state == BH_HEAT);
    out->fan_cmd    = (m->state == BH_HEAT || m->state == BH_RUN_ON);
    out->state      = m->state;
    out->faults     = m->faults;
}
