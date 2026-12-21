/*----------------------------------------------------------------------------
 * fan_ctl.c   Fan speed control, electronic viscous fan drive
 * CF650 / Norvane EFD-660                    Module FCTL, chassis ECU (CEC2)
 *
 * Interface: fan_ctl.h (2026-06-02). Calibration: fan_ctl_cal.h.
 * Behavior:  VC-CF650-117 rev B, request curves r3, Norvane IS-2207 rev 4.
 *
 * One step:
 *   1 signals   hold the last good value, declare lost after 2 s, back after 5 s
 *   2 mode      off / purge / closed loop / open loop / failsafe
 *   3 request   five requests, highest wins, substitutes for lost signals
 *   4 set-point stay out of the slip heat range, reach limits, slew
 *   5 duty      PI on fan speed, or steady map, then one rate limiter for all
 *
 * The drive is reverse acting: more duty = slower fan.
 *--------------------------------------------------------------------------*/
#include <math.h>
#include <stdbool.h>
#include <stdint.h>

#include "fan_ctl.h"
#include "fan_ctl_cal.h"

/*---- Types and state ------------------------------------------------------*/

typedef struct
{
    float    val;           /* last good value                               */
    uint16_t bad_ticks;     /* consecutive steps with ok false               */
    uint16_t good_ticks;    /* consecutive steps with ok true while lost     */
    bool     lost;
} Signal_t;

typedef struct
{
    Signal_t eng;
    Signal_t coolant;
    Signal_t imt;
    Signal_t trans;
    Signal_t ac;
    Signal_t ret;
    Signal_t fan;

    float    coolant_h;     /* readings after the rising/falling rule        */
    float    imt_h;
    float    trans_h;
    float    ac_h;

    float    fan_filt_rpm;  /* fan speed for the loop, sensor noise taken off */

    uint16_t ret_on_ticks;
    uint16_t ret_off_ticks;
    bool     ret_full_fan;

    FanCtl_Mode_t mode;
    uint16_t purge_ticks;
    bool     purge_due;     /* engine has been off, purge not finished       */

    float    sp_rpm;
    bool     slip_above;    /* request has been above the slip heat range    */

    float    base_duty;     /* integrator, carried as a duty                 */
    float    nin_prev_rpm;
    float    duty_pct;      /* last output                                   */
} FanCtl_State_t;

static FanCtl_State_t S;

/*---- Small helpers --------------------------------------------------------*/

static float clampf(float x, float lo, float hi)
{
    return fminf(fmaxf(x, lo), hi);
}

/* Move from 'from' toward 'to' by at most up / down. */
static float slewf(float from, float to, float up, float down)
{
    return clampf(to, from - down, from + up);
}

/* Straight line between points, end values held. x[] ascending. */
static float interp1(const float x[], const float y[], uint16_t n, float xq)
{
    uint16_t i = 1u;

    if (xq <= x[0])      { return y[0]; }
    if (xq >= x[n - 1u]) { return y[n - 1u]; }
    while (xq > x[i])    { i++; }
    return y[i - 1u] + ((y[i] - y[i - 1u]) * ((xq - x[i - 1u]) / (x[i] - x[i - 1u])));
}

static void signal_init(Signal_t *s, float val)
{
    s->val        = val;
    s->bad_ticks  = 0u;
    s->good_ticks = 0u;
    s->lost       = false;
}

/* val is read only when ok is true; otherwise it is not defined. */
static void signal_update(Signal_t *s, float val, bool ok)
{
    if (ok)
    {
        s->val       = val;
        s->bad_ticks = 0u;
        if (s->lost)
        {
            s->good_ticks++;
            if (s->good_ticks >= CAL_T_BACK)
            {
                s->lost       = false;
                s->good_ticks = 0u;
            }
        }
    }
    else
    {
        s->good_ticks = 0u;
        if (s->bad_ticks < CAL_T_LOST) { s->bad_ticks++; }
        if (s->bad_ticks >= CAL_T_LOST) { s->lost = true; }
    }
}

/* Rising / falling rule. The returned value follows a rising reading exactly
 * and a falling one 'width' higher, which is the same as moving the curve
 * 'width' lower. In between it stays put, so one-count flips do nothing. */
static float hyst(float held, float reading, float width)
{
    return clampf(held, reading, reading + width);
}

/* Light first-order filter, so sensor noise does not work the valve. Starts
 * afresh on the first reading after a loss. While a reading is only being held
 * the filter holds too. */
static void fan_filter_update(void)
{
    if (S.fan.bad_ticks == 0u)
    {
        if (S.fan.lost) { S.fan_filt_rpm = S.fan.val; }
        else
        {
            S.fan_filt_rpm += (FAN_CTL_DT_S / (CAL_T_FAN_FILT_S + FAN_CTL_DT_S))
                            * (S.fan.val - S.fan_filt_rpm);
        }
    }
}

/*---- Drive steady map -----------------------------------------------------*/

/* Steady fan speed in one duty row at this input speed. Below the first
 * column the slip ratio of that column is kept. */
static float map_row(uint16_t row, float nin)
{
    if (nin < CAL_NIN_RPM[0])
    {
        return CAL_MAP_FAN_RPM[row][0] * (nin / CAL_NIN_RPM[0]);
    }
    return interp1(CAL_NIN_RPM, CAL_MAP_FAN_RPM[row], CAL_N_NIN, nin);
}

static float reach_max(float nin) { return map_row(0u, nin); }
static float reach_min(float nin) { return map_row(CAL_N_DUTY - 1u, nin); }

/* Duty that gives this steady fan speed at this input speed. */
static float map_duty(float fan, float nin)
{
    uint16_t i;
    float    n_hi = map_row(0u, nin);          /* speed at the lower duty */

    if (fan >= n_hi) { return CAL_MAP_DUTY[0]; }
    for (i = 1u; i < CAL_N_DUTY; i++)
    {
        const float n_lo = map_row(i, nin);
        if (fan >= n_lo)
        {
            return CAL_MAP_DUTY[i - 1u]
                 + ((CAL_MAP_DUTY[i] - CAL_MAP_DUTY[i - 1u]) * ((n_hi - fan) / (n_hi - n_lo)));
        }
        n_hi = n_lo;
    }
    return CAL_MAP_DUTY[CAL_N_DUTY - 1u];
}

/*---- Slip heat range ------------------------------------------------------*/

/* Fan speeds where C*N^2*(Nin-N) equals the limit: the two positive roots of
 * N^3 - Nin*N^2 + K = 0 with K = limit/C, in closed form. Returns false when
 * the limit cannot be reached at this input speed. */
static bool slip_range(float nin, float *bottom, float *top)
{
    const float third_turn = 2.0943951f;       /* 2*pi/3, rad */
    const float k  = CAL_SLIP_LIMIT_KW / CAL_SLIP_C_KW_RPM3;
    const float n3 = nin / 3.0f;
    float c;
    float phi;

    if ((4.0f * n3 * n3 * n3) <= k) { return false; }   /* peak, at N = 2/3 Nin */

    c       = 1.0f - (k / (2.0f * n3 * n3 * n3));
    phi     = acosf(clampf(c, -1.0f, 1.0f)) / 3.0f;
    *top    = n3 * (1.0f + (2.0f * cosf(phi)));
    *bottom = n3 * (1.0f + (2.0f * cosf(phi - third_turn)));
    return true;
}

/*---- 2 Mode ---------------------------------------------------------------*/

static FanCtl_Mode_t next_mode(void)
{
    const FanCtl_Mode_t run = S.fan.lost ? FAN_MODE_OPEN_LOOP : FAN_MODE_CLOSED_LOOP;
    FanCtl_Mode_t m = S.mode;

    if (S.eng.lost) { return FAN_MODE_FAILSAFE; }

    if (S.eng.val < CAL_ENG_OFF_RPM)
    {
        S.purge_due = true;
        return FAN_MODE_OFF;
    }

    if (m == FAN_MODE_FAILSAFE)
    {
        /* Engine speed is back. A purge still owed starts from Off. */
        m = S.purge_due ? FAN_MODE_OFF : run;
    }

    if (m == FAN_MODE_OFF)
    {
        if (S.eng.val < CAL_ENG_RUN_RPM) { return FAN_MODE_OFF; }
        m = FAN_MODE_PURGE;
        S.purge_ticks = 0u;
    }

    if (m == FAN_MODE_PURGE)
    {
        const bool hot = (S.coolant.val >= CAL_PURGE_END_COOLANT_C)
                      || ((!S.imt.lost) && (S.imt.val >= CAL_PURGE_END_IMT_C));

        if ((S.purge_ticks < CAL_T_PURGE) && (!hot) && (!S.coolant.lost))
        {
            S.purge_ticks++;
            return FAN_MODE_PURGE;
        }
        S.purge_due = false;
    }

    return run;
}

/*---- 3 Request ------------------------------------------------------------*/

static void retarder_update(void)
{
    if (S.ret.lost)
    {
        S.ret_on_ticks  = 0u;
        S.ret_off_ticks = 0u;
        S.ret_full_fan  = false;
        return;
    }

    if (S.ret.val >= CAL_RET_ON_PCT)
    {
        if (S.ret_on_ticks < CAL_T_RET_ON) { S.ret_on_ticks++; }
    }
    else
    {
        S.ret_on_ticks = 0u;
    }

    if (S.ret.val < CAL_RET_OFF_PCT)
    {
        if (S.ret_off_ticks < CAL_T_RET_OFF) { S.ret_off_ticks++; }
    }
    else
    {
        S.ret_off_ticks = 0u;
    }

    if (S.ret_on_ticks >= CAL_T_RET_ON)        { S.ret_full_fan = true; }
    else if (S.ret_off_ticks >= CAL_T_RET_OFF) { S.ret_full_fan = false; }
    else                                       { /* keep */ }
}

static void take_higher(float rpm, FanCtl_Source_t src, float *req, FanCtl_Source_t *win)
{
    if (rpm > *req)
    {
        *req = rpm;
        *win = src;
    }
}

static float winning_request(float full_rpm, bool comp_on, FanCtl_Source_t *win)
{
    float req = 0.0f;

    *win = FAN_SRC_NONE;

    S.coolant_h = hyst(S.coolant_h, S.coolant.val, CAL_HYST_TEMP_C);
    S.imt_h     = hyst(S.imt_h,     S.imt.val,     CAL_HYST_TEMP_C);
    S.trans_h   = hyst(S.trans_h,   S.trans.val,   CAL_HYST_TEMP_C);
    S.ac_h      = hyst(S.ac_h,      S.ac.val,      CAL_HYST_AC_KPA);
    retarder_update();

    if (S.coolant.lost) { take_higher(full_rpm, FAN_SRC_DEFAULT, &req, win); }
    else { take_higher(interp1(CAL_COOLANT_C, CAL_COOLANT_RPM, CAL_N_COOLANT, S.coolant_h),
                       FAN_SRC_COOLANT, &req, win); }

    if (S.imt.lost) { take_higher(CAL_SUB_IMT_RPM, FAN_SRC_DEFAULT, &req, win); }
    else { take_higher(interp1(CAL_IMT_C, CAL_IMT_RPM, CAL_N_IMT, S.imt_h),
                       FAN_SRC_IMT, &req, win); }

    if (S.trans.lost) { take_higher(CAL_SUB_TRANS_RPM, FAN_SRC_DEFAULT, &req, win); }
    else { take_higher(interp1(CAL_TRANS_C, CAL_TRANS_RPM, CAL_N_TRANS, S.trans_h),
                       FAN_SRC_TRANS_OIL, &req, win); }

    if (comp_on)
    {
        if (S.ac.lost) { take_higher(CAL_SUB_AC_RPM, FAN_SRC_DEFAULT, &req, win); }
        else { take_higher(interp1(CAL_AC_KPA, CAL_AC_RPM, CAL_N_AC, S.ac_h),
                           FAN_SRC_AC, &req, win); }
    }

    if (S.ret_full_fan) { take_higher(full_rpm, FAN_SRC_RETARDER, &req, win); }

    return req;
}

/*---- 4 Set-point ----------------------------------------------------------*/

/* Where the set-point should come to rest for this request. */
static float rest_target(float req, float nin, float rmin, float rmax)
{
    float target = req;
    float bottom;
    float top;

    if (slip_range(nin, &bottom, &top))
    {
        if (req > bottom)                                 { S.slip_above = true; }
        else if (req <= (bottom - CAL_SLIP_RELEASE_RPM))  { S.slip_above = false; }
        else                                              { /* keep */ }

        if (S.slip_above) { target = fmaxf(req, top + CAL_SLIP_TOP_MARGIN_RPM); }
    }
    else
    {
        S.slip_above = false;
    }

    return clampf(target, rmin, rmax);
}

/*---- 5 Duty ---------------------------------------------------------------*/

static float closed_loop_duty(float sp, float nin)
{
    const float kp  = interp1(CAL_NIN_RPM, CAL_KP, CAL_N_NIN, nin);
    const float ki  = interp1(CAL_NIN_RPM, CAL_KI, CAL_N_NIN, nin);
    const float err = sp - S.fan_filt_rpm;
    const float dut = CAL_DUTY_RATE * FAN_CTL_DT_S;
    float step;
    float raw;
    float lo;
    float hi;

    /* Input speed moved: shift the duty by what the steady map says is needed
     * to keep this fan speed, without waiting for the error to build. */
    S.base_duty += map_duty(sp, nin) - map_duty(sp, S.nin_prev_rpm);

    /* Integrate, unless the reading is only being held, or the duty is at a
     * range or rate limit and this step would push it further in. */
    step = (S.fan.bad_ticks == 0u) ? (-ki * err * FAN_CTL_DT_S) : 0.0f;
    raw  = (S.base_duty + step) - (kp * err);
    hi   = fminf(CAL_DUTY_RELEASED, S.duty_pct + dut);
    lo   = fmaxf(CAL_DUTY_ENGAGED,  S.duty_pct - dut);
    if (((raw > hi) && (step > 0.0f)) || ((raw < lo) && (step < 0.0f))) { step = 0.0f; }

    S.base_duty = clampf(S.base_duty + step, CAL_DUTY_ENGAGED, CAL_DUTY_RELEASED);
    return clampf(S.base_duty - (kp * err), CAL_DUTY_ENGAGED, CAL_DUTY_RELEASED);
}

/* The one place the output moves. Never faster than the valve allows. The only
 * jumps are between 0 and 5 %, because the card reads an open coil there. */
static float limit_duty(float want)
{
    const float step = CAL_DUTY_RATE * FAN_CTL_DT_S;
    float duty;

    if (want >= CAL_DUTY_MIN)
    {
        duty = (S.duty_pct < CAL_DUTY_MIN) ? CAL_DUTY_MIN
                                           : slewf(S.duty_pct, want, step, step);
    }
    else
    {
        duty = (S.duty_pct <= CAL_DUTY_MIN) ? CAL_DUTY_OFF
                                            : fmaxf(CAL_DUTY_MIN, S.duty_pct - step);
    }
    return duty;
}

/*---- Public ---------------------------------------------------------------*/

void FanCtl_Init(void)
{
    signal_init(&S.eng,     0.0f);
    signal_init(&S.coolant, CAL_INIT_TEMP_C);
    signal_init(&S.imt,     CAL_INIT_TEMP_C);
    signal_init(&S.trans,   CAL_INIT_TEMP_C);
    signal_init(&S.ac,      CAL_INIT_AC_KPA);
    signal_init(&S.ret,     0.0f);
    signal_init(&S.fan,     0.0f);

    S.coolant_h = CAL_INIT_TEMP_C;
    S.imt_h     = CAL_INIT_TEMP_C;
    S.trans_h   = CAL_INIT_TEMP_C;
    S.ac_h      = CAL_INIT_AC_KPA;

    S.fan_filt_rpm = 0.0f;

    S.ret_on_ticks  = 0u;
    S.ret_off_ticks = 0u;
    S.ret_full_fan  = false;

    S.mode        = FAN_MODE_OFF;
    S.purge_ticks = 0u;
    S.purge_due   = true;

    S.sp_rpm       = 0.0f;
    S.slip_above   = false;
    S.base_duty    = 0.0f;
    S.nin_prev_rpm = 0.0f;
    S.duty_pct     = CAL_DUTY_OFF;
}

void FanCtl_Step(const FanCtl_In_t *in, FanCtl_Out_t *out)
{
    const FanCtl_Mode_t mode_prev = S.mode;
    FanCtl_Source_t source;
    float nin;
    float rmin;
    float rmax;
    float req;
    float want;

    /* 1 signals */
    signal_update(&S.eng,     in->eng_rpm,      in->eng_rpm_ok);
    signal_update(&S.coolant, in->coolant_C,    in->coolant_ok);
    signal_update(&S.imt,     in->imt_C,        in->imt_ok);
    signal_update(&S.trans,   in->trans_oil_C,  in->trans_oil_ok);
    signal_update(&S.ac,      in->ac_head_kPa,  in->ac_head_ok);
    signal_update(&S.ret,     in->retarder_pct, in->retarder_ok);
    signal_update(&S.fan,     in->fan_rpm,      in->fan_rpm_ok);
    fan_filter_update();

    nin  = CAL_PULLEY_RATIO * S.eng.val;
    rmin = reach_min(nin);
    rmax = reach_max(nin);

    /* 2 mode */
    S.mode = next_mode();

    /* 3 request */
    req = winning_request(rmax, in->ac_comp_on, &source);

    if ((S.mode == FAN_MODE_CLOSED_LOOP) || (S.mode == FAN_MODE_OPEN_LOOP))
    {
        const bool entering = (mode_prev != FAN_MODE_CLOSED_LOOP)
                           && (mode_prev != FAN_MODE_OPEN_LOOP);
        float target;

        /* 4 set-point */
        if (entering)
        {
            /* Start from where the fan is. Without a reading: pumped out
             * after a purge, fully engaged after failsafe. */
            if (!S.fan.lost)                          { S.sp_rpm = S.fan_filt_rpm; }
            else if (mode_prev == FAN_MODE_FAILSAFE)  { S.sp_rpm = rmax; }
            else                                      { S.sp_rpm = rmin; }
            S.sp_rpm       = clampf(S.sp_rpm, rmin, rmax);
            S.slip_above   = false;
            S.base_duty    = map_duty(S.sp_rpm, nin);
            S.nin_prev_rpm = nin;
        }

        target   = rest_target(req, nin, rmin, rmax);
        S.sp_rpm = slewf(S.sp_rpm, target, CAL_SP_UP_RPM_S * FAN_CTL_DT_S,
                                           CAL_SP_DOWN_RPM_S * FAN_CTL_DT_S);
        /* Reach comes before slew when input speed moves the limits. */
        S.sp_rpm = clampf(S.sp_rpm, rmin, rmax);

        /* 5 duty */
        if ((target <= rmin) && (S.sp_rpm <= (rmin + CAL_SP_END_BAND_RPM)))
        {
            want        = CAL_DUTY_RELEASED;      /* no request: drive released */
            S.base_duty = want;
        }
        else if ((target >= rmax) && (S.sp_rpm >= (rmax - CAL_SP_END_BAND_RPM)))
        {
            want        = CAL_DUTY_ENGAGED;       /* full fan */
            S.base_duty = want;
        }
        else if (S.mode == FAN_MODE_OPEN_LOOP)
        {
            want        = map_duty(S.sp_rpm, nin);
            S.base_duty = want;
        }
        else
        {
            if (mode_prev == FAN_MODE_OPEN_LOOP)
            {
                /* Feedback is back: set the integrator so the duty carries on
                 * from its present value. */
                S.base_duty = S.duty_pct
                            + (interp1(CAL_NIN_RPM, CAL_KP, CAL_N_NIN, nin)
                               * (S.sp_rpm - S.fan_filt_rpm));
            }
            want = closed_loop_duty(S.sp_rpm, nin);
        }
        S.nin_prev_rpm = nin;
    }
    else
    {
        S.sp_rpm     = 0.0f;                      /* no set-point in use */
        S.slip_above = false;
        S.base_duty  = 0.0f;                      /* integrator cleared */
        if (S.mode == FAN_MODE_PURGE)         { want = CAL_DUTY_PURGE; }
        else if (S.mode == FAN_MODE_FAILSAFE) { want = CAL_DUTY_FAILSAFE; }
        else                                  { want = CAL_DUTY_OFF; }
    }

    S.duty_pct = limit_duty(want);

    out->duty_pct    = S.duty_pct;
    out->fan_req_rpm = req;
    out->fan_sp_rpm  = S.sp_rpm;
    out->source      = source;
    out->mode        = S.mode;
}
