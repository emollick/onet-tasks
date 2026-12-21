/* ------------------------------------------------------------------------
 * app.c  -  FP-6 firmware 2.0: start-up, schedule, power fail, keys
 *
 * The main loop never waits. One pass: watchdog, power fail, one EEPROM step,
 * then every 10 ms meter and pump, and every 200 ms a frame to the display.
 * --------------------------------------------------------------------- */
#include "fp6.h"

#define TICK_MS        10u
#define FRAME_MS       200u            /* DSP-1                            */
#define SAVE_MS        60000UL         /* routine save while water runs    */
#define LOW_MS         3000u           /* FLT-2                            */
#define LOW_NL         300000000UL     /* 300 mL                           */

#define PF_CLEAR_MS    10u             /* PFAIL# high this long = over     */
#define PUMP_HOLD_MS   3000u           /* pump stays off after a dip, so it
                                          is not pulling on the starter    */
/* A dip is an engine start if the battery was healthy 20 ms before it, and
 * 30 to 40 ms in is still there and no longer falling. A pulled cable is still
 * falling or reads nothing; a battery going flat was not healthy before.  */
#define CRANK_WAS_MV   9000u
#define CRANK_MIN_MV   4000u
#define CRANK_LOOK_MS  30u
#define CRANK_STEP_MS  10u
#define CRANK_FALL_MV  60u

static volatile uint32_t ms;
static volatile bool     pf_irq;

static bool     pf, pf_crank, pf_marked, pf_saving;
static uint32_t pf_low_ms, hold_until;
static uint32_t look_ms;
static uint16_t look_mv;
static uint16_t vbat, vb1, vb2;        /* mV now, 10 and 20 ms ago         */
static uint32_t t_tick, t_frame, t_save;
static uint32_t saved_w, saved_f;
static bool     low, low_stop;
static uint32_t low_ms, high_ms, low_left;

uint32_t app_ms(void)
{
    uint8_t s = hal_irq_save();
    uint32_t v = ms;
    hal_irq_restore(s);
    return v;
}

void app_isr_tick(void) { ms++; }

/* Battery under 7.9 V. The capacitor may have as little as 37 ms in it, so
 * take everything off it here. The save itself is done by the main loop.  */
static void shed(void)
{
    pump_kill();
    meter_disarm();
    hal_sensor_rail(false);
    hal_led(false);
    link_abort();
}

void app_isr_pfail(void) { pf_irq = true; shed(); }

static uint16_t read_vbat(void) { return (uint16_t)((uint32_t)hal_adc_vbat() * 1953u / 100u); }

static void power_task(void)
{
    uint32_t now = app_ms();
    uint8_t s;
    bool hit;

    s = hal_irq_save(); hit = pf_irq; pf_irq = false; hal_irq_restore(s);
    if (hal_pfail()) hit = true;

    if (hit) {
        pf_low_ms = now;
        if (!pf) {
            pf = true; pf_marked = false;
            pf_crank = vb2 >= CRANK_WAS_MV;
            /* Again: the interrupt may have landed just before the loop
             * below switched something back on.                           */
            s = hal_irq_save(); shed(); hal_irq_restore(s);
            meter_tally();
            meter_add_coast();
            pump_stopped();
            store_pfail();
            pf_saving = true;
            look_ms = now + CRANK_LOOK_MS; look_mv = 0xFFFFu;
        } else if (pf_crank && !pf_marked && (int32_t)(now - look_ms) >= 0 && store_idle()) {
            uint16_t v = read_vbat();
            if (v >= CRANK_MIN_MV && look_mv != 0xFFFFu && v + CRANK_FALL_MV >= look_mv) {
                if (g_tot.foam_on) store_mark_resume();
                pf_marked = true;
            }
            look_mv = v; look_ms = now + CRANK_STEP_MS;
        }
    } else if (pf && now - pf_low_ms >= PF_CLEAR_MS) {
        pf = false;
        store_pfail_end();
        hold_until = now + PUMP_HOLD_MS;
        pump_fresh();                  /* MEM-5: a dose as soon as it may */
        hal_sensor_rail(true);
        meter_arm();
    }
}

static void low_foam_task(uint32_t now, uint32_t foam_nl)
{
    if (hal_low_foam()) high_ms = now; else low_ms = now;
    if (!low && now - low_ms >= LOW_MS) { low = true; low_left = LOW_NL; }
    if (low && !low_stop && now - high_ms >= LOW_MS) low = false;      /* refilled */
    if (low && !low_stop && g_tot.foam_on) {
        if (foam_nl >= low_left) low_stop = true;
        else low_left -= foam_nl;
    }
}

/* FOAM after a pump fault or an empty-tank stop clears the stop and leaves
 * foam off; the next press starts it. Nobody is surprised by the pump.    */
static void key(uint8_t k)
{
    if (k == KEY_FOAM) {
        if (pump_fault() || low_stop) {
            pump_clear_fault();
            low_stop = false;
            low_left = LOW_NL;
            g_tot.foam_on = false;
        } else {
            g_tot.foam_on = !g_tot.foam_on;
            if (g_tot.foam_on) pump_fresh();
        }
    } else if (k == KEY_UP || k == KEY_DOWN) {
        if (k == KEY_UP   && g_tot.ratio < RATIO_MAX) g_tot.ratio++;
        if (k == KEY_DOWN && g_tot.ratio > RATIO_MIN) g_tot.ratio--;
        g_tot.mem_default = false;     /* somebody has set it up           */
    } else if (k == KEY_TRIP) {
        g_tot.trip_w0 = g_tot.life_w;
        g_tot.trip_f0 = g_tot.life_f;
        store_trip_reset();
        return;
    } else return;
    store_request();
}

static uint16_t flags(void)
{
    uint16_t f = 0;
    if (g_tot.foam_on)      f |= FL_FOAM_ON;
    if (low)                f |= FL_LOW_FOAM;
    if (pump_fault())       f |= FL_PUMP_FAULT;
    if (pump_at_capacity()) f |= FL_AT_CAPACITY;
    if (g_tot.foam_on && !low_stop && pump_cycling()) f |= FL_CYCLING;
    if (g_tot.mem_default)  f |= FL_MEM_DEFAULT;
    if (g_tot.totals_check) f |= FL_TOTALS_CHECK;
    return f;
}

void app_init(void)
{
    uint8_t cause = hal_reset_cause();
    bool resume;

    hal_motor_duty(0);
    hal_sensor_rail(false);
    hal_wdt_start();
    (void)store_load(&resume);

    /* MET-8, foam is off after power-up. MEM-5, an engine start does not
     * change it. So it comes back on only after a watchdog reset, or after a
     * brown-out that the last save tagged as an engine start.             */
    if (cause & RST_POWER || !(cause & RST_WDT || (cause & RST_BOD && resume))) g_tot.foam_on = false;

    meter_init();
    pump_init();
    link_init();
    saved_w = g_tot.life_w; saved_f = g_tot.life_f;

    if (hal_pfail()) pf = true;        /* battery still low: wait, and do
                                          not write; nothing has changed   */
    else { hal_sensor_rail(true); meter_arm(); hal_led(true); }
    hal_irq_enable();
}

void app_loop(void)
{
    uint32_t now, w, f;

    hal_wdt_kick();
    power_task();
    now = app_ms();
    if (!pf || pf_saving) store_poll();
    if (pf) { if (store_idle()) pf_saving = false; return; }

    if (now - t_tick >= TICK_MS) {
        t_tick = now;
        vb2 = vb1; vb1 = vbat;
        vbat = read_vbat();
        meter_tick();
        w = meter_take_water();
        f = meter_take_foam();
        low_foam_task(now, f);
        pump_tick(vbat, w, f, g_tot.foam_on && !low_stop && (int32_t)(now - hold_until) >= 0);

        /* A routine save once a minute if anything has moved. The power-fail
         * save does the real work; this covers a watchdog reset.          */
        if (now - t_save >= SAVE_MS && (g_tot.life_w != saved_w || g_tot.life_f != saved_f)) {
            t_save = now;
            saved_w = g_tot.life_w; saved_f = g_tot.life_f;
            store_request();
        }
        /* steady = all well, flashing = display not answering (DSP-2)     */
        hal_led(link_ok() || now % 500u < 250u);
    }
    {
        uint8_t k = link_key();
        if (k) key(k);
    }
    if (now - t_frame >= FRAME_MS) {
        t_frame = now;
        link_send(flags(), vbat);
    }
}
