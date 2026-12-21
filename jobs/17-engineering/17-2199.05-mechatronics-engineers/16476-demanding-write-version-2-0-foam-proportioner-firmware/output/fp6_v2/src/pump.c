/* ------------------------------------------------------------------------
 * pump.c  -  how much concentrate is owed, when to pump and how fast
 *
 * One running balance, "debt", in nL: water going past adds to it, Hall edges
 * take away from it. Everything is corrected through that balance, so nothing
 * is lost from one dose to the next.
 *
 *   demand 516 mL/min and up    pump runs steadily, speed follows demand and
 *                               leans on the debt
 *   demand below that           pump cannot go slower than 60 rpm, so it runs
 *                               at DOSE_RPM in doses, one every DOSE_GAL of
 *                               water but never two starts inside START_GAP
 *
 * A dose starts with half a dose owed and runs until the balance covers the
 * water to come before the next one. The average is right all the way through
 * and the first dose starts as soon as foam is switched on.
 * --------------------------------------------------------------------- */
#include "fp6.h"

/* Halvorsen PD-1140 issue 9                                               */
#define RPM_MIN        60u
#define RPM_MAX        590u            /* limit is 600, less control ripple */
#define LOAD_MV        1600            /* friction and load at 150 psi     */
#define BREAKAWAY_MV   3600            /* 3.0 V to break away, plus margin */
#define RAMP_MS        450u            /* 0.4 s or longer earns 12 starts  */
#define RPM_EASY       470u            /* up to here in one ramp, then 100
                                          rpm/s, so a lightly loaded pump is
                                          learned before it can overspeed  */
#define START_GAP_MS   5050u           /* 12 starts then span 60.6 s, so no
                                          60 s window can hold 13          */
#define AMPS_CONT_MA   18000u          /* continuous rating                */

#define DOSE_GAL_UGAL  4000000UL       /* 4 gal from dose to dose; MET-4
                                          allows 5                         */
#define DOSE_RPM       80u             /* slow, to spread the dose out, but
                                          a third above the valve limit    */
#define DOSE_RPM_WIDE  70u             /* slower still once START_GAP, not
                                          DOSE_GAL, sets the spacing: keeps
                                          bare water between doses under 5
                                          gal at any flow                  */
#define STEADY_ON      535u            /* mL/min, go to steady running     */
#define STEADY_OFF     516u            /* 60 rpm, the slowest allowed      */

#define STALL_MS       1500u           /* FLT-1                            */
#define RETRY_MS       5000u
#define RETRIES        3u

/* PD-1140 displacement table as delivery against speed                    */
static const uint16_t RATE[][2] = {    /* mL/min, rpm                      */
    { 516, 60 }, { 910, 100 }, { 1900, 200 }, { 3840, 400 }, { 5580, 600 }
};

static int32_t  debt;                  /* nL owed (+) or in hand (-)       */
static uint32_t gap;                   /* ugal since the last dose began   */
static uint32_t t_start;               /* ms, last motor start, 0 at reset */
static bool     on, turning, fresh, steady, fault, cap;
static uint8_t  hall0, stalls;
static uint32_t t_retry; static bool retry;
static int32_t  mv;                    /* present motor volts              */
static uint16_t nc, nc_ref;            /* speed asked for at this moment   */
static uint32_t t_steady;              /* since when that has been steady  */
static int16_t  trim;                  /* learned load, added to LOAD_MV   */
static uint8_t  trim_hall;
static uint32_t amps_f;                /* mA * 256, smoothed over 2.5 s    */
static int32_t  fold;                  /* volts taken off for over-current */

/* delivered ratio: last three buckets of concentrate and water            */
static uint32_t bf[4], bw[4], t_bucket;
static uint8_t  nb;

static uint16_t interp(const uint16_t t[][2], uint8_t n, uint16_t x, uint8_t a)
{
    uint8_t i = 1, b = a ^ 1u;
    if (x <= t[0][a]) return t[0][b];
    while (i < n - 1 && x > t[i][a]) i++;
    if (x >= t[i][a]) return t[i][b];
    return (uint16_t)(t[i-1][b] + (uint32_t)(x - t[i-1][a]) * (t[i][b] - t[i-1][b]) / (t[i][a] - t[i-1][a]));
}
static uint16_t rpm_for(uint16_t mlmin) { return interp(RATE, 5, mlmin, 0); }
static uint16_t rate_at(uint16_t rpm)   { return interp(RATE, 5, rpm, 1); }

void pump_init(void)
{
    hal_motor_duty(0);
    fresh = true;
}

void pump_fresh(void) { fresh = true; nb = 0; bf[0] = bw[0] = 0; }

/* From the power-fail interrupt: only the output. pump_stopped() follows. */
void pump_kill(void) { hal_motor_duty(0); }

void pump_stopped(void)
{
    hal_motor_duty(0);
    on = false;
    mv = 0;
}

void pump_clear_fault(void) { fault = false; stalls = 0; retry = false; }

/* bucket 0 is filling, 1..3 are complete                                  */
static void bucket_close(void)
{
    uint8_t i;
    for (i = 3; i; i--) { bf[i] = bf[i-1]; bw[i] = bw[i-1]; }
    bf[0] = bw[0] = 0;
    if (nb < 3) nb++;
    t_bucket = app_ms();
}

static void start(uint32_t dose)
{
    if (fresh) debt = (int32_t)(dose / 2);
    else if (!steady) bucket_close();
    if (fresh) { bf[0] = bw[0] = 0; nb = 0; t_bucket = app_ms(); }
    fresh = false; retry = false;
    on = true; turning = false;
    gap = 0;
    t_start = app_ms();
    hall0 = trim_hall = meter_hall_count();
    mv = 0; nc = 0;
}

void pump_tick(uint16_t vbat_mv, uint32_t water_ugal, uint32_t foam_nl, bool permit)
{
    uint32_t now = app_ms(), dose, period, lim, seen;
    uint16_t q = meter_flow(), demand, rate, n, top;
    int32_t  want, v;
    uint8_t  edges;

    /* Keep the long-run current inside the continuous rating by taking volts
     * off. 48.8 mA a count, tick 10 ms, so /256 is a 2.5 s average.       */
    amps_f += (on ? (uint32_t)hal_adc_motor() * 49u : 0u) - amps_f / 256u;
    if (amps_f / 256u > AMPS_CONT_MA) { if (fold < 8000) fold += 50; }
    else if (fold > 0) fold -= 10;

    /* ---- the balance ------------------------------------------------- */
    /* 1 ugal = 3785 nL, times ratio/1000. Good to 570,000 ugal a tick;
     * two pulses at 150 gpm are 34,000.                                   */
    if (permit) debt += (int32_t)(water_ugal * g_tot.ratio * 757u / 200u);
    debt -= (int32_t)foam_nl;
    if (gap < 100000000UL) gap += water_ugal;
    bf[0] += foam_nl / 1000u;
    bw[0] += water_ugal;

    demand = (uint16_t)((uint32_t)q * g_tot.ratio * 757u / 20000u);       /* mL/min */
    if (demand >= STEADY_ON) steady = true;
    else if (demand < STEADY_OFF) steady = false;

    /* Water one dose has to cover: DOSE_GAL, or what passes in START_GAP
     * when the flow is too high for that. 0.01 gpm for 1 ms is 1/6 ugal.  */
    period = (uint32_t)q * (START_GAP_MS / 6u);
    if (period < DOSE_GAL_UGAL) period = DOSE_GAL_UGAL;
    dose = period / 1000u * g_tot.ratio * 3785u;                          /* nL */

    /* Top speed is 590 rpm or whatever this battery gives.                */
    v   = (int32_t)vbat_mv - LOAD_MV - trim - fold;
    v   = v > 0 ? v * 56 / 1000 : 0;
    n   = v > (int32_t)RPM_MAX ? RPM_MAX : (uint16_t)v;
    top = n <= RPM_MIN ? 0 : rate_at(n);
    cap = permit && !fault && q && demand > (cap ? top - top / 50u : top);

    /* What cannot be delivered is forgotten, not saved up (SR-2437).      */
    lim = steady ? (uint32_t)demand * (cap ? 4000u : 25000u) : dose;      /* 0.25 s, 1.5 s */
    if (debt > (int32_t)lim) debt = (int32_t)lim;
    if (debt < -(int32_t)dose) debt = -(int32_t)dose;

    if (steady && now - t_bucket >= 5000u) bucket_close();

    /* ---- stop -------------------------------------------------------- */
    if (!permit || fault || q == 0) {
        if (on) pump_stopped();
        if (!permit) { stalls = 0; retry = false; }
        return;
    }

    if (!on) {
        bool due = fresh || steady || gap >= DOSE_GAL_UGAL;
        if (retry) due = (int32_t)(now - t_retry) >= 0;
        else if (!fresh && debt <= -(int32_t)(dose / 4)) due = false;
        if (!due || now - t_start < START_GAP_MS) return;
        start(dose);
    }

    /* ---- stall, FLT-1 ------------------------------------------------ */
    edges = (uint8_t)(meter_hall_count() - hall0);
    if (edges) turning = true;
    if (edges >= 10) stalls = 0;
    seen = turning ? meter_hall_ms() : t_start;
    if (now - seen >= STALL_MS && now - t_start >= STALL_MS) {
        pump_stopped();
        if (++stalls > RETRIES) { fault = true; return; }
        retry = true; t_retry = now + RETRY_MS;
        return;
    }

    /* ---- end of dose ------------------------------------------------- */
    /* Stop once this dose covers the water still to come before the next one
     * is due, so that one then starts with half a dose owed again.        */
    {
        uint32_t left = gap < period ? period - gap : 0;
        int32_t  stop = -(int32_t)(dose / 2);
        if (!steady) stop = (int32_t)(dose / 2) - (int32_t)(left / 1000u * g_tot.ratio * 3785u);
        if (debt <= stop) {
            pump_stopped();
            stalls = 0;
            return;
        }
    }

    /* ---- speed ------------------------------------------------------- */
    if (steady) {
        want = (int32_t)demand + debt / 33333;           /* clear it in 2 s */
        if (want < (int32_t)STEADY_OFF + 10) want = STEADY_OFF + 10;
        rate = want > 6000 ? 6000u : (uint16_t)want;
        n = rpm_for(rate);
        if (n > RPM_MAX) n = RPM_MAX;
    } else n = period > DOSE_GAL_UGAL ? DOSE_RPM_WIDE : DOSE_RPM;

    /* ---- volts ------------------------------------------------------- */
    {
        uint32_t t = now - t_start;
        if (t < RAMP_MS) nc = n < RPM_EASY ? n : RPM_EASY;
        else if (nc > n) nc = n;
        else if (nc < n) { nc += nc < RPM_EASY ? 12u : 1u; if (nc > n) nc = n; }
        v = (int32_t)nc * 1000 / 56 + LOAD_MV + trim;
        if (!turning && v < BREAKAWAY_MV) v = BREAKAWAY_MV;
        if (t < RAMP_MS) v = v * (int32_t)(t + 10u) / (int32_t)RAMP_MS;
        else if (!turning) v += (int32_t)(t - RAMP_MS) * 2;   /* thick concentrate: lean on it */
    }
    v -= fold;
    if (v < 0) v = 0;
    mv = v;

    /* Learn the real load from the crank, one step per edge, once settled.
     * The crank lags a change of speed. That is not load, so wait for it, but
     * "too fast" while still speeding up is real and counts at once.      */
    if (nc > nc_ref + 5u || nc + 5u < nc_ref) { nc_ref = nc; t_steady = now; }
    if (now - t_start > RAMP_MS + 300u && meter_hall_count() != trim_hall && meter_rpm()) {
        int32_t e = ((int32_t)nc - meter_rpm()) * 1000 / 56;
        if (mv < vbat_mv && fold == 0 && (now - t_steady > 300u || (nc < n && e < 0))) {
            e = trim + e / 16;
            trim = (int16_t)(e > 2000 ? 2000 : e < -1000 ? -1000 : e);
        }
        trim_hall = meter_hall_count();
    }

    v = mv * 255 / (vbat_mv ? vbat_mv : 1);
    hal_motor_duty(v > 255 ? 255 : v < 1 ? 1 : (uint8_t)v);
}

bool pump_fault(void)       { return fault; }
bool pump_at_capacity(void) { return cap; }
bool pump_cycling(void)     { return !steady && !fault && meter_flow(); }

uint8_t pump_delivered(void)
{
    uint32_t f = 0, w = 0, r;
    uint8_t i;
    if (nb == 0 || fault) return 0;    /* nothing measured yet             */
    for (i = 1; i <= nb; i++) { f += bf[i]; w += bw[i]; }
    w = w * 10u / 264u;                /* ugal * 3.785 = uL, over 100      */
    if (w == 0) return 0;
    r = (f * 100u + w / 2) / w;        /* uL over uL, in 0.01 percent      */
    return r > 255 ? 255 : (uint8_t)r;
}
