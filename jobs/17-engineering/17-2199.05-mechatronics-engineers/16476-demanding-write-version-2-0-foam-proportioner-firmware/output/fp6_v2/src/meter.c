/* ------------------------------------------------------------------------
 * meter.c  -  water from the paddlewheel, concentrate from the crank magnets
 * --------------------------------------------------------------------- */
#include "fp6.h"

/* Any flow edge closer than this to the last good one is electrical noise.
 * SR-2465 scoped ignition noise 0.5 to 1.4 ms behind a real edge. Real edges
 * are 6.8 ms apart at 150 gpm and 4 ms at 250, so 2.5 ms sits clear of both. */
#define FLOW_BLANK_T   625u            /* 2.5 ms                           */
#define HALL_BLANK_T   2000u           /* 8 ms. Real edges 25 ms at 600 rpm */
#define FLOW_LOST_MS   1500u           /* 2.2 gpm, the slowest the wheel
                                          turns, is an edge every 0.95 s   */
#define FLOW_LOST_T    375000UL        /* same, in ticks                   */

/* Bench calibration, flow_bench.xlsx, "1.5 in tee", R. Ray 2025-11-18. Runs
 * at each flow pooled, run 20 left out (void, air in line). The wheel slips
 * by a fixed flow, so volume per pulse is a straight line against time per
 * pulse: straight-line interpolation in this form is good between points too. */
typedef struct { uint32_t t; uint16_t ugal; } cal_t;   /* ticks, ugal/pulse */
static const cal_t CAL[] = {
    {   1703, 17118 },                 /* 150.8 gpm  K 58.42               */
    {   3226, 17082 },                 /*  79.4      K 58.54               */
    {   6424, 17190 },                 /*  40.1      K 58.17               */
    {  13177, 17567 },                 /*  20.0      K 56.93               */
    {  22582, 18189 },                 /*  12.1      K 54.98               */
    {  35926, 19182 },                 /*   8.0      K 52.13               */
    {  64086, 21348 },                 /*   5.0      K 46.84               */
    { 134567, 26763 },                 /*   3.0      K 37.36               */
    { 180875, 30231 }                  /*   2.5      K 33.08               */
};
#define NCAL (sizeof CAL / sizeof CAL[0])

/* Pump displacement against speed, Halvorsen PD-1140, uL per revolution.
 * The maker gives nothing below 60 rpm because the valves do not seat. The
 * crank passes through there at each start and stop, so those edges have to
 * be worth something: half a stroke is ASSUMED. See the jug test in the note. */
static const uint16_t DISP[][2] = {
    { 60, 8600 }, { 100, 9100 }, { 200, 9500 }, { 400, 9600 }, { 600, 9300 }
};
#define DISP_SLOW 4300u

/* With the sensor rail off nobody sees the crank spin down. From the motor
 * time constant in hostsim.c; to be measured on a real pump.              */
#define COAST_MS  120u

static volatile uint16_t t1_hi;
static volatile bool     armed, flow_ref, hall_ref;
static volatile uint32_t flow_last, flow_sum;
static volatile uint8_t  flow_n, flow_p;       /* pulses, whole periods    */
static volatile uint32_t flow_ms;
static volatile uint32_t hall_last, hall_t, hall_ms;
static volatile uint8_t  hall_n, hall_cnt;

static uint16_t q;                             /* 0.01 gpm, smoothed       */
static uint16_t rpm;
static uint32_t frac_w, frac_f;                /* below one count          */
static uint32_t take_w, take_f;

/* ---- interrupt side -------------------------------------------------- */
/* 32-bit Timer1 time. If the counter has wrapped but the overflow interrupt
 * has not been served yet, a small count belongs to the next lap.         */
static uint32_t stamp(uint16_t lo)
{
    uint16_t hi = t1_hi;
    if (hal_t1_ovf_pending() && lo < 0x8000u) hi++;
    return ((uint32_t)hi << 16) | lo;
}

void app_isr_t1_ovf(void) { t1_hi++; }

void app_isr_flow(uint16_t icr)
{
    uint32_t now, dt;
    if (!armed) return;
    now = stamp(icr);
    dt  = now - flow_last;
    if (flow_ref && dt < FLOW_BLANK_T) return;
    flow_last = now;
    flow_ms   = app_ms();
    if (flow_ref && dt < FLOW_LOST_T) { flow_sum += dt; flow_p++; }
    else { flow_n = 0; flow_p = 0; flow_sum = 0; }   /* first edge after a stop */
    flow_ref = true;
    flow_n++;                          /* counted once a period is known   */
}

void app_isr_hall(void)
{
    uint32_t now, dt;
    if (!armed) return;
    now = stamp(hal_t1_now());
    dt  = now - hall_last;
    if (hall_ref && dt < HALL_BLANK_T) return;
    hall_t    = hall_ref ? dt : 0xFFFFFFFFUL;
    hall_last = now;
    hall_ref  = true;
    hall_ms   = app_ms();
    hall_n++;
    hall_cnt++;
}

void meter_disarm(void) { armed = false; flow_ref = false; hall_ref = false; }

/* ---- main side ------------------------------------------------------- */
void meter_init(void) { q = 0; rpm = 0; }

void meter_arm(void)
{
    uint8_t s = hal_irq_save();
    flow_ref = hall_ref = false;
    flow_n = flow_p = hall_n = 0;
    flow_sum = 0;
    flow_ms = app_ms();                /* hold the flow reading until an   */
    armed = true;                      /* edge comes or FLOW_LOST_MS is up */
    hal_irq_restore(s);
}

static uint16_t ugal_per_pulse(uint32_t t)
{
    uint8_t i = 1;
    uint32_t dt;
    uint16_t dv;
    if (t <= CAL[0].t) return CAL[0].ugal;
    if (t > 240000UL) t = 240000UL;    /* extrapolate to 0.96 s, 2.2 gpm   */
    while (i < NCAL - 1 && t > CAL[i].t) i++;
    dt = CAL[i].t - CAL[i-1].t;
    if (CAL[i].ugal < CAL[i-1].ugal) { /* only the top interval falls      */
        dv = CAL[i-1].ugal - CAL[i].ugal;
        return (uint16_t)(CAL[i-1].ugal - (t - CAL[i-1].t) * dv / dt);
    }
    dv = CAL[i].ugal - CAL[i-1].ugal;
    return (uint16_t)(CAL[i-1].ugal + (t - CAL[i-1].t) * dv / dt);
}

/* 60 s / (t * 4 us) * ugal, in 0.01 gpm = ugal * 1500 / t                 */
static uint16_t flow_from(uint32_t t) { return (uint16_t)(ugal_per_pulse(t) * 1500UL / t); }

static void add_water(uint32_t ugal)
{
    take_w += ugal;
    frac_w += ugal;
    while (frac_w >= 10000UL) { frac_w -= 10000UL; g_tot.life_w++; }
}

static void add_foam(uint32_t nl)
{
    take_f += nl;
    frac_f += nl;
    while (frac_f >= 1000000UL) { frac_f -= 1000000UL; g_tot.life_f++; }
}

static uint16_t disp_ul(uint16_t n)    /* uL per revolution at n rpm       */
{
    uint8_t i;
    if (n < DISP[0][0]) return DISP_SLOW;
    for (i = 1; i < 5; i++)
        if (n <= DISP[i][0]) {
            int32_t d = (int32_t)DISP[i][1] - DISP[i-1][1];
            return (uint16_t)(DISP[i-1][1] + d * (int32_t)(n - DISP[i-1][0]) / (int32_t)(DISP[i][0] - DISP[i-1][0]));
        }
    return DISP[4][1];
}

void meter_tally(void)
{
    uint8_t  s, n = 0, p, h;
    uint32_t sum = 0, ht;

    s = hal_irq_save();
    p = flow_p;
    if (p) { n = flow_n; sum = flow_sum; flow_n = 0; flow_p = 0; flow_sum = 0; }
    h = hall_n; ht = hall_t; hall_n = 0;
    hal_irq_restore(s);

    if (p) {
        uint32_t t = sum / p;
        uint16_t f = flow_from(t);
        add_water((uint32_t)n * ugal_per_pulse(t));
        if (q == 0) q = f;             /* smooth over about 40 ms, or two
                                          pulses when they are slow        */
        else q = (uint16_t)(q + ((int32_t)f - q) / (t > 12500u ? 2 : 4));
    }
    if (h) {
        /* four magnets: rpm = 60 s / (4 * t * 4 us)                       */
        rpm = ht >= 3750000UL ? 0 : (uint16_t)(3750000UL / ht);
        add_foam((uint32_t)h * disp_ul(rpm) * 250UL);
    }
}

void meter_tick(void)
{
    uint32_t age, fl, hl;
    uint8_t s;
    meter_tally();
    s = hal_irq_save(); fl = flow_ms; hl = hall_ms; hal_irq_restore(s);
    age = app_ms() - fl;
    if (age >= FLOW_LOST_MS) q = 0;
    else if (q && age > 20) {          /* overdue: flow can be no more than
                                          an edge right now would mean     */
        uint16_t f = flow_from(age * 250UL);
        if (f < q) q = f;
    }
    if (app_ms() - hl > 600) rpm = 0;
}

void meter_add_coast(void)
{
    /* nL in COAST_MS at the present speed: rpm/60 * uL * s                */
    if (rpm >= DISP[0][0]) add_foam((uint32_t)rpm * disp_ul(rpm) / 60u * COAST_MS);
    rpm = 0;
}

uint16_t meter_flow(void) { return q; }
uint16_t meter_rpm(void)  { return rpm; }
uint32_t meter_take_water(void) { uint32_t v = take_w; take_w = 0; return v; }
uint32_t meter_take_foam(void)  { uint32_t v = take_f; take_f = 0; return v; }
uint8_t  meter_hall_count(void) { return hall_cnt; }
uint32_t meter_hall_ms(void)
{
    uint8_t s = hal_irq_save();
    uint32_t v = hall_ms;
    hal_irq_restore(s);
    return v;
}
