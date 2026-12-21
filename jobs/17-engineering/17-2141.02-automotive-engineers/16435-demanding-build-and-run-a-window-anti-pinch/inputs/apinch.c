/* ------------------------------------------------------------------
 * apinch.c    Express-up obstruction detection
 * Crabtree Regulator Works, Raleigh NC
 * SW 0.9.4   target: 8 MHz HCS08, 1 ms task + hall capture ISR
 *
 * Detection principle: motor speed from the hall period, normalised to
 * 13.5 V, compared with a slow reference of itself. A drop larger than
 * the threshold for N_CONF edges in a row is an obstruction.
 * ------------------------------------------------------------------ */
#include "apinch.h"
#include "apinch_cal.h"

#define RPM_PER_TICK   7500000UL      /* 60 s / 8 us, one full rev      */
#define V_NOM_MV       13500UL

AP_Cal_t AP_Cal = {
    AP_THR_RUN, AP_THR_SEAL, AP_SEAL_CNT, AP_INHIBIT_CNT,
    AP_N_CONF, AP_BLANK_EDGES, AP_REF_SHIFT, AP_VF_SHIFT,
    AP_REV_CNT, AP_STALL_MS, AP_DEAD_MS, AP_ZERO_WINDOW
};

static AP_State_t s_state;
static AP_Event_t s_event;
static int16_t    s_pos;              /* counts below top reference     */
static int16_t    s_rev_target;
static uint16_t   s_t1, s_t2;         /* last two captures              */
static uint8_t    s_edges;            /* edges since motor start, sat.  */
static uint8_t    s_hits;
static uint16_t   s_rpm_n;
static uint32_t   s_ref_q8;           /* reference, rpm * 256           */
static uint32_t   s_vf_q8;            /* filtered supply, mV * 256      */
static uint16_t   s_noedge_ms;
static uint16_t   s_dead_ms;
static uint8_t    s_up, s_dn;

void AP_Init(uint16_t vbat_mV)
{
    s_state = AP_IDLE;  s_event = AP_EVT_NONE;
    s_pos = 0;  s_rev_target = 0;
    s_t1 = s_t2 = 0;  s_edges = 0;  s_hits = 0;
    s_rpm_n = 0;  s_ref_q8 = 0;
    s_vf_q8 = (uint32_t)vbat_mV << 8;
    s_noedge_ms = 0;  s_dead_ms = 0;
    s_up = s_dn = 0;
}

void AP_RequestUp(void)
{
    if (s_state != AP_IDLE) return;
    s_state = AP_UP;  s_event = AP_EVT_NONE;
    s_edges = 0;  s_hits = 0;  s_noedge_ms = 0;
    s_up = 1;  s_dn = 0;
}

static void start_reversal(AP_Event_t why)
{
    s_event = why;
    s_up = 0;  s_dn = 0;
    s_dead_ms = AP_Cal.dead_ms;
    s_rev_target = (int16_t)(s_pos + AP_Cal.rev_cnt);
    s_state = AP_DEAD;
}

void AP_HallEdgeISR(uint16_t tcap)
{
    uint16_t per, thr;
    uint32_t rpm;
    int32_t  err;

    s_noedge_ms = 0;

    /* single hall: direction is taken from the last drive command */
    if (s_state == AP_DOWN) s_pos++;
    else                    s_pos--;

    /* period over two edges = one full rev, so magnet duty cancels */
    per  = (uint16_t)(tcap - s_t2);
    s_t2 = s_t1;
    s_t1 = tcap;
    if (s_edges < 255u) s_edges++;
    if (s_edges < 3u || per == 0u) return;

    rpm = RPM_PER_TICK / per;
    rpm = rpm * V_NOM_MV / (s_vf_q8 >> 8);
    if (rpm > 20000UL) rpm = 20000UL;
    s_rpm_n = (uint16_t)rpm;

    if (s_state != AP_UP) return;

    if (s_edges <= AP_Cal.blank_edges) {
        s_ref_q8 = rpm << 8;                    /* seed the reference */
        return;
    }

    thr = (s_pos <= AP_Cal.seal_cnt) ? AP_Cal.thr_seal : AP_Cal.thr_run;

    if ((s_ref_q8 >> 8) > rpm + thr && s_pos > AP_Cal.inhibit_cnt) {
        if (++s_hits >= AP_Cal.n_conf) {
            start_reversal(AP_EVT_PINCH);
            return;
        }
    } else {
        s_hits = 0;
    }

    err = (int32_t)(rpm << 8) - (int32_t)s_ref_q8;
    s_ref_q8 = (uint32_t)((int32_t)s_ref_q8 + err / (1L << AP_Cal.ref_shift));
}

void AP_Task1ms(uint16_t vbat_mV)
{
    int32_t e = (int32_t)((uint32_t)vbat_mV << 8) - (int32_t)s_vf_q8;
    s_vf_q8 = (uint32_t)((int32_t)s_vf_q8 + e / (1L << AP_Cal.vf_shift));

    if (s_noedge_ms < 60000u) s_noedge_ms++;

    switch (s_state) {
    case AP_UP:
        if (s_noedge_ms >= AP_Cal.stall_ms) {
            if (s_pos <= AP_Cal.zero_window) {
                s_up = 0;                       /* closed: drop drive */
                s_pos = 0;                      /* and re-zero        */
                s_event = AP_EVT_CLOSED;
                s_state = AP_IDLE;
            } else {
                start_reversal(AP_EVT_STALL_MID);
            }
        }
        break;

    case AP_DEAD:
        if (s_dead_ms > 0u) s_dead_ms--;
        if (s_dead_ms == 0u) {
            s_edges = 0;  s_noedge_ms = 0;
            s_dn = 1;
            s_state = AP_DOWN;
        }
        break;

    case AP_DOWN:
        if (s_pos >= s_rev_target || s_noedge_ms >= AP_Cal.stall_ms) {
            s_dn = 0;
            s_event = AP_EVT_REV_DONE;
            s_state = AP_IDLE;
        }
        break;

    default:
        break;
    }
}

uint8_t    AP_RelayUp(void)      { return s_up; }
uint8_t    AP_RelayDown(void)    { return s_dn; }
int16_t    AP_GetPos(void)       { return s_pos; }
void       AP_SetPos(int16_t c)  { s_pos = c; }
uint16_t   AP_GetRpmN(void)      { return s_rpm_n; }
uint16_t   AP_GetRef(void)       { return (uint16_t)(s_ref_q8 >> 8); }
AP_State_t AP_GetState(void)     { return s_state; }
AP_Event_t AP_GetLastEvent(void) { return s_event; }
