/* ------------------------------------------------------------------------
 * load_mgr_v2.c   Electrical load manager, S149 production logic (v2.1)
 * Brightmoor Rescue Body Co.   Electrical & Controls
 *
 * 2026-07-08  T. Garrett   moved onto the rev 3.0 interface and the S153
 *                          channel map so it builds on the bench. Logic and
 *                          numbers are as shipped on S149. For comparison
 *                          only, not for S153.
 * 2023-02-14  T. Garrett   v2.1 status byte
 * 2022-05-03  C. Johnston  shed level 12.6 -> 12.8 (SB-22-07)
 * 2021-09-30  T. Garrett   v2.0
 * ------------------------------------------------------------------------ */
#include "load_mgr.h"

#define V_SHED          12.8f
#define V_RESTORE       13.2f
#define T_SHED          30u     /* 3 s  */
#define T_RESTORE       50u     /* 5 s  */
#define FI_RPM          900u

static const uint8_t shed_list[] = { 21u, 13u, 22u, 18u, 14u, 19u, 17u, 16u, 20u };
#define N_SHED ((uint8_t)(sizeof shed_list / sizeof shed_list[0]))

static uint8_t  level;          /* how far down shed_list we are */
static uint16_t lo_cnt;
static uint16_t hi_cnt;

void lm_init(void)
{
    level  = 0u;
    lo_cnt = 0u;
    hi_cnt = 0u;
}

void lm_step(const lm_in_t *in, lm_out_t *out)
{
    uint32_t off = 0u;
    uint8_t  i;

    if (in->v_stud < V_SHED) { lo_cnt++; } else { lo_cnt = 0u; }
    if (in->v_stud > V_RESTORE) { hi_cnt++; } else { hi_cnt = 0u; }

    if ((lo_cnt >= T_SHED) && (level < N_SHED)) {
        level++;
        lo_cnt = 0u;
    }
    if ((hi_cnt >= T_RESTORE) && (level > 0u)) {
        level--;
        hi_cnt = 0u;
    }

    for (i = 0u; i < level; i++) {
        off |= LM_CH(shed_list[i]);
    }

    out->out_en = in->req & ~off;
    out->fi_req = in->in_park && in->park_brake && !in->svc_brake
                  && (in->eng_state == LM_ENG_RUN);
    out->fi_rpm = FI_RPM;
    out->status = (level > 0u) ? LM_ST_SHEDDING
                               : (out->fi_req ? LM_ST_FAST_IDLE : LM_ST_NORMAL);
    out->alarm  = false;
    out->faults = 0u;
}
