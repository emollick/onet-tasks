# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## fp6\_v2/FP6\_v2\_design\_note.pdf

[Open the file](output/fp6_v2/FP6_v2_design_note.pdf) · PDF, 228 KB

```
--- page 1 of 5 ---
FP-6 firmware 2.0: design note
For Glenda Tidwell and Samuel Martinez. Section 4 is for Billy Papadakis. Against SRS-FP6-20 rev C. February 20, 2026.
Read this first
The firmware is finished and ready for Emeka to build on the 23rd. In the simulator it runs all five scenarios and meets the 
spec except for the points in section 1. It has not run on a real board, so it should not go to the field until the bench checks 
in section 5 have passed. There is one week between the first build and Billy’s visit.
Three things can stop March 2, and none of them is in the code:
1.
Displays. 2.0 talks only to the CD-2, as the spec says. The trucks in the field run the old message format (the service log 
calls those displays CD-1). Upgraded without a CD-2, a truck has no FOAM key and so no foam. Nicole needs five, fitted 
the same day. Nothing in the folder says they are on hand or that they fit the CD-1 cable.
2.
Rev B boards. Two of her five trucks, units 012 and 031, have rev B boards (nine units in the fleet do). The spec and 
Samuel’s notes cover rev C only. 2.0 depends on the power-fail line and the battery reading, which 1.8 never used. 
Samuel has to confirm rev B has both before those two are touched.
3.
The programming batch file wipes the totals. It erases the whole chip, including the memory that holds them. One 
fuse has to be changed first on every field unit. The steps are in section 4.
What to tell Nicole about her numbers. 1.8’s adding goes wrong as a total grows. Last fall’s readings:
Unit
Life water shown, gal
Verdict
Life concentrate
012 (truck 1)
524,288.0
Junk. Stopped. True figure is above 430,000, not recoverable
About 3 % high
031
524,288.0
Junk. Same
About 5 % low
044
428,028.8
Junk. Runs 81 % fast since 262,144. Probably near 377,000
About 3 % high
118 (truck 4)
115,661.5
About 7 % low, near 124,000. Has also come back scrambled twice
Good to 1 %
119
75,628.1
About 5 % low, near 79,600
Good
Her trip totals add up correctly, but 1.8 reads low in small flows because it uses one calibration number: 36 % low at 3 gpm, 
19 % at 5, 10 % at 8, 2 % at 20. She bills from that screen and most of her hours are mop-up, so she has probably been 
under-billing water. After the upgrade the same job will show more water and use more concentrate (1.8 was also 37 % 
lean at 3 gpm). Every dealer will hear about this, so it is better said first.
Units 087 and 131 (Three Forks) are over-dosing by a third and 2.0 will not fix that. They were fitted with the three-
magnet crank disc. They need disc 1140-07 A. Only 087 has a ticket.
1  Where the spec cannot be met as written, and what I need you to decide
Spec
The problem
What 2.0 does
Your decision
MET-4, 
MET-5
At 0.1 %, a dose every 5 gal needs more 
than 12 pump starts a minute once flow 
passes 60 gpm (27 at 136 gpm). Same at 
0.2 % from 60 to 68 gpm. The pump 
maker allows 12, ramped, and voids the 
warranty beyond that.
Holds to 12, because a cooked motor costs a 
crew most of an hour. Doses then start up to 
11.4 gal apart, but the pump turns slowly so 
each dose is spread out. Bare water between 
doses stays under 4 gal.
Reword MET-4 as “no more than 5 
gal of bare water between doses”. I 
recommend it: above 50 gpm Nicole 
is on 200 ft or more of 1-1/2 hose, 
which holds 18 gal.
MET-8, 
MEM-5
Foam must be off after power-up, but an 
engine start must not change it. A very 
hard start can reset the board, and then 
both apply.
Rides through starts like unit 118’s without 
resetting. If it does reset, foam comes back 
only when the dip looked like a start. After 
key-off, a pulled cable or a battery gone flat, 
foam is off.
Is it acceptable for foam to resume 
by itself after a hard start? If not, it is 
one line in app.c.
MEM-3 
star
1.8 life water runs 9 % slow from 32,768 
gal up, so there is reason to doubt 34 of 
the 44 units in the log.
Keeps the figure and shows the star on all 34. 
The star cannot be cleared.
Keep it, or star only the badly wrong 
ones (8 units)? That is DOUBT_GAL in 
store.c, changed to 262144 before 
the 23rd.
FLT-1, FLT-
2
“Until the FOAM key is pressed” does not 
say whether that press restarts the 
pump.
First press clears the fault and leaves foam off. 
Second press starts it. Emeka’s fault scenario 
presses twice.
Say so if you want one press to 
restart.
MET-2, 
MET-7
1.0 % at 150 gpm needs 5,678 mL/min. 
The pump gives 5,580 at its 600 rpm 
limit.
Runs at 590 rpm and shows MAX from about 
145 gpm. At 150 gpm it is 3 % light on 13.8 V 
and 4 % on 12 V, inside MET-3. On 9.5 V it is 
26 % light.
None. Dealers should know 1.0 % 
tops out at about 145 gpm.
FP-6 firmware 2.0 design note   page 1

--- page 2 of 5 ---
2  How the firmware is put together
A main loop that never waits (app.c) calls four parts: meter.c turns flow and crank pulses into volumes, pump.c decides 
when and how fast to pump, store.c keeps the totals, link.c talks to the display. hal_avr.c is the only file that 
touches the chip. All arithmetic is in whole numbers. Built for the ATmega328P it takes 15 KB of flash (28 allowed) and 408 
bytes of RAM (1,400 allowed). The longest loop pass is 1.8 ms (5 allowed).
Memory
Totals go into a ring of 39 slots, each complete with its own checksum. The highest-numbered good slot wins, so a save cut 
off half way costs nothing: the one before still stands. A worn cell takes one slot out of use, not the totals. 1.8’s bytes are 
read once and never written, so the dead cells in unit 023 do not matter. Over the 12-year life I count 189,000 power-fail 
saves (each start dips twice, then key-off), 605,000 routine saves (one a minute while water runs) and 101,000 for key 
presses (40 a day, assumed). With re-preparation at each power-up that is 25,000 writes per cell against 100,000 rated. 1.8 
reaches 100,000 after 277 hours of water.
Power loss
C14 at its worst is 470 µF less 20 %, then 65 % of that at -20 °F: 244 µF. It may hold only 7.5 V when the power-fail line 
drops, and the chip resets when it reaches 4.65 V.
Load on C14
Time before reset
What has to fit
77 mA, everything on
9 ms
Nothing useful. This is why 2.0 drops the sensors, LED, display line 
and pump inside the interrupt
14 mA, after shedding
50 ms (46 ms if the brown-out trips 
at 4.5 V)
21 ms, measured in the simulator. 11 bytes at 1.8 ms. Two slots are 
always erased in advance; erasing on the spot would make it about 
40 ms
I cut the power 820 times in the simulator: snap, ramp and slow sag, normal and worst C14, up to 140 gpm at 1.0 %, some 
right after a key press. Nothing was lost. Water came back within 0.06 gal and concentrate within 3 mL, counting what the 
pump still pushes as it spins down. The store alone also came through 1.4 million random power cycles, some with nine 
worn cells.
Pump cycling
60 rpm is the slowest the check valves allow, and that is 516 mL/min. Below that demand the pump doses: one dose every 
4 gal, never two starts within 5.05 s, ramped over 0.45 s, at 80 rpm (70 rpm once the start limit sets the spacing). A running 
balance of concentrate owed carries every error forward into the next dose. It is capped, so nothing is saved up while the 
pump is stalled or at its maximum.
I ran 84 combinations of ratio and flow from 3 to 150 gpm at 12 V. The average is within 2.1 % of the set ratio everywhere 
except 1.0 % at 150 gpm, which is 4 % light. The worst 50 gallons anywhere is 7.3 % off, at 0.1 % and 80 gpm. No 60 seconds 
had more than 12 starts.
Water
Volume per pulse comes from the nine flows in the 1-1/2 inch bench sheet, with void run 20 left out. Any pulse within 2.5 
ms of the last good one is noise: SR-2465 measured the false ones at up to 1.4 ms, and real ones are 6.8 ms apart at 150 
gpm. Below 2.2 gpm the wheel does not turn, so no water is counted and no foam is pumped.
FP-6 firmware 2.0 design note   page 2

--- page 3 of 5 ---
What the five scenarios show
Trace
Result
bench_sweep, 0.5 %

… (the rest is in the original file)
```

## fp6\_v2/src/app.c

[Open the file](output/fp6_v2/src/app.c) · C file, 7 KB

```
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
```

## fp6\_v2/src/crank\_unit118.csv

[Open the file](output/fp6_v2/src/crank_unit118.csv) · CSV table, 36 KB

| Boxelder Skid &amp; Pump  scope export  DS1054  S. Martinez 2026-01-22 |   |   |
|---|---|---|
| Unit 118  Nicole's truck 4  engine start at 11 degF  1 ms/sample  CH1=VBAT at J1  CH2=PFAIL# at U1 pin 1  typical of three starts |   |   |
| time\_ms | vbat\_V | pfail\_n |
| 0 | 12.42 | 1 |
| 1 | 12.41 | 1 |
| 2 | 12.43 | 1 |
| 3 | 12.43 | 1 |
| 4 | 12.42 | 1 |
| 5 | 12.41 | 1 |
| 6 | 12.43 | 1 |
| 7 | 12.41 | 1 |
| 8 | 12.40 | 1 |
| 9 | 12.42 | 1 |
| 10 | 12.41 | 1 |
| 11 | 12.41 | 1 |
| 12 | 12.43 | 1 |
| 13 | 12.40 | 1 |
| 14 | 12.42 | 1 |
| 15 | 12.42 | 1 |
| 16 | 12.42 | 1 |
| 17 | 12.43 | 1 |
| 18 | 12.44 | 1 |
| 19 | 12.40 | 1 |
| 20 | 12.41 | 1 |
| 21 | 12.43 | 1 |
| 22 | 12.44 | 1 |
| 23 | 12.43 | 1 |
| 24 | 12.44 | 1 |
| 25 | 12.43 | 1 |
| 26 | 12.40 | 1 |
| 27 | 12.40 | 1 |
| 28 | 12.42 | 1 |
| 29 | 12.41 | 1 |
| 30 | 12.43 | 1 |
| 31 | 12.42 | 1 |
| 32 | 12.43 | 1 |
| 33 | 12.41 | 1 |
| 34 | 12.44 | 1 |
| 35 | 12.42 | 1 |
| 36 | 12.42 | 1 |
| 37 | 12.42 | 1 |
| 38 | 12.44 | 1 |
| 39 | 12.40 | 1 |
| 40 | 12.41 | 1 |
| 41 | 12.44 | 1 |
| 42 | 12.42 | 1 |
| 43 | 12.43 | 1 |
| 44 | 12.42 | 1 |
| 45 | 12.41 | 1 |
| 46 | 12.44 | 1 |
| 47 | 12.43 | 1 |
| 48 | 12.40 | 1 |
| 49 | 12.42 | 1 |
| 50 | 12.43 | 1 |
| 51 | 12.41 | 1 |
| 52 | 12.43 | 1 |
| 53 | 12.43 | 1 |
| 54 | 12.43 | 1 |
| 55 | 12.41 | 1 |
| 56 | 12.43 | 1 |

… (2,943 more rows in the original file)

## fp6\_v2/src/fp6.h

[Open the file](output/fp6_v2/src/fp6.h) · H file, 5 KB

```
/* ------------------------------------------------------------------------
 * fp6.h  -  FP-6 firmware 2.0, shared types and module interfaces
 *
 *   app.c      start-up, 10 ms schedule, power fail, keys, low foam
 *   meter.c    flow edges -> water, Hall edges -> concentrate
 *   pump.c     how much concentrate is owed, when and how fast to pump
 *   store.c    EEPROM journal, 1.8 import
 *   link.c     CD-2 display frames
 *   hal_avr.c  the real board      hostsim.c  the PC plant model
 *
 * No floating point anywhere. 1.8 kept its totals in 32-bit floats and they
 * stopped counting at 524,288 gal. Units used throughout:
 *
 *   water volume     ugal  (millionths of a gallon), totals in 0.01 gal
 *   concentrate      nL    (millionths of a mL),     totals in mL
 *   water flow       0.01 gpm
 *   concentrate flow mL/min
 *   voltage          mV
 *   time             ms, or Timer1 ticks of 4 us
 * --------------------------------------------------------------------- */
#ifndef FP6_H
#define FP6_H
#include "hal.h"

#define RATIO_MIN      1u          /* MET-1, tenths of a percent           */
#define RATIO_MAX      10u
#define RATIO_DEFAULT  5u

/* ---- what is kept through a power loss ------------------------------ */
typedef struct {
    uint32_t life_w;               /* 0.01 gal, 4.29e7 gal before rollover */
    uint32_t life_f;               /* mL, 4.29e6 L before rollover         */
    uint32_t trip_w0;              /* life readings when the trip was last */
    uint32_t trip_f0;              /* reset. trip = life - these, mod 2^32 */
    uint8_t  ratio;                /* 1..10                                */
    bool     foam_on;              /* what the crew asked for              */
    bool     totals_check;         /* star beside the life totals          */
    bool     mem_default;          /* SETUP on the display                 */
} totals_t;

extern totals_t g_tot;

/* ---- app.c ----------------------------------------------------------- */
uint32_t app_ms(void);             /* ms since reset, safe in or out of ISR */

/* ---- meter.c --------------------------------------------------------- */
void     meter_init(void);
void     meter_arm(void);          /* sensor rail has just gone on         */
void     meter_disarm(void);       /* rail going off, safe from an ISR     */
void     meter_tick(void);         /* every 10 ms                          */
void     meter_tally(void);        /* fold in counted edges now            */
void     meter_add_coast(void);    /* credit the spin-down nobody will see */
uint16_t meter_flow(void);         /* 0.01 gpm, 0 = no flow                */
uint32_t meter_take_water(void);   /* ugal since last call                 */
uint32_t meter_take_foam(void);    /* nL since last call                   */
uint16_t meter_rpm(void);          /* crank speed, 0 = not known           */
uint32_t meter_hall_ms(void);      /* time of the last Hall edge           */
uint8_t  meter_hall_count(void);   /* free-running edge count              */

/* ---- pump.c ---------------------------------------------------------- */
void     pump_init(void);
void     pump_tick(uint16_t vbat_mv, uint32_t water_ugal, uint32_t foam_nl, bool permit);
void     pump_fresh(void);         /* foam just switched on: dose at once  */
void     pump_kill(void);          /* motor off now, safe from an ISR      */
void     pump_stopped(void);       /* main-loop tidy-up after pump_kill()  */
void     pump_clear_fault(void);
bool     pump_fault(void);
bool     pump_at_capacity(void);
bool     pump_cycling(void);
uint8_t  pump_delivered(void);     /* 0.01 percent, 255 = 2.55 or more     */

/* ---- store.c --------------------------------------------------------- */
#define  STORE_OK      0           /* found a good 2.0 record              */
#define  STORE_V18     1           /* imported a 1.8 unit                  */
#define  STORE_EMPTY   2           /* nothing usable, defaults             */
uint8_t  store_load(bool *resume); /* fills g_tot                          */
void     store_poll(void);         /* one EEPROM step at most              */
void     store_request(void);      /* save soon                            */
void     store_trip_reset(void);   /* trip_w0/trip_f0 have changed         */
void     store_pfail(void);        /* power is going: save now             */
void     store_pfail_end(void);
bool     store_idle(void);         /* nothing being saved                  */
void     store_mark_resume(void);  /* tag the last save "engine start"     */

/* ---- link.c ---------------------------------------------------------- */
#define KEY_FOAM 0x01
#define KEY_UP   0x02
#define KEY_DOWN 0x04
#define KEY_TRIP 0x08
#define FL_FOAM_ON      0x0001u
#define FL_LOW_FOAM     0x0002u
#define FL_PUMP_FAULT   0x0004u
#define FL_AT_CAPACITY  0x0008u
#define FL_CYCLING      0x0010u
#define FL_MEM_DEFAULT  0x0020u
#define FL_TOTALS_CHECK 0x0040u
void     link_init(void);
void     link_send(uint16_t flags, uint16_t vbat_mv);
uint8_t  link_key(void);           /* a new key press, or 0                */
bool     link_ok(void);            /* good reply within the last 2 s       */
void     link_abort(void);         /* off the line now, safe from an ISR   */
uint16_t crc16(uint16_t c, uint8_t b);
#endif
```

## fp6\_v2/src/hal.h

[Open the file](output/fp6_v2/src/hal.h) · H file, 3 KB

```
/* ------------------------------------------------------------------------
 * hal.h  -  FP-6 proportioner, controller PCB-0417 rev C
 * Boxelder Skid & Pump, Inc.                        E. Gibson   2026-01-29
 *
 * One application, two HALs:
 *   hostsim.c   plant model for the PC (done, see below)
 *   hal_avr.c   the real board (NOT WRITTEN YET)
 *
 * Application code only talks to hardware through this file.
 *
 *   gcc -std=c99 -O2 -Wall -o fp6sim hostsim.c <your .c files> -lm
 *   ./fp6sim scenarios.txt bench_sweep bench_sweep.csv
 * --------------------------------------------------------------------- */
#ifndef HAL_H
#define HAL_H
#include <stdint.h>
#include <stdbool.h>

/* ---- supplied by the application ------------------------------------ */
void app_init(void);             /* once after reset, interrupts are off   */
void app_loop(void);             /* called forever from main()             */

/* interrupt hooks, called from the vectors. Keep them short.             */
void app_isr_hall(void);         /* INT0         pump magnet edge          */
void app_isr_pfail(void);        /* INT1         PFAIL# went low           */
void app_isr_flow(uint16_t icr); /* TIMER1_CAPT  flow edge, icr = ICR1     */
void app_isr_t1_ovf(void);       /* TIMER1_OVF                             */
void app_isr_tick(void);         /* TIMER0_COMPA 1 ms                      */
void app_isr_rx(uint8_t b);      /* USART_RX                               */
void app_isr_dre(void);          /* USART_UDRE   only while enabled        */
void app_isr_txc(void);          /* USART_TX                               */

/* ---- supplied by the HAL -------------------------------------------- */
#define RST_POWER 0x01
#define RST_BOD   0x04
#define RST_WDT   0x08
uint8_t  hal_reset_cause(void);

void     hal_irq_enable(void);
uint8_t  hal_irq_save(void);         /* returns old state, interrupts off  */
void     hal_irq_restore(uint8_t s);

void     hal_wdt_start(void);        /* 250 ms                             */
void     hal_wdt_kick(void);

/* Timer1 free runs at 4 us per count                                      */
uint16_t hal_t1_now(void);
bool     hal_t1_ovf_pending(void);   /* TOV1                               */

void     hal_motor_duty(uint8_t d);  /* 0 = motor off, 255 = full on       */
void     hal_sensor_rail(bool on);   /* flow sensor and Hall supply        */
void     hal_led(bool on);
bool     hal_pfail(void);            /* true while PFAIL# is low           */
bool     hal_low_foam(void);         /* tank float, raw                    */
uint16_t hal_adc_vbat(void);         /* 19.53 mV per count, takes 104 us   */
uint16_t hal_adc_motor(void);        /* 48.8 mA per count, takes 104 us    */

/* EEPROM, 1024 bytes, one byte at a time                                  */
#define EE_ERASE_WRITE 0
#define EE_ERASE_ONLY  1
#define EE_WRITE_ONLY  2
bool     hal_ee_busy(void);
uint8_t  hal_ee_read(uint16_t addr);                 /* not while busy     */
void     hal_ee_start(uint16_t addr, uint8_t data, uint8_t mode);

/* RS-485 to the CD-2 display, 19200 8N1, half duplex                      */
void     hal_rs485_de(bool on);      /* driver enable, receiver off        */
void     hal_uart_put(uint8_t b);    /* write UDR                          */
void     hal_uart_dre_irq(bool on);
#endif
```

## fp6\_v2/src/hal\_avr.c

[Open the file](output/fp6_v2/src/hal_avr.c) · C file, 8 KB

```
/* ------------------------------------------------------------------------
 * hal_avr.c  -  the real board: ATmega328P at 16 MHz on PCB-0417 rev C
 *
 * Everything that touches a register is in here, with main() and the vectors.
 * Pins and limits are from PCB-0417C firmware notes rev 3.
 *
 *   avr-gcc -std=c99 -Os -Wall -mmcu=atmega328p -DF_CPU=16000000UL
 *           -o fp6.elf hal_avr.c app.c meter.c pump.c store.c link.c
 *   avr-objcopy -O ihex -R .eeprom fp6.elf fp6.hex
 *
 * Build with optimisation on (-Os). Without it the EEPROM start sequence in
 * hal_ee_start() is too slow for the chip and writes are silently ignored.
 *
 * Fuses: low 0xFF, high 0xD1, extended 0xFC. High was 0xD9 on 1.8. 0xD1 sets
 * EESAVE, without which the -e in the programming batch file wipes the totals.
 * --------------------------------------------------------------------- */
#include <avr/io.h>
#include <avr/interrupt.h>
#include <avr/wdt.h>
#include "hal.h"

#if F_CPU != 16000000UL
#error "timers and baud rate below are for a 16 MHz crystal"
#endif

/* port B */
#define PUMP   PB3                     /* OC2A                             */
/* port D */
#define RXPIN  PD0
#define PFAILN PD3
#define DE     PD4
#define SENS   PD5
#define LED    PD6
/* port C */
#define TANKN  PC2
#define ADC_VBAT 0u
#define ADC_IMOT 1u

#define PWM_ON  (_BV(COM2A1) | _BV(WGM21) | _BV(WGM20))
#define PWM_OFF (_BV(WGM21) | _BV(WGM20))

static uint8_t reset_flags;

static void board_init(void)
{
    /* Outputs: pump, DE, sensor rail, LED, all low. Pull-ups on the tank
     * float, PFAIL#, the receive pin (U5 lets go of it while sending) and the
     * spare pins. HALL has R12.                                           */
    PORTB = _BV(PB1) | _BV(PB2);
    DDRB  = _BV(PUMP);
    PORTC = _BV(TANKN) | _BV(PC3) | _BV(PC4) | _BV(PC5);
    DDRC  = 0;
    PORTD = _BV(RXPIN) | _BV(PFAILN) | _BV(PD7);
    DDRD  = _BV(PD1) | _BV(DE) | _BV(SENS) | _BV(LED);

    /* Timer0: 16 MHz / 64 / 250 = 1 ms                                    */
    TCCR0A = _BV(WGM01);
    OCR0A  = 249;
    TCCR0B = _BV(CS01) | _BV(CS00);
    TIMSK0 = _BV(OCIE0A);

    /* Timer1: free running at 4 us, capture on the rising edge of FLOW,
     * noise canceller on (four clocks, deals with nanosecond spikes only)  */
    TCCR1A = 0;
    TCCR1B = _BV(ICNC1) | _BV(ICES1) | _BV(CS11) | _BV(CS10);
    TIFR1  = _BV(ICF1) | _BV(TOV1);
    TIMSK1 = _BV(ICIE1) | _BV(TOIE1);

    /* Timer2: pump PWM. Fast PWM, clock / 8 = 7.8 kHz. The only setting that
     * is over the 5 kHz of GEN-5 and under the 20 kHz U6 can take: phase
     * correct / 8 is 3.9 kHz, the next steps up are 31 and 62 kHz.        */
    OCR2A  = 0;
    TCCR2A = PWM_OFF;
    TCCR2B = _BV(CS21);

    /* INT0 falling (Hall), INT1 falling (PFAIL#)                          */
    EICRA = _BV(ISC11) | _BV(ISC01);
    EIFR  = _BV(INTF1) | _BV(INTF0);
    EIMSK = _BV(INT1) | _BV(INT0);

    /* ADC: AVCC reference, 125 kHz clock, 13 clocks = 104 us              */
    DIDR0  = _BV(ADC0D) | _BV(ADC1D);
    ADMUX  = _BV(REFS0);
    ADCSRA = _BV(ADEN) | _BV(ADPS2) | _BV(ADPS1) | _BV(ADPS0);

    /* USART: 19200 8N1, 0.2 % fast                                        */
    UBRR0  = 51;
    UCSR0A = 0;
    UCSR0C = _BV(UCSZ01) | _BV(UCSZ00);
    UCSR0B = _BV(RXEN0) | _BV(TXEN0) | _BV(RXCIE0) | _BV(TXCIE0);
}

/* ---- vectors --------------------------------------------------------- */
ISR(INT0_vect)         { app_isr_hall(); }
ISR(INT1_vect)         { app_isr_pfail(); }
ISR(TIMER1_CAPT_vect)  { app_isr_flow(ICR1); }
ISR(TIMER1_OVF_vect)   { app_isr_t1_ovf(); }
ISR(TIMER0_COMPA_vect) { app_isr_tick(); }
ISR(USART_RX_vect)     { app_isr_rx(UDR0); }
ISR(USART_UDRE_vect)   { app_isr_dre(); }
ISR(USART_TX_vect)     { app_isr_txc(); }

/* ---- reset, interrupts, watchdog ------------------------------------- */
/* RST_POWER, RST_BOD and RST_WDT in hal.h are the MCUSR bits as they stand */
uint8_t hal_reset_cause(void) { return reset_flags; }

void    hal_irq_enable(void)        { sei(); }
uint8_t hal_irq_save(void)          { uint8_t s = SREG; cli(); return s; }
void    hal_irq_restore(uint8_t s)  { SREG = s; }

void    hal_wdt_start(void)         { wdt_enable(WDTO_250MS); }
void    hal_wdt_kick(void)          { wdt_reset(); }

/* ---- timer 1 --------------------------------------------------------- */
uint16_t hal_t1_now(void)
{
    uint8_t s = SREG;                  /* 16-bit reads share one latch     */
    uint16_t t;
    cli();
    t = TCNT1;
    SREG = s;
    return t;
}
bool hal_t1_ovf_pending(void) { return (TIFR1 & _BV(TOV1)) != 0; }

/* ---- outputs --------------------------------------------------------- */
/* In fast PWM a compare value of 0 still gives a 0.5 us pulse every cycle, and
 * U6 follows anything over 0.3 us. That was the whine and the hot driver on
 * 1.8 with foam off (SR-2454). Off has to mean the timer is disconnected and
 * the pin is low. Both registers are written whole, so an interrupt between
 * them does no harm.                                                      */
void hal_motor_duty(uint8_t d)
{
    if (d == 0) {
        TCCR2A = PWM_OFF;              /* pin goes back to PORTB3, which is 0 */
        OCR2A  = 0;
    } else {
        OCR2A  = d;
        TCCR2A = PWM_ON;
    }
}

void hal_sensor_rail(bool on) { if (on) PORTD |= _BV(SENS); else PORTD &= (uint8_t)~_BV(SENS); }
void hal_led(bool on)         { if (on) PORTD |= _BV(LED);  else PORTD &= (uint8_t)~_BV(LED); }

/* ---- inputs ---------------------------------------------------------- */
bool hal_pfail(void)    { return (PIND & _BV(PFAILN)) == 0; }
bool hal_low_foam(void) { return (PINC & _BV(TANKN)) == 0; }

static uint16_t adc(uint8_t ch)
{
    ADMUX = (uint8_t)(_BV(REFS0) | ch);
    ADCSRA |= _BV(ADSC);
    while (ADCSRA & _BV(ADSC)) { }
    return ADC;
}
uint16_t hal_adc_vbat(void)  { return adc(ADC_VBAT); }   /* 5 V/1024 * 4   */
uint16_t hal_adc_motor(void) { return adc(ADC_IMOT); }   /* 5 V/1024 / 0.1 */

/* ---- EEPROM ---------------------------------------------------------- */
bool hal_ee_busy(void) { return (EECR & _BV(EEPE)) != 0; }

uint8_t hal_ee_read(uint16_t addr)
{
    EEAR = addr;
    EECR |= _BV(EERE);
    return EEDR;
}

/* EEPE must follow EEMPE within four clocks, so no interrupt in between.
 * EE_ERASE_WRITE, _ONLY, WRITE_ONLY are the EEPM1:0 codes 0, 1, 2.        */
void hal_ee_start(uint16_t addr, uint8_t data, uint8_t mode)
{
    uint8_t s;
    EEAR = addr;
    EEDR = data;
    EECR = (uint8_t)(mode << EEPM0);
    s = SREG;
    cli();
    EECR |= _BV(EEMPE);
    EECR |= _BV(EEPE);
    SREG = s;
}

/* ---- display line ---------------------------------------------------- */
/* DE and RE# are one pin. U5's receiver output floats while it drives, so the
 * USART receiver is off for that time too.                                */
void hal_rs485_de(bool on)
{
    uint8_t s = SREG;
    cli();
    if (on) { UCSR0B &= (uint8_t)~_BV(RXEN0); PORTD |= _BV(DE); }
    else    { PORTD &= (uint8_t)~_BV(DE);     UCSR0B |= _BV(RXEN0); }
    SREG = s;
}

void hal_uart_put(uint8_t b) { UDR0 = b; }

void hal_uart_dre_irq(bool on)
{
    uint8_t s = SREG;
    cli();
    if (on) UCSR0B |= _BV(UDRIE0); else UCSR0B &= (uint8_t)~_BV(UDRIE0);
    SREG = s;
}

int main(void)
{
    /* First things first. U6 has no shut-off but PB3, so drive that low. Then
     * the reset cause: after a watchdog reset the watchdog is still running at
     * its shortest, 16 ms, and cannot be changed until WDRF is cleared. The
     * start-up code ahead of this takes about 0.3 ms. GEN-4: it stays on.  */
    DDRB = _BV(PUMP);                  /* PORTB is 0 from reset            */
    reset_flags = MCUSR;
    MCUSR = 0;
    wdt_enable(WDTO_250MS);

    board_init();
    app_init();                        /* turns interrupts on at the end   */
    for (;;) app_loop();
}
```

## fp6\_v2/src/hostsim.c

[Open the file](output/fp6_v2/src/hostsim.c) · C file, 17 KB

```
/* ------------------------------------------------------------------------
 * hostsim.c  -  FP-6 plant model for the PC
 * Boxelder Skid & Pump, Inc.                        E. Gibson   2026-01-29
 *
 * Stands in for hal_avr.c. Water, flow sensor, pump, battery, hold-up cap,
 * EEPROM and a CD-2 display. Time moves when the application calls a hal_
 * function or returns from app_loop(), and that is when interrupts get in.
 * It is a plant model, not an AVR emulator. Typical values throughout.
 *
 *   ./fp6sim scenarios.txt <scenario> <trace.csv>
 *
 * A trace row every 0.5 s. A summary goes to the screen at the end.
 * If the board browns out the program saves itself to a .state file and
 * runs itself again, so your static variables really do come back as reset.
 * --------------------------------------------------------------------- */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <setjmp.h>
#include "hal.h"

#define T1_TICK_US   4
#define T1_WRAP_US   (65536LL * T1_TICK_US)
#define BYTE_US      521          /* 10 bits at 19200                      */
#define NEVER        (1LL << 62)

enum { V_HALL, V_PFAIL, V_CAPT, V_OVF, V_TICK, V_RX, V_DRE, V_TXC, NVEC };
enum { R_RUN, R_BOD, R_WDT };

typedef struct {
    long long t, t_end, t_boot;
    int    ev, boot, reset_bits;
    unsigned rng;
    /* plant */
    double vbat, vramp_from, vramp_to; long long vramp_t0, vramp_len;
    int    vfile_on; long long vfile_t0; char vfile[200];
    double vcap, cap_uF;
    double flow_set, flow, water_gal, fph;
    double rpm, amps, hph, foam_ml, pk_amps;
    int    chatter, stall, lowfoam, link, pulse_n;
    long long t_flow, t_flow2, t_hall;
    /* outputs */
    int    duty, rail, led, de;
    int    pf, ie, inisr, wdt_on; long long wdt_t;
    unsigned char pend[NVEC];
    uint16_t icr; long long t1_base, t_ovf;
    /* uart */
    int    ub_full, sh_busy, sh_bad, dre_en; uint8_t ub, sh; long long t_sh;
    uint8_t rxd; uint8_t dbuf[80]; int dn; long long dlast;
    uint8_t reply[16]; int rn, ri; long long t_reply;
    uint8_t kbits, kcount;
    int    fok, fbad;
    long   d_flow, d_set, d_del, d_tw, d_tf, d_lw, d_lf, d_flags;
    /* eeprom */
    uint8_t ee[1024]; unsigned wear[1024];
    long long t_ee; int ee_a, ee_m; uint8_t ee_d; int ee_clash;
    /* counting */
    int    running, starts; long long st_t[4096];
    long long t_plant, t_trace;
} sim_t;

static sim_t S;
static jmp_buf out;
static FILE *tr;

typedef struct { long long t; char cmd[20]; char a[160]; double x, y; } ev_t;
static ev_t E[400]; static int nE;
static double vf_t[6000], vf_v[6000]; static int nvf;

static const double KF[][2] = {{2.2,28.0},{3,37.6},{5,46.9},{8,52.1},{12,55.0},
    {20,57.0},{40,58.1},{80,58.6},{150,58.3},{250,58.0}};
static const double PV[][2] = {{25,0},{60,8.6},{100,9.1},{200,9.5},{400,9.6},
    {600,9.3},{700,9.0}};

static double lut(const double t[][2], int n, double x) {
    int i;
    if (x <= t[0][0]) return t[0][1];
    for (i = 1; i < n; i++)
        if (x <= t[i][0])
            return t[i-1][1] + (t[i][1]-t[i-1][1])*(x-t[i-1][0])/(t[i][0]-t[i-1][0]);
    return t[n-1][1];
}

/* ---- display ---------------------------------------------------------- */
static uint16_t crc16(const uint8_t *p, int n) {
    uint16_t c = 0xFFFF; int i;
    while (n--) { c ^= *p++; for (i = 0; i < 8; i++) c = (c & 1) ? (c >> 1) ^ 0xA001 : c >> 1; }
    return c;
}
static long le(const uint8_t *p, int n) { unsigned long v = 0; while (n--) v = (v << 8) | p[n]; return (long)v; }

static void disp_byte(uint8_t b, int bad) {
    if (S.dn && S.t - S.dlast > 3000) { S.fbad++; S.dn = 0; }
    S.dlast = S.t;
    if (bad) b ^= 0x5A;
    if (S.dn == 0 && b != 0xA5) return;
    S.dbuf[S.dn++] = b;
    if (S.dn >= 2 && (S.dbuf[1] > 64)) { S.fbad++; S.dn = 0; return; }
    if (S.dn >= 2 && S.dn == S.dbuf[1] + 5) {
        uint16_t c = crc16(S.dbuf, S.dn - 2);
        if (S.dbuf[S.dn-2] == (c & 255) && S.dbuf[S.dn-1] == (c >> 8) &&
            S.dbuf[2] == 0x10 && S.dbuf[1] == 24) {
            const uint8_t *p = S.dbuf + 3;
            S.fok++;
            S.d_flow = le(p,2); S.d_set = p[2]; S.d_del = p[3];
            S.d_tw = le(p+4,4); S.d_tf = le(p+8,4); S.d_lw = le(p+12,4);
            S.d_lf = le(p+16,4); S.d_flags = le(p+20,2);
            S.reply[0] = 0xA5; S.reply[1] = 3; S.reply[2] = 0x20;
            S.reply[3] = S.kbits; S.reply[4] = S.kcount; S.reply[5] = p[23];
            c = crc16(S.reply, 6); S.reply[6] = c & 255; S.reply[7] = c >> 8;
            S.rn = 8; S.ri = 0; S.t_reply = S.t + 3000 + BYTE_US;
        } else S.fbad++;
        S.dn = 0;
    }
}

/* ---- plant, 1 ms step ------------------------------------------------- */
static void plant(void) {
    double vin, i, va, per; int was;
    while (S.ev < nE && E[S.ev].t <= S.t) {
        ev_t *e = &E[S.ev++];
        if (!strcmp(e->cmd,"vbat"))        { S.vbat = e->x; S.vramp_len = 0; S.vfile_on = 0; }
        else if (!strcmp(e->cmd,"vramp"))  { S.vramp_from = S.vbat; S.vramp_to = e->x; S.vramp_t0 = S.t; S.vramp_len = (long long)(e->y*1000)+1; }
        else if (!strcmp(e->cmd,"vfile"))  { S.vfile_on = 1; S.vfile_t0 = S.t; }
        else if (!strcmp(e->cmd,"flow"))   S.flow_set = e->x;
        else if (!strcmp(e->cmd,"chatter"))S.chatter = (int)e->x;
        else if (!strcmp(e->cmd,"stall"))  S.stall = (int)e->x;
        else if (!strcmp(e->cmd,"lowfoam"))S.lowfoam = (int)e->x;
        else if (!strcmp(e->cmd,"link"))   S.link = (int)e->x;
        else if (!strcmp(e->cmd,"key")) {
            S.kbits = !strncmp(e->a,"FOAM",4) ? 1 : !strncmp(e->a,"UP",2) ? 2 : !strncmp(e->a,"DOWN",4) ? 4 : 8;
            S.kcount++;
        }
    }
    if (S.vfile_on && nvf) {
        double tm = (S.t - S.vfile_t0) / 1000.0; int k = (int)tm;
        if (k >= nvf) { S.vfile_on = 0; S.vbat = vf_v[nvf-1]; } else S.vbat = vf_v[k];
    } else if (S.vramp_len) {
        double f = (double)(S.t - S.vramp_t0) / S.vramp_len;
        if (f >= 1) { S.vbat = S.vramp_to; S.vramp_len = 0; } else S.vbat = S.vramp_from + f*(S.vramp_to-S.vramp_from);
    }
    /* hold-up cap behind D3 */
    vin = S.vbat - 0.4;
    i = S.boot ? 14 + 18*S.rail + 9*S.led + 36*S.de : 1;
    S.vcap -= i * 1e-3 * 1e-3 / (S.cap_uF * 1e-6);
    if (S.vcap < 0) S.vcap = 0;
    if (vin > S.vcap) S.vcap = vin;
    was = S.pf;
    if (S.vbat < 7.9) S.pf = 1; else if (S.vbat > 8.3) S.pf = 0;
    if (S.pf && !was) S.pend[V_PFAIL] = 1;
    /* water */
    S.flow += (S.flow_set - S.flow) * 0.0025;
    if (fabs(S.flow - S.flow_set) < 0.01) S.flow = S.flow_set;
    S.water_gal += S.flow / 60000.0;
    S.t_flow2 = S.t_flow2 > S.t ? S.t_flow2 : NEVER;
    if (S.flow >= 2.2) {
        per = S.flow * lut(KF,10,S.flow) / 60000.0;
        if (S.fph + per >= 1) {
            S.t_flow = S.t + (long long)(1000.0*(1-S.fph)/per) + 1; S.fph += per - 1;
            if (S.chatter && (++S.pulse_n % 3) == 0) {
                S.rng = S.rng*1103515245u + 12345u;
                S.t_flow2 = S.t_flow + 500 + (S.rng >> 16) % 900;
            }
        } else S.fph += per;
    }
    /* pump: 56 rpm per volt, 1.6 V of load, 3.0 V to break away */
    va = S.duty / 255.0 * S.vbat;
    if (S.stall) S.rpm = 0;
    else {
        double tgt = 56.0 * (va - 1.6);
        if (S.rpm < 1 && va < 3.0) tgt = 0;
        if (tgt < 0) tgt = 0;
        S.rpm += (tgt - S.rpm) / 120.0;
        if (S.rpm < 1 && tgt == 0) S.rpm = 0;
    }
    S.amps = S.duty ? (va - S.rpm/56.0) / 0.35 : 0;
    if (S.amps < 0) S.amps = 0;
    if (S.amps > S.pk_amps) S.pk_amps = S.amps;
    if (S.duty && !S.running) { S.running = 1; S.st_t[S.starts++ & 4095] = S.t; }
    if (!S.duty && S.rpm < 10) S.running = 0;
    S.foam_ml += S.rpm / 60000.0 * lut(PV,7,S.rpm);
    per = S.rpm * 4 / 60000.0;
    if (per > 0) {
        if (S.hph + per >= 1) { S.t_hall = S.t + (long long)(1000.0*(1-S.hph)/per) + 1; S.hph += per - 1; }
        else S.hph += per;
    }
}

static int starts60(void) {
    int n = 0, k;

… (the rest is in the original file)
```

## fp6\_v2/src/link.c

[Open the file](output/fp6_v2/src/link.c) · C file, 4 KB

```
/* ------------------------------------------------------------------------
 * link.c  -  CD-2 cab display, LNK-CD2 rev 1. 19200 8N1, half duplex
 *
 * The frame goes out from interrupts. The line is let go in the transmit
 * complete interrupt, after the last stop bit. 1.8 waited a fixed 12 ms, and
 * its frame took 15.6 ms when the words LOW FOAM were in it (SR-2448).
 * --------------------------------------------------------------------- */
#include "fp6.h"

#define N_STATUS 24u
#define TX_LEN   (N_STATUS + 5u)
#define RX_LEN   8u
#define QUIET_MS 2000u                 /* DSP-2                            */

static uint8_t  tx[TX_LEN];
static volatile uint8_t  tx_i, tx_n;
static uint8_t  rx[RX_LEN];
static volatile uint8_t  rx_i;         /* RX_LEN = full, main loop owns it */
static volatile uint32_t rx_ms;

static uint8_t  seq, key_count;
static bool     have_count, seen;
static uint32_t ok_ms;

uint16_t crc16(uint16_t c, uint8_t b)
{
    uint8_t i;
    c ^= b;
    for (i = 0; i < 8; i++) c = (c & 1u) ? (uint16_t)((c >> 1) ^ 0xA001u) : (uint16_t)(c >> 1);
    return c;
}

void app_isr_dre(void)
{
    if (tx_i < tx_n) hal_uart_put(tx[tx_i++]);
    if (tx_i >= tx_n) hal_uart_dre_irq(false);
}

void app_isr_txc(void)
{
    if (tx_i >= tx_n) { hal_rs485_de(false); tx_n = tx_i = 0; }
}

void app_isr_rx(uint8_t b)
{
    uint32_t now = app_ms();
    if (rx_i >= RX_LEN) return;
    if (rx_i && now - rx_ms > 3u) rx_i = 0;        /* gap ends a frame     */
    rx_ms = now;
    if (rx_i == 0 && b != 0xA5u) return;
    rx[rx_i++] = b;
}

void link_init(void) { hal_rs485_de(false); }

void link_abort(void)
{
    hal_uart_dre_irq(false);
    hal_rs485_de(false);
    tx_i = tx_n = 0;
}

static uint8_t *p32(uint8_t *p, uint32_t v) { uint8_t i; for (i = 0; i < 4; i++) { *p++ = (uint8_t)v; v >>= 8; } return p; }

void link_send(uint16_t flags, uint16_t vbat_mv)
{
    uint8_t *p = tx, i, s;
    uint16_t v, c = 0xFFFFu;

    if (tx_n) return;                  /* last one still going: cannot be  */
    *p++ = 0xA5; *p++ = N_STATUS; *p++ = 0x10;
    v = (uint16_t)((meter_flow() + 5u) / 10u);
    *p++ = (uint8_t)v; *p++ = (uint8_t)(v >> 8);
    *p++ = g_tot.ratio;
    *p++ = g_tot.foam_on ? pump_delivered() : 0;
    p = p32(p, (g_tot.life_w - g_tot.trip_w0) / 10u);
    p = p32(p, g_tot.life_f - g_tot.trip_f0);
    p = p32(p, g_tot.life_w / 10u);
    p = p32(p, g_tot.life_f);
    *p++ = (uint8_t)flags; *p++ = (uint8_t)(flags >> 8);
    v = (uint16_t)((vbat_mv + 50u) / 100u);
    *p++ = (uint8_t)(v > 255u ? 255u : v);
    *p++ = ++seq;
    for (i = 0; i < TX_LEN - 2u; i++) c = crc16(c, tx[i]);
    *p++ = (uint8_t)c; *p = (uint8_t)(c >> 8);

    s = hal_irq_save();
    rx_i = 0;
    tx_i = 0; tx_n = TX_LEN;
    hal_rs485_de(true);
    hal_irq_restore(s);
    hal_uart_dre_irq(true);
}

/* Every reply repeats the last key and its count. A change of count is one
 * press. The first reply after a restart, or after the display has been away,
 * only tells us where the count stands.                                   */
uint8_t link_key(void)
{
    uint8_t i, k = 0;
    uint16_t c = 0xFFFFu;

    if (!link_ok()) have_count = false;
    if (rx_i < RX_LEN) return 0;
    for (i = 0; i < RX_LEN - 2u; i++) c = crc16(c, rx[i]);
    if (rx[1] == 3u && rx[2] == 0x20u && rx[5] == seq &&
        rx[6] == (uint8_t)c && rx[7] == (uint8_t)(c >> 8)) {
        if (have_count && rx[4] != key_count) k = rx[3];
        key_count = rx[4];
        have_count = seen = true;
        ok_ms = app_ms();
    }
    rx_i = 0;
    return k;
}

bool link_ok(void) { return app_ms() - ok_ms < QUIET_MS && (seen || app_ms() < QUIET_MS); }
```

## fp6\_v2/src/Makefile

[Open the file](output/fp6_v2/src/Makefile) · file, 1 KB

```
# FP-6 firmware 2.0
#   make            PC simulator, ./fp6sim
#   make traces     all scenarios into ../traces
#   make avr        fp6.hex for the board, and its size
APP   = app.c meter.c pump.c store.c link.c
HDR   = fp6.h hal.h
MCU   = -mmcu=atmega328p -DF_CPU=16000000UL
FIVE  = bench_sweep mopup two_lines crank faults
EXTRA = cold_sag pulls deep_start mid_flow full_bore toggling breaker truck1 junk blank

fp6sim: hostsim.c $(APP) $(HDR)
	gcc -std=c99 -O2 -Wall -o $@ hostsim.c $(APP) -lm

traces: fp6sim
	for s in $(FIVE);  do ./fp6sim scenarios.txt $$s ../traces/$$s.csv || exit 1; done
	for s in $(EXTRA); do ./fp6sim scenarios_extra.txt $$s ../traces/extra_$$s.csv || exit 1; done

avr: fp6.hex
fp6.hex: hal_avr.c $(APP) $(HDR)
	avr-gcc -std=c99 -Os -Wall $(MCU) -o fp6.elf hal_avr.c $(APP)
	avr-objcopy -O ihex -R .eeprom fp6.elf $@
	avr-size fp6.elf

clean:
	rm -f fp6sim fp6.elf fp6.hex

.PHONY: traces avr clean
```

## fp6\_v2/src/meter.c

[Open the file](output/fp6_v2/src/meter.c) · C file, 8 KB

```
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


… (the rest is in the original file)
```

## fp6\_v2/src/pump.c

[Open the file](output/fp6_v2/src/pump.c) · C file, 11 KB

```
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


… (the rest is in the original file)
```

## fp6\_v2/src/scenarios.txt

[Open the file](output/fp6_v2/src/scenarios.txt) · text, 2 KB

```
# FP-6 hostsim scenarios                       E. Gibson 2026-01-29
#
# duration s
# cap uF                         hold-up cap C14, 470 if left out
# eeprom blank | v18 ratio water_gal foam_ml trip_gal trip_ml hours
# at t  vbat V | vramp V ms | vfile file.csv | flow gpm | key FOAM/UP/DOWN/TRIP
#       chatter 0/1 | stall 0/1 | lowfoam 0/1 | link 0/1

scenario bench_sweep            # 0.5 % right across the range, upgraded unit
 duration 1800
 eeprom v18 5 187322.4 2840112 412.5 6190 388.2
 at 0    vbat 13.8
 at 3    flow 3
 at 4    key FOAM
 at 604  flow 5
 at 904  flow 10
 at 1104 flow 20
 at 1304 flow 50
 at 1454 flow 100
 at 1604 flow 150
 at 1754 flow 0

scenario mopup                  # 0.1 %, one or two forestry nozzles
 duration 3000
 eeprom v18 1 20410.9 291340 0 0 61.0
 at 0    vbat 13.6
 at 3    flow 3
 at 4    key FOAM
 at 1204 flow 8
 at 1804 flow 20
 at 2404 flow 40
 at 2904 flow 0

scenario two_lines              # 1.0 %, second line opens then both shut
 duration 600
 eeprom v18 10 88015.0 1650400 120.0 4500 201.4
 at 0    vbat 13.8
 at 3    flow 60
 at 4    key FOAM
 at 120  flow 170
 at 300  flow 20
 at 480  flow 0

scenario crank                  # truck restarted with water running from a second pump
 duration 240
 eeprom v18 5 115661.5 2351180 33.1 610 140.9
 at 0    vbat 12.4
 at 3    flow 25
 at 4    key FOAM
 at 60   vfile crank_unit118.csv
 at 120  vfile crank_unit118.csv
 at 180  vramp 0 40
 at 200  vbat 12.4

scenario faults
 duration 900
 eeprom v18 3 9120.4 150200 0 0 22.8
 at 0    vbat 13.8
 at 3    flow 30
 at 4    key FOAM
 at 100  chatter 1
 at 300  chatter 0
 at 330  link 0
 at 390  link 1
 at 420  stall 1
 at 470  stall 0
 at 480  key FOAM
 at 483  key FOAM
 at 600  lowfoam 1
 at 601  lowfoam 0
 at 660  lowfoam 1
```

## fp6\_v2/src/scenarios\_extra.txt

[Open the file](output/fp6_v2/src/scenarios_extra.txt) · text, 3 KB

```
# FP-6 extra scenarios for firmware 2.0. Same format as scenarios.txt.
#   ./fp6sim scenarios_extra.txt <scenario> <trace.csv>

scenario cold_sag               # C14 at its worst, 244 uF (-20 %, then 65 % at -20 degF).
 duration 60                    # 1.0 % at 140 gpm, pump near full speed, battery dies slowly
 cap 244
 eeprom v18 10 20000.0 1000000 10.0 500 12.0
 at 0    vbat 12.4
 at 2    flow 140
 at 3    key FOAM
 at 20   vramp 7.95 3000
 at 24   vramp 0 8000
 at 40   vbat 12.4

scenario pulls                  # ten battery pulls, 244 uF, some beside a routine save or a key
 duration 210
 cap 244
 eeprom v18 5 20000.0 1000000 10.0 500 12.0
 at 0      vbat 13.8
 at 1      flow 60
 at 2      key FOAM
 at 12.013 vbat 0
 at 20     vbat 13.8
 at 22     key FOAM
 at 33.207 vbat 0
 at 40     vbat 13.8
 at 42     key FOAM
 at 51     key TRIP
 at 51.25  vbat 0
 at 60     vbat 13.8
 at 62     key FOAM
 at 71     key UP
 at 71.21  vbat 0
 at 80     vbat 13.8
 at 82     key FOAM
 at 93.5   vramp 0 20
 at 100    vbat 13.8
 at 102    key FOAM
 at 113.6  vramp 0 200
 at 120    vbat 13.8
 at 122    key FOAM
 at 133.7  vramp 0 1000
 at 140    vbat 13.8
 at 141    vbat 0
 at 150    vbat 13.8
 at 150.1  vbat 0
 at 160    vbat 13.8
 at 162    key FOAM
 at 173.9  vbat 0
 at 190    vbat 13.8

scenario deep_start             # weak battery: 4.8 V for 0.3 s, longer than C14 can carry
 duration 90
 cap 244
 eeprom v18 5 20000.0 1000000 10.0 500 12.0
 at 0    vbat 12.2
 at 2    flow 25
 at 3    key FOAM
 at 40   vbat 4.8
 at 40.3 vbat 9.5
 at 42   vramp 13.7 600

scenario mid_flow               # 0.1 % above 59 gpm: 12 starts a minute against 5 gal
 duration 1200
 eeprom v18 1 20410.9 291340 0 0 61.0
 at 0    vbat 13.8
 at 3    flow 60
 at 4    key FOAM
 at 240  flow 80
 at 480  flow 100
 at 720  flow 120
 at 960  flow 150

scenario full_bore              # 1.0 % at 150 gpm on 13.8 V, 12.0 V, then 9.5 V
 duration 360
 eeprom v18 10 20410.9 291340 0 0 61.0
 at 0    vbat 13.8
 at 3    flow 150
 at 4    key FOAM
 at 120  vbat 12.0
 at 240  vbat 9.5

scenario toggling               # SR-2436: foam on and off every 1.5 s to stretch a jug
 duration 120
 eeprom v18 5 20410.9 291340 0 0 61.0
 at 0    vbat 13.8
 at 1    flow 10
 at 10   key FOAM
 at 11.5 key FOAM
 at 13   key FOAM
 at 14.5 key FOAM
 at 16   key FOAM
 at 17.5 key FOAM
 at 19   key FOAM
 at 20.5 key FOAM
 at 22   key FOAM
 at 23.5 key FOAM
 at 25   key FOAM
 at 26.5 key FOAM
 at 28   key FOAM
 at 29.5 key FOAM
 at 31   key FOAM
 at 32.5 key FOAM
 at 34   key FOAM
 at 35.5 key FOAM
 at 37   key FOAM
 at 38.5 key FOAM
 at 40   key FOAM

scenario breaker                # SR-2437: pump breaker out for four minutes, one small nozzle
 duration 420
 eeprom v18 5 28876.1 437185 0 0 49.5
 at 0    vbat 13.8
 at 3    flow 8
 at 4    key FOAM
 at 60   stall 1
 at 300  stall 0
 at 310  key FOAM
 at 315  key FOAM

scenario truck1                 # Rimrock unit 012 as it comes in: life water stuck
 duration 120
 eeprom v18 3 524288 4865999 1830.4 21800 512.6
 at 0    vbat 13.8
 at 3    flow 20
 at 4    key FOAM
 at 60   key TRIP

scenario junk                   # a 1.8 unit with a life total that reads "ovf"
 duration 30
 eeprom v18 5 5.0e9 2726921 120.5 2300 174.6
 at 0    vbat 13.8
 at 20   key UP

scenario blank                  # new board, nothing in EEPROM
 duration 30
 eeprom blank
 at 0    vbat 13.8
 at 20   key UP
```

## fp6\_v2/src/store.c

[Open the file](output/fp6_v2/src/store.c) · C file, 11 KB

```
/* ------------------------------------------------------------------------
 * store.c  -  totals and settings in EEPROM
 *
 * A ring of 39 slots from 0x020 up. 1.8's bytes at 0x000-0x01F are read once
 * on the first start and never written, so worn cells there do not matter and
 * a unit can go back to 1.8. Each slot is complete in itself:
 *
 *    0  seq       4   counts up, highest good slot wins
 *    4  trip_w0   4  }
 *    8  trip_f0   4  } written ahead of time
 *   12  version   1  }
 *   13  life_w    4  }
 *   17  life_f    4  } written when saving: 11 bytes, 1.8 ms each
 *   21  state     1  }  ratio | foam_on<<4 | totals_check<<5 | default<<6
 *   22  crc       2  }  CRC-16 over bytes 0-21
 *   24  resume    1     RESUME_TAG = power dipped for an engine start
 *
 * An erase takes as long as a write, and the hold-up capacitor has no time for
 * both, so two slots are always kept erased with their first 13 bytes already
 * in. A routine save may use one, the other is for PFAIL. A save that is cut
 * off fails its CRC and the one before it still stands.
 * --------------------------------------------------------------------- */
#include "fp6.h"

#define BASE       0x020u
#define SLOT       25u
#define NSLOT      39u                 /* 0x020-0x3EE                      */
#define VERSION    0x20u
#define P_VER      12u
#define P_DYN      13u
#define P_STATE    21u
#define P_CRC      22u
#define P_TAG      24u
#define RESUME_TAG 0x5Cu

/* limits from MEM-4, used to throw out impossible 1.8 figures             */
#define MAX_W      2000000000UL        /* 20,000,000 gal in 0.01 gal       */
#define MAX_F      500000000UL         /* 500,000 L in mL                  */

totals_t g_tot;

enum { IDLE, ERASE, HEAD, SAVE };
static uint8_t  op, pos, slot;         /* what is going on, and where      */
static uint32_t seq;                   /* for the slot being made ready    */
static uint8_t  img[P_TAG];            /* what the slot is meant to hold   */

static uint8_t  rdy[3];                /* slots ready to take a save       */
static uint8_t  nrdy;
static bool     stale;                 /* rdy[0] has the old trip figures  */
static uint8_t  next;                  /* next slot to make ready          */
static bool     want, pf;
static uint8_t  last = 0xFF;           /* slot last saved                  */

static uint16_t addr(uint8_t s, uint8_t p) { return (uint16_t)(BASE + (uint16_t)s * SLOT + p); }
static uint8_t  after(uint8_t s) { return (uint8_t)(s + 1u < NSLOT ? s + 1u : 0u); }

static void     put32(uint8_t *p, uint32_t v) { uint8_t i; for (i = 0; i < 4; i++) { p[i] = (uint8_t)v; v >>= 8; } }
static uint32_t get32(const uint8_t *p) { return p[0] | (uint32_t)p[1] << 8 | (uint32_t)p[2] << 16 | (uint32_t)p[3] << 24; }

static uint16_t img_crc(void)
{
    uint16_t c = 0xFFFFu;
    uint8_t i;
    for (i = 0; i < P_CRC; i++) c = crc16(c, img[i]);
    return c;
}

/* ---- saving ---------------------------------------------------------- */
static void begin_ready(void)
{
    slot = next;
    put32(img, seq);
    put32(img + 4, g_tot.trip_w0);
    put32(img + 8, g_tot.trip_f0);
    img[P_VER] = VERSION;
    op = ERASE; pos = 0;
}

static void begin_save(void)
{
    uint8_t i;
    uint16_t c;
    slot = rdy[0];
    rdy[0] = rdy[1]; rdy[1] = rdy[2]; nrdy--;
    /* The CRC has to match what is in the cells, so read the head back.   */
    for (i = 0; i < P_DYN; i++) img[i] = hal_ee_read(addr(slot, i));
    put32(img + P_DYN, g_tot.life_w);
    put32(img + P_DYN + 4, g_tot.life_f);
    img[P_STATE] = (uint8_t)(g_tot.ratio | g_tot.foam_on << 4 | g_tot.totals_check << 5 | g_tot.mem_default << 6);
    c = img_crc();
    img[P_CRC] = (uint8_t)c; img[P_CRC + 1] = (uint8_t)(c >> 8);
    op = SAVE; pos = P_DYN;
    want = false;
}

static bool same(uint8_t from, uint8_t to)
{
    for (; from < to; from++) if (hal_ee_read(addr(slot, from)) != img[from]) return false;
    return true;
}

/* One step: start at most one byte. Never waits.                          */
void store_poll(void)
{
    if (hal_ee_busy()) return;

    switch (op) {
    case ERASE:
        /* The state byte goes first: from then on the old record is refused
         * whatever its CRC says. Cells already blank are skipped.         */
        while (pos < SLOT) {
            uint16_t a = addr(slot, (uint8_t)((pos + P_STATE) % SLOT));
            pos++;
            if (hal_ee_read(a) != 0xFF) { hal_ee_start(a, 0xFF, EE_ERASE_ONLY); return; }
        }
        op = HEAD; pos = 0;
        return;
    case HEAD:
        if (pos < P_DYN) { hal_ee_start(addr(slot, pos), img[pos], EE_WRITE_ONLY); pos++; return; }
        op = IDLE;
        next = after(next);
        if (!same(0, P_DYN)) return;   /* worn cell: leave this slot out   */
        for (pos = P_DYN; pos < SLOT; pos++) if (hal_ee_read(addr(slot, pos)) != 0xFF) return;
        rdy[nrdy++] = slot;
        seq++;
        return;
    case SAVE:
        if (pos < P_TAG) { hal_ee_start(addr(slot, pos), img[pos], EE_WRITE_ONLY); pos++; return; }
        op = IDLE;
        if (same(0, P_TAG)) last = slot;
        else want = true;              /* did not take: use another slot   */
        return;
    default:
        break;
    }

    if (stale && nrdy == 3) {          /* new trip figures are in two slots */
        rdy[0] = rdy[1]; rdy[1] = rdy[2]; nrdy = 2;
        stale = false;
        want = true;
        return;
    }
    if (want && nrdy && (pf || (nrdy == 2 && !stale))) { begin_save(); return; }
    if (nrdy < (stale ? 3 : 2)) begin_ready();
}

void store_request(void) { want = true; }
bool store_idle(void)    { return op != SAVE && !want && !hal_ee_busy(); }

/* The trip figures are in the part written ahead, so both ready slots are
 * out of date. Keep one as cover for a power loss in the next 0.2 s (it would
 * save the totals right and lose only the key press) while two new ones are
 * made, then save.                                                        */
void store_trip_reset(void)
{
    if (op == ERASE || op == HEAD) op = IDLE;      /* start that slot again */
    if (nrdy > 1) nrdy = 1;
    stale = nrdy != 0;
    if (!stale) want = true;
}

void store_pfail(void)
{
    pf = true;
    /* A slot half made ready is dropped. A save half done is dropped too if
     * there is a ready slot for newer figures; if not it is let finish.   */
    if (op == ERASE || op == HEAD || (op == SAVE && nrdy)) op = IDLE;
    want = true;
}

void store_pfail_end(void) { pf = false; }

void store_mark_resume(void)
{
    if (last != 0xFF && !hal_ee_busy()) hal_ee_start(addr(last, P_TAG), RESUME_TAG, EE_WRITE_ONLY);
}

/* ---- loading --------------------------------------------------------- */
/* Reasons to doubt a 1.8 figure that looks all right, and star it (MEM-3):
 *   life water  from 32,768 gal one pulse, 1/58 gal, no longer fits a float.
 *               9 % slow to 262,144, 81 % fast to 524,288, then stopped.
 *               262144 here instead would star only the badly wrong ones.
 *   life foam   from 2,097,152 mL likewise, 5 % fast, 16 % slow past 8.4 M
 *   hours       at a save every 10 s, 277 hours of water is 100,000 writes
 *               on the same cells (unit 023)                              */
#define DOUBT_GAL  32768UL
#define DOUBT_ML   2097152UL
#define DOUBT_HRS  277u

/* 1.8 float at address a, times scale, to a whole number. Returns false for
 * anything that cannot be a total: negative, infinite, NaN or over max.   */
static bool float18(uint16_t a, uint8_t scale, uint32_t max, uint32_t *out)
{
    uint8_t b[4], i;
    uint32_t m;
    int16_t e;
    for (i = 0; i < 4; i++) b[i] = hal_ee_read((uint16_t)(a + i));
    *out = 0;
    m = get32(b);
    e = (int16_t)((m >> 23) & 0xFFu);
    if (e == 0) return (m & 0x7FFFFFFFUL) == 0;
    if (m & 0x80000000UL || e == 255) return false;
    m = ((m & 0x7FFFFFUL) | 0x800000UL) * scale;   /* under 2^31 for scale 100 */
    e = (int16_t)(e - 150);
    if (e > 0) {

… (the rest is in the original file)
```

## fp6\_v2/traces/bench\_sweep.csv

[Open the file](output/fp6_v2/traces/bench_sweep.csv) · CSV table, 385 KB

| t\_s | mcu\_on | vbat | vcap | pfail | flow\_gpm | water\_gal | foam\_ml | pump\_rpm | duty | starts | starts\_60s | disp\_flow | disp\_set\_pct | disp\_del\_pct | disp\_trip\_gal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 0 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.0 | 0.00 | 0.0 |
| 0.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 412.5 |
| 1.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 412.5 |
| 1.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 412.5 |
| 2.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 412.5 |
| 2.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 412.5 |
| 3.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 412.5 |
| 3.5 | 1 | 13.80 | 13.40 | 0 | 2.1 | 0.011 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 412.5 |
| 4.0 | 1 | 13.80 | 13.40 | 0 | 2.8 | 0.032 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 412.5 |
| 4.5 | 1 | 13.80 | 13.40 | 0 | 2.9 | 0.056 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 412.5 |
| 5.0 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.080 | 0.00 | 0 | 0 | 0 | 0 | 2.9 | 0.5 | 0.00 | 412.5 |
| 5.5 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.105 | 0.00 | 9 | 57 | 1 | 1 | 2.9 | 0.5 | 0.00 | 412.5 |
| 6.0 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.130 | 5.59 | 81 | 55 | 1 | 1 | 3.0 | 0.5 | 0.00 | 412.6 |
| 6.5 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.155 | 11.33 | 77 | 55 | 1 | 1 | 3.0 | 0.5 | 0.00 | 412.6 |
| 7.0 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.180 | 16.99 | 77 | 55 | 1 | 1 | 3.0 | 0.5 | 0.00 | 412.6 |
| 7.5 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.205 | 22.72 | 80 | 56 | 1 | 1 | 3.0 | 0.5 | 0.00 | 412.6 |
| 8.0 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.230 | 28.62 | 80 | 56 | 1 | 1 | 3.0 | 0.5 | 0.00 | 412.6 |
| 8.5 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.255 | 34.53 | 80 | 56 | 1 | 1 | 3.0 | 0.5 | 0.00 | 412.7 |
| 9.0 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.280 | 40.44 | 80 | 56 | 1 | 1 | 3.0 | 0.5 | 0.00 | 412.7 |
| 9.5 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.305 | 46.35 | 80 | 56 | 1 | 1 | 3.0 | 0.5 | 0.00 | 412.7 |
| 10.0 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.330 | 52.26 | 80 | 56 | 1 | 1 | 3.0 | 0.5 | 0.00 | 412.7 |
| 10.5 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.355 | 58.17 | 80 | 56 | 1 | 1 | 3.0 | 0.5 | 0.00 | 412.8 |
| 11.0 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.380 | 64.08 | 80 | 56 | 1 | 1 | 3.0 | 0.5 | 0.00 | 412.8 |
| 11.5 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.405 | 69.99 | 80 | 56 | 1 | 1 | 3.0 | 0.5 | 0.00 | 412.8 |
| 12.0 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.430 | 75.90 | 80 | 56 | 1 | 1 | 3.0 | 0.5 | 0.00 | 412.9 |
| 12.5 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.455 | 77.91 | 3 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 412.9 |
| 13.0 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.480 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 412.9 |
| 13.5 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.505 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 412.9 |
| 14.0 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.530 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.0 |
| 14.5 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.555 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.0 |
| 15.0 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.580 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.0 |
| 15.5 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.605 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.0 |
| 16.0 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.630 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.0 |
| 16.5 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.655 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.1 |
| 17.0 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.680 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.1 |
| 17.5 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.705 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.1 |
| 18.0 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.730 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.1 |
| 18.5 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.755 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.2 |
| 19.0 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.780 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.2 |
| 19.5 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.805 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.2 |
| 20.0 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.830 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.3 |
| 20.5 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.855 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.3 |
| 21.0 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.880 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.3 |
| 21.5 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.905 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.3 |
| 22.0 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.930 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.4 |
| 22.5 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.955 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.4 |
| 23.0 | 1 | 13.80 | 13.40 | 0 | 3.0 | 0.980 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.4 |
| 23.5 | 1 | 13.80 | 13.40 | 0 | 3.0 | 1.005 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.4 |
| 24.0 | 1 | 13.80 | 13.40 | 0 | 3.0 | 1.030 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.4 |
| 24.5 | 1 | 13.80 | 13.40 | 0 | 3.0 | 1.055 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.5 |
| 25.0 | 1 | 13.80 | 13.40 | 0 | 3.0 | 1.080 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.5 |
| 25.5 | 1 | 13.80 | 13.40 | 0 | 3.0 | 1.105 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.5 |
| 26.0 | 1 | 13.80 | 13.40 | 0 | 3.0 | 1.130 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.5 |
| 26.5 | 1 | 13.80 | 13.40 | 0 | 3.0 | 1.155 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.6 |
| 27.0 | 1 | 13.80 | 13.40 | 0 | 3.0 | 1.180 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.6 |
| 27.5 | 1 | 13.80 | 13.40 | 0 | 3.0 | 1.205 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.6 |
| 28.0 | 1 | 13.80 | 13.40 | 0 | 3.0 | 1.230 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.6 |
| 28.5 | 1 | 13.80 | 13.40 | 0 | 3.0 | 1.255 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.7 |
| 29.0 | 1 | 13.80 | 13.40 | 0 | 3.0 | 1.280 | 77.91 | 0 | 0 | 1 | 1 | 3.0 | 0.5 | 0.00 | 413.7 |

… (3,542 more rows and more columns in the original file)

## fp6\_v2/traces/crank.csv

[Open the file](output/fp6_v2/traces/crank.csv) · CSV table, 50 KB

| t\_s | mcu\_on | vbat | vcap | pfail | flow\_gpm | water\_gal | foam\_ml | pump\_rpm | duty | starts | starts\_60s | disp\_flow | disp\_set\_pct | disp\_del\_pct | disp\_trip\_gal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 0 | 12.40 | 12.00 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.0 | 0.00 | 0.0 |
| 0.5 | 1 | 12.40 | 12.00 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 33.1 |
| 1.0 | 1 | 12.40 | 12.00 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 33.1 |
| 1.5 | 1 | 12.40 | 12.00 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 33.1 |
| 2.0 | 1 | 12.40 | 12.00 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 33.1 |
| 2.5 | 1 | 12.40 | 12.00 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 33.1 |
| 3.0 | 1 | 12.40 | 12.00 | 0 | 0.1 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 33.1 |
| 3.5 | 1 | 12.40 | 12.00 | 0 | 17.9 | 0.090 | 0.00 | 0 | 0 | 0 | 0 | 14.7 | 0.5 | 0.00 | 33.1 |
| 4.0 | 1 | 12.40 | 12.00 | 0 | 23.0 | 0.264 | 0.00 | 0 | 0 | 0 | 0 | 20.6 | 0.5 | 0.00 | 33.2 |
| 4.5 | 1 | 12.40 | 12.00 | 0 | 24.4 | 0.463 | 0.00 | 0 | 0 | 0 | 0 | 23.9 | 0.5 | 0.00 | 33.5 |
| 5.0 | 1 | 12.40 | 12.00 | 0 | 24.8 | 0.669 | 0.00 | 0 | 0 | 0 | 0 | 24.5 | 0.5 | 0.00 | 33.6 |
| 5.5 | 1 | 12.40 | 12.00 | 0 | 25.0 | 0.876 | 0.00 | 9 | 64 | 1 | 1 | 24.8 | 0.5 | 0.00 | 33.9 |
| 6.0 | 1 | 12.40 | 12.00 | 0 | 25.0 | 1.084 | 5.59 | 82 | 62 | 1 | 1 | 24.9 | 0.5 | 0.00 | 34.1 |
| 6.5 | 1 | 12.40 | 12.00 | 0 | 25.0 | 1.293 | 11.48 | 79 | 62 | 1 | 1 | 24.9 | 0.5 | 0.00 | 34.3 |
| 7.0 | 1 | 12.40 | 12.00 | 0 | 25.0 | 1.501 | 17.32 | 79 | 62 | 1 | 1 | 24.9 | 0.5 | 0.00 | 34.5 |
| 7.5 | 1 | 12.40 | 12.00 | 0 | 25.0 | 1.709 | 23.15 | 79 | 62 | 1 | 1 | 24.9 | 0.5 | 0.00 | 34.7 |
| 8.0 | 1 | 12.40 | 12.00 | 0 | 25.0 | 1.918 | 28.99 | 79 | 62 | 1 | 1 | 24.9 | 0.5 | 0.00 | 34.9 |
| 8.5 | 1 | 12.40 | 12.00 | 0 | 25.0 | 2.126 | 34.83 | 79 | 62 | 1 | 1 | 24.9 | 0.5 | 0.00 | 35.1 |
| 9.0 | 1 | 12.40 | 12.00 | 0 | 25.0 | 2.334 | 40.66 | 79 | 62 | 1 | 1 | 24.9 | 0.5 | 0.00 | 35.3 |
| 9.5 | 1 | 12.40 | 12.00 | 0 | 25.0 | 2.543 | 46.50 | 79 | 62 | 1 | 1 | 24.9 | 0.5 | 0.00 | 35.6 |
| 10.0 | 1 | 12.40 | 12.00 | 0 | 25.0 | 2.751 | 52.34 | 79 | 62 | 1 | 1 | 24.9 | 0.5 | 0.00 | 35.7 |
| 10.5 | 1 | 12.40 | 12.00 | 0 | 25.0 | 2.959 | 58.18 | 79 | 62 | 1 | 1 | 24.9 | 0.5 | 0.00 | 36.0 |
| 11.0 | 1 | 12.40 | 12.00 | 0 | 25.0 | 3.168 | 64.01 | 79 | 62 | 1 | 1 | 24.9 | 0.5 | 0.00 | 36.1 |
| 11.5 | 1 | 12.40 | 12.00 | 0 | 25.0 | 3.376 | 69.85 | 79 | 62 | 1 | 1 | 24.9 | 0.5 | 0.00 | 36.4 |
| 12.0 | 1 | 12.40 | 12.00 | 0 | 25.0 | 3.584 | 75.69 | 79 | 62 | 1 | 1 | 24.9 | 0.5 | 0.00 | 36.6 |
| 12.5 | 1 | 12.40 | 12.00 | 0 | 25.0 | 3.793 | 77.90 | 4 | 0 | 1 | 1 | 24.9 | 0.5 | 0.00 | 36.8 |
| 13.0 | 1 | 12.40 | 12.00 | 0 | 25.0 | 4.001 | 77.90 | 0 | 0 | 1 | 1 | 24.9 | 0.5 | 0.00 | 37.0 |
| 13.5 | 1 | 12.40 | 12.00 | 0 | 25.0 | 4.209 | 77.90 | 0 | 0 | 1 | 1 | 24.9 | 0.5 | 0.00 | 37.2 |
| 14.0 | 1 | 12.40 | 12.00 | 0 | 25.0 | 4.418 | 77.90 | 0 | 0 | 1 | 1 | 24.9 | 0.5 | 0.00 | 37.4 |
| 14.5 | 1 | 12.40 | 12.00 | 0 | 25.0 | 4.626 | 77.90 | 0 | 0 | 1 | 1 | 24.9 | 0.5 | 0.00 | 37.6 |
| 15.0 | 1 | 12.40 | 12.00 | 0 | 25.0 | 4.834 | 77.90 | 0 | 44 | 2 | 2 | 24.9 | 0.5 | 0.50 | 37.8 |
| 15.5 | 1 | 12.40 | 12.00 | 0 | 25.0 | 5.043 | 81.35 | 79 | 62 | 2 | 2 | 24.9 | 0.5 | 0.50 | 38.1 |
| 16.0 | 1 | 12.40 | 12.00 | 0 | 25.0 | 5.251 | 87.18 | 79 | 62 | 2 | 2 | 24.9 | 0.5 | 0.50 | 38.2 |
| 16.5 | 1 | 12.40 | 12.00 | 0 | 25.0 | 5.459 | 93.01 | 79 | 62 | 2 | 2 | 24.9 | 0.5 | 0.50 | 38.5 |
| 17.0 | 1 | 12.40 | 12.00 | 0 | 25.0 | 5.668 | 98.85 | 79 | 62 | 2 | 2 | 24.9 | 0.5 | 0.50 | 38.6 |
| 17.5 | 1 | 12.40 | 12.00 | 0 | 25.0 | 5.876 | 104.69 | 79 | 62 | 2 | 2 | 24.9 | 0.5 | 0.50 | 38.9 |
| 18.0 | 1 | 12.40 | 12.00 | 0 | 25.0 | 6.084 | 110.60 | 82 | 63 | 2 | 2 | 24.9 | 0.5 | 0.50 | 39.0 |
| 18.5 | 1 | 12.40 | 12.00 | 0 | 25.0 | 6.293 | 116.53 | 80 | 63 | 2 | 2 | 24.9 | 0.5 | 0.50 | 39.3 |
| 19.0 | 1 | 12.40 | 12.00 | 0 | 25.0 | 6.501 | 122.52 | 80 | 62 | 2 | 2 | 24.9 | 0.5 | 0.50 | 39.5 |
| 19.5 | 1 | 12.40 | 12.00 | 0 | 25.0 | 6.709 | 128.45 | 82 | 63 | 2 | 2 | 24.9 | 0.5 | 0.50 | 39.7 |
| 20.0 | 1 | 12.40 | 12.00 | 0 | 25.0 | 6.918 | 134.37 | 80 | 63 | 2 | 2 | 24.9 | 0.5 | 0.50 | 39.9 |
| 20.5 | 1 | 12.40 | 12.00 | 0 | 25.0 | 7.126 | 140.36 | 80 | 62 | 2 | 2 | 24.9 | 0.5 | 0.50 | 40.1 |
| 21.0 | 1 | 12.40 | 12.00 | 0 | 25.0 | 7.334 | 146.29 | 82 | 63 | 2 | 2 | 24.9 | 0.5 | 0.50 | 40.3 |
| 21.5 | 1 | 12.40 | 12.00 | 0 | 25.0 | 7.543 | 152.22 | 80 | 63 | 2 | 2 | 24.9 | 0.5 | 0.50 | 40.5 |
| 22.0 | 1 | 12.40 | 12.00 | 0 | 25.0 | 7.751 | 154.39 | 4 | 0 | 2 | 2 | 24.9 | 0.5 | 0.50 | 40.7 |
| 22.5 | 1 | 12.40 | 12.00 | 0 | 25.0 | 7.959 | 154.39 | 0 | 0 | 2 | 2 | 24.9 | 0.5 | 0.50 | 41.0 |
| 23.0 | 1 | 12.40 | 12.00 | 0 | 25.0 | 8.168 | 154.39 | 0 | 0 | 2 | 2 | 24.9 | 0.5 | 0.50 | 41.1 |
| 23.5 | 1 | 12.40 | 12.00 | 0 | 25.0 | 8.376 | 154.39 | 0 | 0 | 2 | 2 | 24.9 | 0.5 | 0.50 | 41.4 |
| 24.0 | 1 | 12.40 | 12.00 | 0 | 25.0 | 8.584 | 154.39 | 0 | 0 | 2 | 2 | 24.9 | 0.5 | 0.50 | 41.6 |
| 24.5 | 1 | 12.40 | 12.00 | 0 | 25.0 | 8.793 | 154.39 | 0 | 23 | 3 | 3 | 24.9 | 0.5 | 0.50 | 41.8 |
| 25.0 | 1 | 12.40 | 12.00 | 0 | 25.0 | 9.001 | 156.33 | 78 | 63 | 3 | 3 | 24.9 | 0.5 | 0.50 | 42.0 |
| 25.5 | 1 | 12.40 | 12.00 | 0 | 25.0 | 9.209 | 162.31 | 82 | 63 | 3 | 3 | 24.9 | 0.5 | 0.50 | 42.2 |
| 26.0 | 1 | 12.40 | 12.00 | 0 | 25.0 | 9.418 | 168.37 | 82 | 63 | 3 | 3 | 24.9 | 0.5 | 0.50 | 42.4 |
| 26.5 | 1 | 12.40 | 12.00 | 0 | 25.0 | 9.626 | 174.41 | 80 | 62 | 3 | 3 | 24.9 | 0.5 | 0.50 | 42.6 |
| 27.0 | 1 | 12.40 | 12.00 | 0 | 25.0 | 9.834 | 180.33 | 82 | 63 | 3 | 3 | 24.9 | 0.5 | 0.50 | 42.8 |
| 27.5 | 1 | 12.40 | 12.00 | 0 | 25.0 | 10.043 | 186.26 | 80 | 63 | 3 | 3 | 24.9 | 0.5 | 0.50 | 43.0 |
| 28.0 | 1 | 12.40 | 12.00 | 0 | 25.0 | 10.251 | 192.25 | 80 | 62 | 3 | 3 | 24.9 | 0.5 | 0.50 | 43.2 |
| 28.5 | 1 | 12.40 | 12.00 | 0 | 25.0 | 10.459 | 198.18 | 82 | 63 | 3 | 3 | 24.9 | 0.5 | 0.50 | 43.5 |
| 29.0 | 1 | 12.40 | 12.00 | 0 | 25.0 | 10.668 | 204.10 | 80 | 63 | 3 | 3 | 24.9 | 0.5 | 0.50 | 43.6 |

… (422 more rows and more columns in the original file)

## fp6\_v2/traces/extra\_blank.csv

[Open the file](output/fp6_v2/traces/extra_blank.csv) · CSV table, 5 KB

| t\_s | mcu\_on | vbat | vcap | pfail | flow\_gpm | water\_gal | foam\_ml | pump\_rpm | duty | starts | starts\_60s | disp\_flow | disp\_set\_pct | disp\_del\_pct | disp\_trip\_gal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 0 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.0 | 0.00 | 0.0 |
| 0.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 1.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 1.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 2.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 2.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 3.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 3.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 4.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 4.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 5.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 5.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 6.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 6.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 7.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 7.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 8.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 8.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 9.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 9.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 10.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 10.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 11.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 11.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 12.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 12.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 13.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 13.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 14.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 14.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 15.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 15.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 16.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 16.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 17.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 17.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 18.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 18.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 19.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 19.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 20.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 20.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 0.0 |
| 21.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 0.0 |
| 21.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 0.0 |
| 22.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 0.0 |
| 22.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 0.0 |
| 23.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 0.0 |
| 23.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 0.0 |
| 24.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 0.0 |
| 24.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 0.0 |
| 25.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 0.0 |
| 25.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 0.0 |
| 26.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 0.0 |
| 26.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 0.0 |
| 27.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 0.0 |
| 27.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 0.0 |
| 28.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 0.0 |
| 28.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 0.0 |
| 29.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 0.0 |

… (2 more rows and more columns in the original file)

## fp6\_v2/traces/extra\_breaker.csv

[Open the file](output/fp6_v2/traces/extra_breaker.csv) · CSV table, 82 KB

| t\_s | mcu\_on | vbat | vcap | pfail | flow\_gpm | water\_gal | foam\_ml | pump\_rpm | duty | starts | starts\_60s | disp\_flow | disp\_set\_pct | disp\_del\_pct | disp\_trip\_gal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 0 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.0 | 0.00 | 0.0 |
| 0.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 1.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 1.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 2.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 2.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 3.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 3.5 | 1 | 13.80 | 13.40 | 0 | 5.7 | 0.029 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 4.0 | 1 | 13.80 | 13.40 | 0 | 7.3 | 0.085 | 0.00 | 0 | 0 | 0 | 0 | 6.4 | 0.5 | 0.00 | 0.0 |
| 4.5 | 1 | 13.80 | 13.40 | 0 | 7.8 | 0.148 | 0.00 | 0 | 0 | 0 | 0 | 7.4 | 0.5 | 0.00 | 0.1 |
| 5.0 | 1 | 13.80 | 13.40 | 0 | 7.9 | 0.214 | 0.00 | 0 | 0 | 0 | 0 | 7.8 | 0.5 | 0.00 | 0.1 |
| 5.5 | 1 | 13.80 | 13.40 | 0 | 8.0 | 0.280 | 0.00 | 9 | 57 | 1 | 1 | 7.9 | 0.5 | 0.00 | 0.2 |
| 6.0 | 1 | 13.80 | 13.40 | 0 | 8.0 | 0.347 | 5.59 | 81 | 55 | 1 | 1 | 8.0 | 0.5 | 0.00 | 0.3 |
| 6.5 | 1 | 13.80 | 13.40 | 0 | 8.0 | 0.414 | 11.33 | 77 | 55 | 1 | 1 | 8.0 | 0.5 | 0.00 | 0.3 |
| 7.0 | 1 | 13.80 | 13.40 | 0 | 8.0 | 0.480 | 16.99 | 77 | 55 | 1 | 1 | 8.0 | 0.5 | 0.00 | 0.4 |
| 7.5 | 1 | 13.80 | 13.40 | 0 | 8.0 | 0.547 | 22.72 | 80 | 56 | 1 | 1 | 8.0 | 0.5 | 0.00 | 0.5 |
| 8.0 | 1 | 13.80 | 13.40 | 0 | 8.0 | 0.614 | 28.62 | 80 | 56 | 1 | 1 | 8.0 | 0.5 | 0.00 | 0.5 |
| 8.5 | 1 | 13.80 | 13.40 | 0 | 8.0 | 0.680 | 34.53 | 80 | 56 | 1 | 1 | 8.0 | 0.5 | 0.00 | 0.6 |
| 9.0 | 1 | 13.80 | 13.40 | 0 | 8.0 | 0.747 | 40.44 | 80 | 56 | 1 | 1 | 8.0 | 0.5 | 0.00 | 0.7 |
| 9.5 | 1 | 13.80 | 13.40 | 0 | 8.0 | 0.814 | 46.35 | 80 | 56 | 1 | 1 | 8.0 | 0.5 | 0.00 | 0.7 |
| 10.0 | 1 | 13.80 | 13.40 | 0 | 8.0 | 0.880 | 52.26 | 80 | 56 | 1 | 1 | 8.0 | 0.5 | 0.00 | 0.8 |
| 10.5 | 1 | 13.80 | 13.40 | 0 | 8.0 | 0.947 | 58.17 | 80 | 56 | 1 | 1 | 8.0 | 0.5 | 0.00 | 0.9 |
| 11.0 | 1 | 13.80 | 13.40 | 0 | 8.0 | 1.014 | 64.08 | 80 | 56 | 1 | 1 | 8.0 | 0.5 | 0.00 | 0.9 |
| 11.5 | 1 | 13.80 | 13.40 | 0 | 8.0 | 1.080 | 69.99 | 80 | 56 | 1 | 1 | 8.0 | 0.5 | 0.00 | 1.0 |
| 12.0 | 1 | 13.80 | 13.40 | 0 | 8.0 | 1.147 | 75.90 | 80 | 56 | 1 | 1 | 8.0 | 0.5 | 0.00 | 1.1 |
| 12.5 | 1 | 13.80 | 13.40 | 0 | 8.0 | 1.214 | 77.91 | 3 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 1.1 |
| 13.0 | 1 | 13.80 | 13.40 | 0 | 8.0 | 1.280 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 1.2 |
| 13.5 | 1 | 13.80 | 13.40 | 0 | 8.0 | 1.347 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 1.3 |
| 14.0 | 1 | 13.80 | 13.40 | 0 | 8.0 | 1.414 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 1.3 |
| 14.5 | 1 | 13.80 | 13.40 | 0 | 8.0 | 1.480 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 1.4 |
| 15.0 | 1 | 13.80 | 13.40 | 0 | 8.0 | 1.547 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 1.5 |
| 15.5 | 1 | 13.80 | 13.40 | 0 | 8.0 | 1.614 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 1.5 |
| 16.0 | 1 | 13.80 | 13.40 | 0 | 8.0 | 1.680 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 1.6 |
| 16.5 | 1 | 13.80 | 13.40 | 0 | 8.0 | 1.747 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 1.7 |
| 17.0 | 1 | 13.80 | 13.40 | 0 | 8.0 | 1.814 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 1.7 |
| 17.5 | 1 | 13.80 | 13.40 | 0 | 8.0 | 1.880 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 1.8 |
| 18.0 | 1 | 13.80 | 13.40 | 0 | 8.0 | 1.947 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 1.9 |
| 18.5 | 1 | 13.80 | 13.40 | 0 | 8.0 | 2.014 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 1.9 |
| 19.0 | 1 | 13.80 | 13.40 | 0 | 8.0 | 2.080 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 2.0 |
| 19.5 | 1 | 13.80 | 13.40 | 0 | 8.0 | 2.147 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 2.1 |
| 20.0 | 1 | 13.80 | 13.40 | 0 | 8.0 | 2.214 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 2.1 |
| 20.5 | 1 | 13.80 | 13.40 | 0 | 8.0 | 2.280 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 2.2 |
| 21.0 | 1 | 13.80 | 13.40 | 0 | 8.0 | 2.347 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 2.3 |
| 21.5 | 1 | 13.80 | 13.40 | 0 | 8.0 | 2.414 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 2.3 |
| 22.0 | 1 | 13.80 | 13.40 | 0 | 8.0 | 2.480 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 2.4 |
| 22.5 | 1 | 13.80 | 13.40 | 0 | 8.0 | 2.547 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 2.5 |
| 23.0 | 1 | 13.80 | 13.40 | 0 | 8.0 | 2.614 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 2.5 |
| 23.5 | 1 | 13.80 | 13.40 | 0 | 8.0 | 2.680 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 2.6 |
| 24.0 | 1 | 13.80 | 13.40 | 0 | 8.0 | 2.747 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 2.7 |
| 24.5 | 1 | 13.80 | 13.40 | 0 | 8.0 | 2.814 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 2.7 |
| 25.0 | 1 | 13.80 | 13.40 | 0 | 8.0 | 2.880 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 2.8 |
| 25.5 | 1 | 13.80 | 13.40 | 0 | 8.0 | 2.947 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 2.9 |
| 26.0 | 1 | 13.80 | 13.40 | 0 | 8.0 | 3.014 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 2.9 |
| 26.5 | 1 | 13.80 | 13.40 | 0 | 8.0 | 3.080 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 3.0 |
| 27.0 | 1 | 13.80 | 13.40 | 0 | 8.0 | 3.147 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 3.1 |
| 27.5 | 1 | 13.80 | 13.40 | 0 | 8.0 | 3.214 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 3.1 |
| 28.0 | 1 | 13.80 | 13.40 | 0 | 8.0 | 3.280 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 3.2 |
| 28.5 | 1 | 13.80 | 13.40 | 0 | 8.0 | 3.347 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 3.3 |
| 29.0 | 1 | 13.80 | 13.40 | 0 | 8.0 | 3.414 | 77.91 | 0 | 0 | 1 | 1 | 8.0 | 0.5 | 0.00 | 3.3 |

… (782 more rows and more columns in the original file)

## fp6\_v2/traces/extra\_cold\_sag.csv

[Open the file](output/fp6_v2/traces/extra_cold_sag.csv) · CSV table, 13 KB

| t\_s | mcu\_on | vbat | vcap | pfail | flow\_gpm | water\_gal | foam\_ml | pump\_rpm | duty | starts | starts\_60s | disp\_flow | disp\_set\_pct | disp\_del\_pct | disp\_trip\_gal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 0 | 12.40 | 12.00 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.0 | 0.00 | 0.0 |
| 0.5 | 1 | 12.40 | 12.00 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 1.0 | 0.00 | 10.0 |
| 1.0 | 1 | 12.40 | 12.00 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 1.0 | 0.00 | 10.0 |
| 1.5 | 1 | 12.40 | 12.00 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 1.0 | 0.00 | 10.0 |
| 2.0 | 1 | 12.40 | 12.00 | 0 | 0.4 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 1.0 | 0.00 | 10.0 |
| 2.5 | 1 | 12.40 | 12.00 | 0 | 100.1 | 0.504 | 0.00 | 0 | 0 | 0 | 0 | 91.7 | 1.0 | 0.00 | 10.4 |
| 3.0 | 1 | 12.40 | 12.00 | 0 | 128.6 | 1.481 | 0.00 | 0 | 0 | 0 | 0 | 122.2 | 1.0 | 0.00 | 11.1 |
| 3.5 | 1 | 12.40 | 12.00 | 0 | 136.7 | 2.593 | 0.00 | 0 | 0 | 0 | 0 | 135.9 | 1.0 | 0.00 | 12.4 |
| 4.0 | 1 | 12.40 | 12.00 | 0 | 139.1 | 3.744 | 0.00 | 0 | 0 | 0 | 0 | 138.4 | 1.0 | 0.00 | 13.4 |
| 4.5 | 1 | 12.40 | 12.00 | 0 | 139.7 | 4.906 | 0.00 | 0 | 0 | 0 | 0 | 139.5 | 1.0 | 0.00 | 14.8 |
| 5.0 | 1 | 12.40 | 12.00 | 0 | 139.9 | 6.072 | 0.00 | 0 | 0 | 0 | 0 | 139.6 | 1.0 | 0.00 | 15.7 |
| 5.5 | 1 | 12.40 | 12.00 | 0 | 140.0 | 7.238 | 4.42 | 253 | 178 | 1 | 1 | 139.8 | 1.0 | 0.00 | 17.1 |
| 6.0 | 1 | 12.40 | 12.00 | 0 | 140.0 | 8.405 | 38.20 | 498 | 221 | 1 | 1 | 139.8 | 1.0 | 0.00 | 18.0 |
| 6.5 | 1 | 12.40 | 12.00 | 0 | 140.0 | 9.571 | 79.44 | 551 | 240 | 1 | 1 | 139.8 | 1.0 | 0.00 | 19.4 |
| 7.0 | 1 | 12.40 | 12.00 | 0 | 140.0 | 10.738 | 124.09 | 587 | 249 | 1 | 1 | 139.8 | 1.0 | 0.00 | 20.4 |
| 7.5 | 1 | 12.40 | 12.00 | 0 | 140.0 | 11.905 | 169.86 | 591 | 250 | 1 | 1 | 139.8 | 1.0 | 0.00 | 21.7 |
| 8.0 | 1 | 12.40 | 12.00 | 0 | 140.0 | 13.071 | 215.71 | 591 | 250 | 1 | 1 | 139.8 | 1.0 | 0.00 | 22.7 |
| 8.5 | 1 | 12.40 | 12.00 | 0 | 140.0 | 14.238 | 261.54 | 591 | 250 | 1 | 1 | 139.8 | 1.0 | 0.00 | 24.1 |
| 9.0 | 1 | 12.40 | 12.00 | 0 | 140.0 | 15.405 | 307.38 | 591 | 250 | 1 | 1 | 139.8 | 1.0 | 0.00 | 25.0 |
| 9.5 | 1 | 12.40 | 12.00 | 0 | 140.0 | 16.571 | 353.21 | 591 | 250 | 1 | 1 | 139.8 | 1.0 | 0.00 | 26.4 |
| 10.0 | 1 | 12.40 | 12.00 | 0 | 140.0 | 17.738 | 399.04 | 591 | 250 | 1 | 1 | 139.8 | 1.0 | 0.00 | 27.3 |
| 10.5 | 1 | 12.40 | 12.00 | 0 | 140.0 | 18.905 | 444.87 | 591 | 250 | 1 | 1 | 139.8 | 1.0 | 0.92 | 28.7 |
| 11.0 | 1 | 12.40 | 12.00 | 0 | 140.0 | 20.071 | 490.70 | 591 | 250 | 1 | 1 | 139.8 | 1.0 | 0.92 | 29.7 |
| 11.5 | 1 | 12.40 | 12.00 | 0 | 140.0 | 21.238 | 536.54 | 591 | 250 | 1 | 1 | 139.8 | 1.0 | 0.92 | 31.1 |
| 12.0 | 1 | 12.40 | 12.00 | 0 | 140.0 | 22.405 | 582.37 | 591 | 250 | 1 | 1 | 139.8 | 1.0 | 0.92 | 32.0 |
| 12.5 | 1 | 12.40 | 12.00 | 0 | 140.0 | 23.571 | 628.20 | 591 | 250 | 1 | 1 | 139.8 | 1.0 | 0.92 | 33.4 |
| 13.0 | 1 | 12.40 | 12.00 | 0 | 140.0 | 24.738 | 674.04 | 591 | 250 | 1 | 1 | 139.8 | 1.0 | 0.92 | 34.3 |
| 13.5 | 1 | 12.40 | 12.00 | 0 | 140.0 | 25.905 | 719.87 | 591 | 250 | 1 | 1 | 139.8 | 1.0 | 0.92 | 35.7 |
| 14.0 | 1 | 12.40 | 12.00 | 0 | 140.0 | 27.071 | 765.70 | 591 | 250 | 1 | 1 | 139.8 | 1.0 | 0.92 | 36.7 |
| 14.5 | 1 | 12.40 | 12.00 | 0 | 140.0 | 28.238 | 811.53 | 591 | 250 | 1 | 1 | 139.8 | 1.0 | 0.92 | 38.1 |
| 15.0 | 1 | 12.40 | 12.00 | 0 | 140.0 | 29.405 | 857.37 | 591 | 250 | 1 | 1 | 139.8 | 1.0 | 0.92 | 39.0 |
| 15.5 | 1 | 12.40 | 12.00 | 0 | 140.0 | 30.571 | 903.20 | 591 | 250 | 1 | 1 | 139.8 | 1.0 | 0.98 | 40.4 |
| 16.0 | 1 | 12.40 | 12.00 | 0 | 140.0 | 31.738 | 949.04 | 591 | 250 | 1 | 1 | 139.8 | 1.0 | 0.98 | 41.3 |
| 16.5 | 1 | 12.40 | 12.00 | 0 | 140.0 | 32.905 | 994.87 | 591 | 250 | 1 | 1 | 139.8 | 1.0 | 0.98 | 42.7 |
| 17.0 | 1 | 12.40 | 12.00 | 0 | 140.0 | 34.071 | 1040.70 | 591 | 250 | 1 | 1 | 139.8 | 1.0 | 0.98 | 43.6 |
| 17.5 | 1 | 12.40 | 12.00 | 0 | 140.0 | 35.238 | 1086.53 | 591 | 250 | 1 | 1 | 139.8 | 1.0 | 0.98 | 45.1 |
| 18.0 | 1 | 12.40 | 12.00 | 0 | 140.0 | 36.405 | 1132.36 | 591 | 250 | 1 | 1 | 139.8 | 1.0 | 0.98 | 46.0 |
| 18.5 | 1 | 12.40 | 12.00 | 0 | 140.0 | 37.571 | 1178.20 | 591 | 250 | 1 | 1 | 139.8 | 1.0 | 0.98 | 47.4 |
| 19.0 | 1 | 12.40 | 12.00 | 0 | 140.0 | 38.738 | 1224.03 | 591 | 250 | 1 | 1 | 139.8 | 1.0 | 0.98 | 48.3 |
| 19.5 | 1 | 12.40 | 12.00 | 0 | 140.0 | 39.905 | 1269.86 | 591 | 250 | 1 | 1 | 139.8 | 1.0 | 0.98 | 49.7 |
| 20.0 | 1 | 12.40 | 12.00 | 0 | 140.0 | 41.071 | 1315.70 | 591 | 250 | 1 | 1 | 139.8 | 1.0 | 0.98 | 50.6 |
| 20.5 | 1 | 11.66 | 11.26 | 0 | 140.0 | 42.238 | 1361.18 | 572 | 255 | 1 | 1 | 139.8 | 1.0 | 1.00 | 52.0 |
| 21.0 | 1 | 10.92 | 10.52 | 0 | 140.0 | 43.405 | 1404.30 | 532 | 255 | 1 | 1 | 139.8 | 1.0 | 1.00 | 53.0 |
| 21.5 | 1 | 10.18 | 9.78 | 0 | 140.0 | 44.571 | 1444.46 | 490 | 255 | 1 | 1 | 139.8 | 1.0 | 1.00 | 54.4 |
| 22.0 | 1 | 9.43 | 9.03 | 0 | 140.0 | 45.738 | 1481.59 | 449 | 255 | 1 | 1 | 139.8 | 1.0 | 1.00 | 55.3 |
| 22.5 | 1 | 8.69 | 8.29 | 0 | 140.0 | 46.905 | 1515.66 | 407 | 255 | 1 | 1 | 139.8 | 1.0 | 1.00 | 56.7 |
| 23.0 | 1 | 7.95 | 7.55 | 0 | 140.0 | 48.071 | 1546.53 | 365 | 255 | 1 | 1 | 139.8 | 1.0 | 1.00 | 57.6 |
| 23.5 | 1 | 7.95 | 7.55 | 0 | 140.0 | 49.238 | 1575.10 | 356 | 255 | 1 | 1 | 139.8 | 1.0 | 1.00 | 59.0 |
| 24.0 | 1 | 7.95 | 7.55 | 0 | 140.0 | 50.405 | 1603.49 | 356 | 255 | 1 | 1 | 139.8 | 1.0 | 1.00 | 60.0 |
| 24.5 | 1 | 7.45 | 7.05 | 1 | 140.0 | 51.571 | 1612.15 | 8 | 0 | 1 | 1 | 139.8 | 1.0 | 1.00 | 60.0 |
| 25.0 | 1 | 6.96 | 6.56 | 1 | 140.0 | 52.738 | 1612.15 | 0 | 0 | 1 | 1 | 139.8 | 1.0 | 1.00 | 60.0 |
| 25.5 | 1 | 6.46 | 6.06 | 1 | 140.0 | 53.905 | 1612.15 | 0 | 0 | 1 | 1 | 139.8 | 1.0 | 1.00 | 60.0 |
| 26.0 | 1 | 5.96 | 5.56 | 1 | 140.0 | 55.071 | 1612.15 | 0 | 0 | 1 | 1 | 139.8 | 1.0 | 1.00 | 60.0 |
| 26.5 | 1 | 5.47 | 5.07 | 1 | 140.0 | 56.238 | 1612.15 | 0 | 0 | 1 | 1 | 139.8 | 1.0 | 1.00 | 60.0 |
| 27.0 | 0 | 4.97 | 4.57 | 1 | 140.0 | 57.405 | 1612.15 | 0 | 0 | 1 | 1 | 139.8 | 1.0 | 1.00 | 60.0 |
| 27.5 | 0 | 4.47 | 4.07 | 1 | 140.0 | 58.571 | 1612.15 | 0 | 0 | 1 | 1 | 139.8 | 1.0 | 1.00 | 60.0 |
| 28.0 | 0 | 3.98 | 3.58 | 1 | 140.0 | 59.738 | 1612.15 | 0 | 0 | 1 | 1 | 139.8 | 1.0 | 1.00 | 60.0 |
| 28.5 | 0 | 3.48 | 3.08 | 1 | 140.0 | 60.905 | 1612.15 | 0 | 0 | 1 | 1 | 139.8 | 1.0 | 1.00 | 60.0 |
| 29.0 | 0 | 2.98 | 2.58 | 1 | 140.0 | 62.071 | 1612.15 | 0 | 0 | 1 | 1 | 139.8 | 1.0 | 1.00 | 60.0 |

… (62 more rows and more columns in the original file)

## fp6\_v2/traces/extra\_deep\_start.csv

[Open the file](output/fp6_v2/traces/extra_deep_start.csv) · CSV table, 18 KB

| t\_s | mcu\_on | vbat | vcap | pfail | flow\_gpm | water\_gal | foam\_ml | pump\_rpm | duty | starts | starts\_60s | disp\_flow | disp\_set\_pct | disp\_del\_pct | disp\_trip\_gal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 0 | 12.20 | 11.80 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.0 | 0.00 | 0.0 |
| 0.5 | 1 | 12.20 | 11.80 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 10.0 |
| 1.0 | 1 | 12.20 | 11.80 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 10.0 |
| 1.5 | 1 | 12.20 | 11.80 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 10.0 |
| 2.0 | 1 | 12.20 | 11.80 | 0 | 0.1 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 10.0 |
| 2.5 | 1 | 12.20 | 11.80 | 0 | 17.9 | 0.090 | 0.00 | 0 | 0 | 0 | 0 | 14.7 | 0.5 | 0.00 | 10.0 |
| 3.0 | 1 | 12.20 | 11.80 | 0 | 23.0 | 0.264 | 0.00 | 0 | 0 | 0 | 0 | 20.6 | 0.5 | 0.00 | 10.1 |
| 3.5 | 1 | 12.20 | 11.80 | 0 | 24.4 | 0.463 | 0.00 | 0 | 0 | 0 | 0 | 23.9 | 0.5 | 0.00 | 10.4 |
| 4.0 | 1 | 12.20 | 11.80 | 0 | 24.8 | 0.669 | 0.00 | 0 | 0 | 0 | 0 | 24.5 | 0.5 | 0.00 | 10.5 |
| 4.5 | 1 | 12.20 | 11.80 | 0 | 25.0 | 0.876 | 0.00 | 0 | 0 | 0 | 0 | 24.8 | 0.5 | 0.00 | 10.8 |
| 5.0 | 1 | 12.20 | 11.80 | 0 | 25.0 | 1.084 | 0.00 | 0 | 0 | 0 | 0 | 24.9 | 0.5 | 0.00 | 11.0 |
| 5.5 | 1 | 12.20 | 11.80 | 0 | 25.0 | 1.293 | 0.00 | 9 | 65 | 1 | 1 | 24.9 | 0.5 | 0.00 | 11.2 |
| 6.0 | 1 | 12.20 | 11.80 | 0 | 25.0 | 1.501 | 5.58 | 82 | 63 | 1 | 1 | 24.9 | 0.5 | 0.00 | 11.4 |
| 6.5 | 1 | 12.20 | 11.80 | 0 | 25.0 | 1.709 | 11.47 | 79 | 63 | 1 | 1 | 24.9 | 0.5 | 0.00 | 11.6 |
| 7.0 | 1 | 12.20 | 11.80 | 0 | 25.0 | 1.918 | 17.30 | 79 | 63 | 1 | 1 | 24.9 | 0.5 | 0.00 | 11.8 |
| 7.5 | 1 | 12.20 | 11.80 | 0 | 25.0 | 2.126 | 23.14 | 79 | 63 | 1 | 1 | 24.9 | 0.5 | 0.00 | 12.0 |
| 8.0 | 1 | 12.20 | 11.80 | 0 | 25.0 | 2.334 | 28.97 | 79 | 63 | 1 | 1 | 24.9 | 0.5 | 0.00 | 12.2 |
| 8.5 | 1 | 12.20 | 11.80 | 0 | 25.0 | 2.543 | 34.81 | 79 | 63 | 1 | 1 | 24.9 | 0.5 | 0.00 | 12.5 |
| 9.0 | 1 | 12.20 | 11.80 | 0 | 25.0 | 2.751 | 40.64 | 79 | 63 | 1 | 1 | 24.9 | 0.5 | 0.00 | 12.6 |
| 9.5 | 1 | 12.20 | 11.80 | 0 | 25.0 | 2.959 | 46.47 | 79 | 63 | 1 | 1 | 24.9 | 0.5 | 0.00 | 12.9 |
| 10.0 | 1 | 12.20 | 11.80 | 0 | 25.0 | 3.168 | 52.31 | 79 | 63 | 1 | 1 | 24.9 | 0.5 | 0.00 | 13.0 |
| 10.5 | 1 | 12.20 | 11.80 | 0 | 25.0 | 3.376 | 58.14 | 79 | 63 | 1 | 1 | 24.9 | 0.5 | 0.00 | 13.3 |
| 11.0 | 1 | 12.20 | 11.80 | 0 | 25.0 | 3.584 | 63.97 | 79 | 63 | 1 | 1 | 24.9 | 0.5 | 0.00 | 13.5 |
| 11.5 | 1 | 12.20 | 11.80 | 0 | 25.0 | 3.793 | 69.81 | 79 | 63 | 1 | 1 | 24.9 | 0.5 | 0.00 | 13.7 |
| 12.0 | 1 | 12.20 | 11.80 | 0 | 25.0 | 4.001 | 75.64 | 79 | 63 | 1 | 1 | 24.9 | 0.5 | 0.00 | 13.9 |
| 12.5 | 1 | 12.20 | 11.80 | 0 | 25.0 | 4.209 | 77.86 | 4 | 0 | 1 | 1 | 24.9 | 0.5 | 0.00 | 14.1 |
| 13.0 | 1 | 12.20 | 11.80 | 0 | 25.0 | 4.418 | 77.86 | 0 | 0 | 1 | 1 | 24.9 | 0.5 | 0.00 | 14.3 |
| 13.5 | 1 | 12.20 | 11.80 | 0 | 25.0 | 4.626 | 77.86 | 0 | 0 | 1 | 1 | 24.9 | 0.5 | 0.00 | 14.5 |
| 14.0 | 1 | 12.20 | 11.80 | 0 | 25.0 | 4.834 | 77.86 | 0 | 0 | 1 | 1 | 24.9 | 0.5 | 0.00 | 14.7 |
| 14.5 | 1 | 12.20 | 11.80 | 0 | 25.0 | 5.043 | 77.86 | 0 | 0 | 1 | 1 | 24.9 | 0.5 | 0.00 | 15.0 |
| 15.0 | 1 | 12.20 | 11.80 | 0 | 25.0 | 5.251 | 77.86 | 0 | 45 | 2 | 2 | 24.9 | 0.5 | 0.50 | 15.1 |
| 15.5 | 1 | 12.20 | 11.80 | 0 | 25.0 | 5.459 | 81.30 | 79 | 63 | 2 | 2 | 24.9 | 0.5 | 0.50 | 15.4 |
| 16.0 | 1 | 12.20 | 11.80 | 0 | 25.0 | 5.668 | 87.12 | 79 | 63 | 2 | 2 | 24.9 | 0.5 | 0.50 | 15.5 |
| 16.5 | 1 | 12.20 | 11.80 | 0 | 25.0 | 5.876 | 92.95 | 79 | 63 | 2 | 2 | 24.9 | 0.5 | 0.50 | 15.8 |
| 17.0 | 1 | 12.20 | 11.80 | 0 | 25.0 | 6.084 | 98.79 | 79 | 63 | 2 | 2 | 24.9 | 0.5 | 0.50 | 15.9 |
| 17.5 | 1 | 12.20 | 11.80 | 0 | 25.0 | 6.293 | 104.62 | 79 | 63 | 2 | 2 | 24.9 | 0.5 | 0.50 | 16.2 |
| 18.0 | 1 | 12.20 | 11.80 | 0 | 25.0 | 6.501 | 110.60 | 80 | 63 | 2 | 2 | 24.9 | 0.5 | 0.50 | 16.4 |
| 18.5 | 1 | 12.20 | 11.80 | 0 | 25.0 | 6.709 | 116.50 | 81 | 64 | 2 | 2 | 24.9 | 0.5 | 0.50 | 16.6 |
| 19.0 | 1 | 12.20 | 11.80 | 0 | 25.0 | 6.918 | 122.45 | 79 | 63 | 2 | 2 | 24.9 | 0.5 | 0.50 | 16.8 |
| 19.5 | 1 | 12.20 | 11.80 | 0 | 25.0 | 7.126 | 128.42 | 80 | 63 | 2 | 2 | 24.9 | 0.5 | 0.50 | 17.0 |
| 20.0 | 1 | 12.20 | 11.80 | 0 | 25.0 | 7.334 | 134.33 | 81 | 64 | 2 | 2 | 24.9 | 0.5 | 0.50 | 17.2 |
| 20.5 | 1 | 12.20 | 11.80 | 0 | 25.0 | 7.543 | 140.27 | 79 | 63 | 2 | 2 | 24.9 | 0.5 | 0.50 | 17.4 |
| 21.0 | 1 | 12.20 | 11.80 | 0 | 25.0 | 7.751 | 146.25 | 80 | 63 | 2 | 2 | 24.9 | 0.5 | 0.50 | 17.6 |
| 21.5 | 1 | 12.20 | 11.80 | 0 | 25.0 | 7.959 | 152.16 | 82 | 64 | 2 | 2 | 24.9 | 0.5 | 0.50 | 17.9 |
| 22.0 | 1 | 12.20 | 11.80 | 0 | 25.0 | 8.168 | 154.36 | 4 | 0 | 2 | 2 | 24.9 | 0.5 | 0.50 | 18.0 |
| 22.5 | 1 | 12.20 | 11.80 | 0 | 25.0 | 8.376 | 154.36 | 0 | 0 | 2 | 2 | 24.9 | 0.5 | 0.50 | 18.3 |
| 23.0 | 1 | 12.20 | 11.80 | 0 | 25.0 | 8.584 | 154.36 | 0 | 0 | 2 | 2 | 24.9 | 0.5 | 0.50 | 18.5 |
| 23.5 | 1 | 12.20 | 11.80 | 0 | 25.0 | 8.793 | 154.36 | 0 | 0 | 2 | 2 | 24.9 | 0.5 | 0.50 | 18.7 |
| 24.0 | 1 | 12.20 | 11.80 | 0 | 25.0 | 9.001 | 154.36 | 0 | 0 | 2 | 2 | 24.9 | 0.5 | 0.50 | 18.9 |
| 24.5 | 1 | 12.20 | 11.80 | 0 | 25.0 | 9.209 | 154.36 | 0 | 21 | 3 | 3 | 24.9 | 0.5 | 0.50 | 19.1 |
| 25.0 | 1 | 12.20 | 11.80 | 0 | 25.0 | 9.418 | 156.18 | 78 | 64 | 3 | 3 | 24.9 | 0.5 | 0.50 | 19.3 |
| 25.5 | 1 | 12.20 | 11.80 | 0 | 25.0 | 9.626 | 162.15 | 82 | 64 | 3 | 3 | 24.9 | 0.5 | 0.50 | 19.5 |
| 26.0 | 1 | 12.20 | 11.80 | 0 | 25.0 | 9.834 | 168.20 | 82 | 64 | 3 | 3 | 24.9 | 0.5 | 0.50 | 19.7 |
| 26.5 | 1 | 12.20 | 11.80 | 0 | 25.0 | 10.043 | 174.24 | 80 | 63 | 3 | 3 | 24.9 | 0.5 | 0.50 | 19.9 |
| 27.0 | 1 | 12.20 | 11.80 | 0 | 25.0 | 10.251 | 180.15 | 82 | 64 | 3 | 3 | 24.9 | 0.5 | 0.50 | 20.1 |
| 27.5 | 1 | 12.20 | 11.80 | 0 | 25.0 | 10.459 | 186.08 | 79 | 64 | 3 | 3 | 24.9 | 0.5 | 0.50 | 20.4 |
| 28.0 | 1 | 12.20 | 11.80 | 0 | 25.0 | 10.668 | 192.06 | 80 | 63 | 3 | 3 | 24.9 | 0.5 | 0.50 | 20.5 |
| 28.5 | 1 | 12.20 | 11.80 | 0 | 25.0 | 10.876 | 197.98 | 82 | 64 | 3 | 3 | 24.9 | 0.5 | 0.50 | 20.8 |
| 29.0 | 1 | 12.20 | 11.80 | 0 | 25.0 | 11.084 | 203.91 | 80 | 64 | 3 | 3 | 24.9 | 0.5 | 0.50 | 20.9 |

… (122 more rows and more columns in the original file)

## fp6\_v2/traces/extra\_full\_bore.csv

[Open the file](output/fp6_v2/traces/extra_full_bore.csv) · CSV table, 79 KB

| t\_s | mcu\_on | vbat | vcap | pfail | flow\_gpm | water\_gal | foam\_ml | pump\_rpm | duty | starts | starts\_60s | disp\_flow | disp\_set\_pct | disp\_del\_pct | disp\_trip\_gal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 0 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.0 | 0.00 | 0.0 |
| 0.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 1.0 | 0.00 | 0.0 |
| 1.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 1.0 | 0.00 | 0.0 |
| 1.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 1.0 | 0.00 | 0.0 |
| 2.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 1.0 | 0.00 | 0.0 |
| 2.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 1.0 | 0.00 | 0.0 |
| 3.0 | 1 | 13.80 | 13.40 | 0 | 0.4 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 1.0 | 0.00 | 0.0 |
| 3.5 | 1 | 13.80 | 13.40 | 0 | 107.2 | 0.540 | 0.00 | 0 | 0 | 0 | 0 | 97.4 | 1.0 | 0.00 | 0.4 |
| 4.0 | 1 | 13.80 | 13.40 | 0 | 137.8 | 1.586 | 0.00 | 0 | 0 | 0 | 0 | 130.9 | 1.0 | 0.00 | 1.2 |
| 4.5 | 1 | 13.80 | 13.40 | 0 | 146.5 | 2.778 | 0.00 | 0 | 0 | 0 | 0 | 145.5 | 1.0 | 0.00 | 2.6 |
| 5.0 | 1 | 13.80 | 13.40 | 0 | 149.0 | 4.012 | 0.00 | 0 | 0 | 0 | 0 | 148.2 | 1.0 | 0.00 | 3.6 |
| 5.5 | 1 | 13.80 | 13.40 | 0 | 149.7 | 5.257 | 4.41 | 253 | 160 | 1 | 1 | 149.3 | 1.0 | 0.00 | 5.1 |
| 6.0 | 1 | 13.80 | 13.40 | 0 | 149.9 | 6.506 | 38.17 | 498 | 199 | 1 | 1 | 149.6 | 1.0 | 0.00 | 6.1 |
| 6.5 | 1 | 13.80 | 13.40 | 0 | 150.0 | 7.755 | 79.34 | 551 | 215 | 1 | 1 | 149.7 | 1.0 | 0.00 | 7.6 |
| 7.0 | 1 | 13.80 | 13.40 | 0 | 150.0 | 9.005 | 123.99 | 588 | 224 | 1 | 1 | 149.7 | 1.0 | 0.00 | 8.6 |
| 7.5 | 1 | 13.80 | 13.40 | 0 | 150.0 | 10.255 | 169.70 | 589 | 224 | 1 | 1 | 149.7 | 1.0 | 0.00 | 10.1 |
| 8.0 | 1 | 13.80 | 13.40 | 0 | 150.0 | 11.505 | 215.53 | 590 | 224 | 1 | 1 | 149.7 | 1.0 | 0.00 | 11.1 |
| 8.5 | 1 | 13.80 | 13.40 | 0 | 150.0 | 12.755 | 261.36 | 590 | 225 | 1 | 1 | 149.7 | 1.0 | 0.00 | 12.6 |
| 9.0 | 1 | 13.80 | 13.40 | 0 | 150.0 | 14.005 | 307.20 | 591 | 225 | 1 | 1 | 149.7 | 1.0 | 0.00 | 13.6 |
| 9.5 | 1 | 13.80 | 13.40 | 0 | 150.0 | 15.255 | 353.04 | 590 | 224 | 1 | 1 | 149.7 | 1.0 | 0.00 | 15.1 |
| 10.0 | 1 | 13.80 | 13.40 | 0 | 150.0 | 16.505 | 398.88 | 590 | 224 | 1 | 1 | 149.7 | 1.0 | 0.00 | 16.1 |
| 10.5 | 1 | 13.80 | 13.40 | 0 | 150.0 | 17.755 | 444.71 | 591 | 225 | 1 | 1 | 149.7 | 1.0 | 0.86 | 17.6 |
| 11.0 | 1 | 13.80 | 13.40 | 0 | 150.0 | 19.005 | 490.55 | 591 | 224 | 1 | 1 | 149.7 | 1.0 | 0.86 | 18.6 |
| 11.5 | 1 | 13.80 | 13.40 | 0 | 150.0 | 20.255 | 536.38 | 590 | 224 | 1 | 1 | 149.7 | 1.0 | 0.86 | 20.1 |
| 12.0 | 1 | 13.80 | 13.40 | 0 | 150.0 | 21.505 | 582.21 | 591 | 225 | 1 | 1 | 149.7 | 1.0 | 0.86 | 21.1 |
| 12.5 | 1 | 13.80 | 13.40 | 0 | 150.0 | 22.755 | 628.05 | 592 | 225 | 1 | 1 | 149.7 | 1.0 | 0.86 | 22.6 |
| 13.0 | 1 | 13.80 | 13.40 | 0 | 150.0 | 24.005 | 673.89 | 590 | 224 | 1 | 1 | 149.7 | 1.0 | 0.86 | 23.6 |
| 13.5 | 1 | 13.80 | 13.40 | 0 | 150.0 | 25.255 | 719.71 | 591 | 225 | 1 | 1 | 149.7 | 1.0 | 0.86 | 25.1 |
| 14.0 | 1 | 13.80 | 13.40 | 0 | 150.0 | 26.505 | 765.56 | 591 | 224 | 1 | 1 | 149.7 | 1.0 | 0.86 | 26.1 |
| 14.5 | 1 | 13.80 | 13.40 | 0 | 150.0 | 27.755 | 811.40 | 590 | 224 | 1 | 1 | 149.7 | 1.0 | 0.86 | 27.6 |
| 15.0 | 1 | 13.80 | 13.40 | 0 | 150.0 | 29.005 | 857.22 | 590 | 225 | 1 | 1 | 149.7 | 1.0 | 0.86 | 28.6 |
| 15.5 | 1 | 13.80 | 13.40 | 0 | 150.0 | 30.255 | 903.06 | 591 | 225 | 1 | 1 | 149.7 | 1.0 | 0.92 | 30.0 |
| 16.0 | 1 | 13.80 | 13.40 | 0 | 150.0 | 31.505 | 948.90 | 590 | 224 | 1 | 1 | 149.7 | 1.0 | 0.92 | 31.1 |
| 16.5 | 1 | 13.80 | 13.40 | 0 | 150.0 | 32.755 | 994.73 | 590 | 224 | 1 | 1 | 149.7 | 1.0 | 0.92 | 32.5 |
| 17.0 | 1 | 13.80 | 13.40 | 0 | 150.0 | 34.005 | 1040.56 | 591 | 225 | 1 | 1 | 149.7 | 1.0 | 0.92 | 33.6 |
| 17.5 | 1 | 13.80 | 13.40 | 0 | 150.0 | 35.255 | 1086.41 | 590 | 224 | 1 | 1 | 149.7 | 1.0 | 0.92 | 35.0 |
| 18.0 | 1 | 13.80 | 13.40 | 0 | 150.0 | 36.505 | 1132.24 | 590 | 224 | 1 | 1 | 149.7 | 1.0 | 0.92 | 36.0 |
| 18.5 | 1 | 13.80 | 13.40 | 0 | 150.0 | 37.755 | 1178.07 | 591 | 225 | 1 | 1 | 149.7 | 1.0 | 0.92 | 37.5 |
| 19.0 | 1 | 13.80 | 13.40 | 0 | 150.0 | 39.005 | 1223.91 | 591 | 224 | 1 | 1 | 149.7 | 1.0 | 0.92 | 38.5 |
| 19.5 | 1 | 13.80 | 13.40 | 0 | 150.0 | 40.255 | 1269.74 | 590 | 224 | 1 | 1 | 149.7 | 1.0 | 0.92 | 40.0 |
| 20.0 | 1 | 13.80 | 13.40 | 0 | 150.0 | 41.505 | 1315.57 | 590 | 225 | 1 | 1 | 149.7 | 1.0 | 0.92 | 41.0 |
| 20.5 | 1 | 13.80 | 13.40 | 0 | 150.0 | 42.755 | 1361.41 | 591 | 224 | 1 | 1 | 149.7 | 1.0 | 0.93 | 42.5 |
| 21.0 | 1 | 13.80 | 13.40 | 0 | 150.0 | 44.005 | 1407.25 | 590 | 224 | 1 | 1 | 149.7 | 1.0 | 0.93 | 43.5 |
| 21.5 | 1 | 13.80 | 13.40 | 0 | 150.0 | 45.255 | 1453.08 | 591 | 225 | 1 | 1 | 149.7 | 1.0 | 0.93 | 45.0 |
| 22.0 | 1 | 13.80 | 13.40 | 0 | 150.0 | 46.505 | 1498.92 | 592 | 225 | 1 | 1 | 149.7 | 1.0 | 0.93 | 46.0 |
| 22.5 | 1 | 13.80 | 13.40 | 0 | 150.0 | 47.755 | 1544.76 | 590 | 224 | 1 | 1 | 149.7 | 1.0 | 0.93 | 47.5 |
| 23.0 | 1 | 13.80 | 13.40 | 0 | 150.0 | 49.005 | 1590.58 | 590 | 225 | 1 | 1 | 149.7 | 1.0 | 0.93 | 48.5 |
| 23.5 | 1 | 13.80 | 13.40 | 0 | 150.0 | 50.255 | 1636.42 | 591 | 225 | 1 | 1 | 149.7 | 1.0 | 0.93 | 50.0 |
| 24.0 | 1 | 13.80 | 13.40 | 0 | 150.0 | 51.505 | 1682.26 | 591 | 224 | 1 | 1 | 149.7 | 1.0 | 0.93 | 51.0 |
| 24.5 | 1 | 13.80 | 13.40 | 0 | 150.0 | 52.755 | 1728.09 | 590 | 225 | 1 | 1 | 149.7 | 1.0 | 0.93 | 52.5 |
| 25.0 | 1 | 13.80 | 13.40 | 0 | 150.0 | 54.005 | 1773.93 | 591 | 225 | 1 | 1 | 149.7 | 1.0 | 0.93 | 53.5 |
| 25.5 | 1 | 13.80 | 13.40 | 0 | 150.0 | 55.255 | 1819.77 | 591 | 224 | 1 | 1 | 149.7 | 1.0 | 0.97 | 55.0 |
| 26.0 | 1 | 13.80 | 13.40 | 0 | 150.0 | 56.505 | 1865.60 | 590 | 224 | 1 | 1 | 149.7 | 1.0 | 0.97 | 56.0 |
| 26.5 | 1 | 13.80 | 13.40 | 0 | 150.0 | 57.755 | 1911.43 | 591 | 225 | 1 | 1 | 149.7 | 1.0 | 0.97 | 57.5 |
| 27.0 | 1 | 13.80 | 13.40 | 0 | 150.0 | 59.005 | 1957.28 | 591 | 224 | 1 | 1 | 149.7 | 1.0 | 0.97 | 58.5 |
| 27.5 | 1 | 13.80 | 13.40 | 0 | 150.0 | 60.255 | 2003.11 | 590 | 224 | 1 | 1 | 149.7 | 1.0 | 0.97 | 60.0 |
| 28.0 | 1 | 13.80 | 13.40 | 0 | 150.0 | 61.505 | 2048.93 | 590 | 225 | 1 | 1 | 149.7 | 1.0 | 0.97 | 61.0 |
| 28.5 | 1 | 13.80 | 13.40 | 0 | 150.0 | 62.755 | 2094.78 | 591 | 224 | 1 | 1 | 149.7 | 1.0 | 0.97 | 62.5 |
| 29.0 | 1 | 13.80 | 13.40 | 0 | 150.0 | 64.005 | 2140.62 | 590 | 224 | 1 | 1 | 149.7 | 1.0 | 0.97 | 63.5 |

… (662 more rows and more columns in the original file)

## fp6\_v2/traces/extra\_junk.csv

[Open the file](output/fp6_v2/traces/extra_junk.csv) · CSV table, 6 KB

| t\_s | mcu\_on | vbat | vcap | pfail | flow\_gpm | water\_gal | foam\_ml | pump\_rpm | duty | starts | starts\_60s | disp\_flow | disp\_set\_pct | disp\_del\_pct | disp\_trip\_gal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 0 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.0 | 0.00 | 0.0 |
| 0.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 1.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 1.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 2.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 2.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 3.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 3.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 4.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 4.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 5.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 5.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 6.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 6.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 7.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 7.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 8.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 8.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 9.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 9.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 10.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 10.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 11.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 11.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 12.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 12.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 13.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 13.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 14.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 14.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 15.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 15.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 16.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 16.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 17.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 17.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 18.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 18.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 19.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 19.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 20.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 120.5 |
| 20.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 120.5 |
| 21.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 120.5 |
| 21.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 120.5 |
| 22.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 120.5 |
| 22.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 120.5 |
| 23.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 120.5 |
| 23.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 120.5 |
| 24.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 120.5 |
| 24.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 120.5 |
| 25.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 120.5 |
| 25.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 120.5 |
| 26.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 120.5 |
| 26.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 120.5 |
| 27.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 120.5 |
| 27.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 120.5 |
| 28.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 120.5 |
| 28.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 120.5 |
| 29.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.6 | 0.00 | 120.5 |

… (2 more rows and more columns in the original file)

## fp6\_v2/traces/extra\_mid\_flow.csv

[Open the file](output/fp6_v2/traces/extra_mid_flow.csv) · CSV table, 262 KB

| t\_s | mcu\_on | vbat | vcap | pfail | flow\_gpm | water\_gal | foam\_ml | pump\_rpm | duty | starts | starts\_60s | disp\_flow | disp\_set\_pct | disp\_del\_pct | disp\_trip\_gal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 0 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.0 | 0.00 | 0.0 |
| 0.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.1 | 0.00 | 0.0 |
| 1.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.1 | 0.00 | 0.0 |
| 1.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.1 | 0.00 | 0.0 |
| 2.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.1 | 0.00 | 0.0 |
| 2.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.1 | 0.00 | 0.0 |
| 3.0 | 1 | 13.80 | 13.40 | 0 | 0.1 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.1 | 0.00 | 0.0 |
| 3.5 | 1 | 13.80 | 13.40 | 0 | 42.9 | 0.216 | 0.00 | 0 | 0 | 0 | 0 | 34.1 | 0.1 | 0.00 | 0.1 |
| 4.0 | 1 | 13.80 | 13.40 | 0 | 55.1 | 0.635 | 0.00 | 0 | 0 | 0 | 0 | 51.3 | 0.1 | 0.00 | 0.4 |
| 4.5 | 1 | 13.80 | 13.40 | 0 | 58.6 | 1.111 | 0.00 | 0 | 0 | 0 | 0 | 58.1 | 0.1 | 0.00 | 1.0 |
| 5.0 | 1 | 13.80 | 13.40 | 0 | 59.6 | 1.605 | 0.00 | 0 | 0 | 0 | 0 | 59.2 | 0.1 | 0.00 | 1.4 |
| 5.5 | 1 | 13.80 | 13.40 | 0 | 59.9 | 2.103 | 0.00 | 9 | 57 | 1 | 1 | 59.8 | 0.1 | 0.00 | 2.0 |
| 6.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 2.602 | 5.29 | 72 | 52 | 1 | 1 | 59.8 | 0.1 | 0.00 | 2.4 |
| 6.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 3.102 | 10.29 | 68 | 52 | 1 | 1 | 59.9 | 0.1 | 0.00 | 3.0 |
| 7.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 3.602 | 15.22 | 68 | 52 | 1 | 1 | 59.9 | 0.1 | 0.00 | 3.4 |
| 7.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 4.102 | 20.15 | 68 | 52 | 1 | 1 | 59.9 | 0.1 | 0.00 | 4.0 |
| 8.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 4.602 | 22.12 | 4 | 0 | 1 | 1 | 59.9 | 0.1 | 0.00 | 4.4 |
| 8.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 5.102 | 22.12 | 0 | 0 | 1 | 1 | 59.9 | 0.1 | 0.00 | 5.0 |
| 9.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 5.602 | 22.12 | 0 | 0 | 1 | 1 | 59.9 | 0.1 | 0.00 | 5.4 |
| 9.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 6.102 | 22.12 | 0 | 0 | 1 | 1 | 59.9 | 0.1 | 0.00 | 6.0 |
| 10.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 6.602 | 22.12 | 0 | 0 | 1 | 1 | 59.9 | 0.1 | 0.00 | 6.4 |
| 10.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 7.102 | 22.12 | 0 | 50 | 2 | 2 | 59.9 | 0.1 | 0.11 | 7.0 |
| 11.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 7.602 | 26.14 | 69 | 52 | 2 | 2 | 59.9 | 0.1 | 0.11 | 7.4 |
| 11.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 8.102 | 31.09 | 68 | 52 | 2 | 2 | 59.9 | 0.1 | 0.11 | 8.0 |
| 12.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 8.602 | 36.02 | 68 | 52 | 2 | 2 | 59.9 | 0.1 | 0.11 | 8.4 |
| 12.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 9.102 | 40.70 | 40 | 0 | 2 | 2 | 59.9 | 0.1 | 0.11 | 9.0 |
| 13.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 9.602 | 40.75 | 0 | 0 | 2 | 2 | 59.9 | 0.1 | 0.11 | 9.4 |
| 13.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 10.102 | 40.75 | 0 | 0 | 2 | 2 | 59.9 | 0.1 | 0.11 | 10.0 |
| 14.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 10.602 | 40.75 | 0 | 0 | 2 | 2 | 59.9 | 0.1 | 0.11 | 10.4 |
| 14.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 11.102 | 40.75 | 0 | 0 | 2 | 2 | 59.9 | 0.1 | 0.11 | 11.0 |
| 15.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 11.602 | 40.75 | 0 | 0 | 2 | 2 | 59.9 | 0.1 | 0.11 | 11.4 |
| 15.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 12.102 | 40.75 | 0 | 42 | 3 | 3 | 59.9 | 0.1 | 0.10 | 12.0 |
| 16.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 12.602 | 44.27 | 69 | 52 | 3 | 3 | 59.9 | 0.1 | 0.10 | 12.4 |
| 16.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 13.102 | 49.22 | 68 | 52 | 3 | 3 | 59.9 | 0.1 | 0.10 | 13.0 |
| 17.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 13.602 | 54.15 | 68 | 52 | 3 | 3 | 59.9 | 0.1 | 0.10 | 13.4 |
| 17.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 14.102 | 59.07 | 60 | 0 | 3 | 3 | 59.9 | 0.1 | 0.10 | 14.0 |
| 18.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 14.602 | 59.38 | 0 | 0 | 3 | 3 | 59.9 | 0.1 | 0.10 | 14.4 |
| 18.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 15.102 | 59.38 | 0 | 0 | 3 | 3 | 59.9 | 0.1 | 0.10 | 15.0 |
| 19.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 15.602 | 59.38 | 0 | 0 | 3 | 3 | 59.9 | 0.1 | 0.10 | 15.4 |
| 19.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 16.102 | 59.38 | 0 | 0 | 3 | 3 | 59.9 | 0.1 | 0.10 | 16.0 |
| 20.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 16.602 | 59.38 | 0 | 0 | 3 | 3 | 59.9 | 0.1 | 0.10 | 16.4 |
| 20.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 17.102 | 59.38 | 0 | 35 | 4 | 4 | 59.9 | 0.1 | 0.10 | 17.0 |
| 21.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 17.602 | 62.39 | 70 | 52 | 4 | 4 | 59.9 | 0.1 | 0.10 | 17.4 |
| 21.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 18.102 | 67.36 | 68 | 52 | 4 | 4 | 59.9 | 0.1 | 0.10 | 18.0 |
| 22.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 18.602 | 72.39 | 71 | 53 | 4 | 4 | 59.9 | 0.1 | 0.10 | 18.4 |
| 22.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 19.102 | 77.56 | 71 | 53 | 4 | 4 | 59.9 | 0.1 | 0.10 | 19.0 |
| 23.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 19.602 | 80.28 | 7 | 0 | 4 | 4 | 59.9 | 0.1 | 0.10 | 19.4 |
| 23.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 20.102 | 80.28 | 0 | 0 | 4 | 4 | 59.9 | 0.1 | 0.10 | 20.0 |
| 24.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 20.602 | 80.28 | 0 | 0 | 4 | 4 | 59.9 | 0.1 | 0.10 | 20.4 |
| 24.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 21.102 | 80.28 | 0 | 0 | 4 | 4 | 59.9 | 0.1 | 0.10 | 21.0 |
| 25.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 21.602 | 80.28 | 0 | 0 | 4 | 4 | 59.9 | 0.1 | 0.10 | 21.4 |
| 25.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 22.102 | 80.28 | 0 | 28 | 5 | 5 | 59.9 | 0.1 | 0.10 | 22.0 |
| 26.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 22.602 | 82.75 | 73 | 53 | 5 | 5 | 59.9 | 0.1 | 0.10 | 22.4 |
| 26.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 23.102 | 87.81 | 68 | 52 | 5 | 5 | 59.9 | 0.1 | 0.10 | 23.0 |
| 27.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 23.602 | 92.83 | 71 | 53 | 5 | 5 | 59.9 | 0.1 | 0.10 | 23.4 |
| 27.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 24.102 | 97.99 | 71 | 53 | 5 | 5 | 59.9 | 0.1 | 0.10 | 24.0 |
| 28.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 24.602 | 98.95 | 2 | 0 | 5 | 5 | 59.9 | 0.1 | 0.10 | 24.4 |
| 28.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 25.102 | 98.95 | 0 | 0 | 5 | 5 | 59.9 | 0.1 | 0.10 | 25.0 |
| 29.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 25.602 | 98.95 | 0 | 0 | 5 | 5 | 59.9 | 0.1 | 0.10 | 25.4 |

… (2,342 more rows and more columns in the original file)

## fp6\_v2/traces/extra\_pulls.csv

[Open the file](output/fp6_v2/traces/extra_pulls.csv) · CSV table, 43 KB

| t\_s | mcu\_on | vbat | vcap | pfail | flow\_gpm | water\_gal | foam\_ml | pump\_rpm | duty | starts | starts\_60s | disp\_flow | disp\_set\_pct | disp\_del\_pct | disp\_trip\_gal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 0 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.0 | 0.00 | 0.0 |
| 0.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 10.0 |
| 1.0 | 1 | 13.80 | 13.40 | 0 | 0.1 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 10.0 |
| 1.5 | 1 | 13.80 | 13.40 | 0 | 42.9 | 0.216 | 0.00 | 0 | 0 | 0 | 0 | 34.1 | 0.5 | 0.00 | 10.1 |
| 2.0 | 1 | 13.80 | 13.40 | 0 | 55.1 | 0.635 | 0.00 | 0 | 0 | 0 | 0 | 51.3 | 0.5 | 0.00 | 10.4 |
| 2.5 | 1 | 13.80 | 13.40 | 0 | 58.6 | 1.111 | 0.00 | 0 | 0 | 0 | 0 | 58.1 | 0.5 | 0.00 | 11.0 |
| 3.0 | 1 | 13.80 | 13.40 | 0 | 59.6 | 1.605 | 0.00 | 0 | 0 | 0 | 0 | 59.2 | 0.5 | 0.00 | 11.4 |
| 3.5 | 1 | 13.80 | 13.40 | 0 | 59.9 | 2.103 | 0.00 | 0 | 0 | 0 | 0 | 59.8 | 0.5 | 0.00 | 12.0 |
| 4.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 2.602 | 0.00 | 0 | 0 | 0 | 0 | 59.8 | 0.5 | 0.00 | 12.4 |
| 4.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 3.102 | 0.00 | 0 | 0 | 0 | 0 | 59.9 | 0.5 | 0.00 | 13.0 |
| 5.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 3.602 | 0.00 | 0 | 0 | 0 | 0 | 59.9 | 0.5 | 0.00 | 13.4 |
| 5.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 4.102 | 0.65 | 88 | 85 | 1 | 1 | 59.9 | 0.5 | 0.00 | 14.0 |
| 6.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 4.602 | 14.22 | 195 | 92 | 1 | 1 | 59.9 | 0.5 | 0.00 | 14.4 |
| 6.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 5.102 | 29.01 | 180 | 88 | 1 | 1 | 59.9 | 0.5 | 0.00 | 15.0 |
| 7.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 5.602 | 42.59 | 167 | 83 | 1 | 1 | 59.9 | 0.5 | 0.00 | 15.4 |
| 7.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 6.102 | 55.18 | 156 | 81 | 1 | 1 | 59.9 | 0.5 | 0.00 | 16.0 |
| 8.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 6.602 | 67.01 | 148 | 78 | 1 | 1 | 59.9 | 0.5 | 0.00 | 16.4 |
| 8.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 7.102 | 78.28 | 143 | 76 | 1 | 1 | 59.9 | 0.5 | 0.00 | 17.0 |
| 9.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 7.602 | 89.12 | 139 | 74 | 1 | 1 | 59.9 | 0.5 | 0.00 | 17.4 |
| 9.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 8.102 | 99.65 | 134 | 74 | 1 | 1 | 59.9 | 0.5 | 0.00 | 18.0 |
| 10.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 8.602 | 109.89 | 132 | 72 | 1 | 1 | 59.9 | 0.5 | 0.00 | 18.4 |
| 10.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 9.102 | 119.93 | 129 | 72 | 1 | 1 | 59.9 | 0.5 | 0.58 | 19.0 |
| 11.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 9.602 | 129.78 | 128 | 72 | 1 | 1 | 59.9 | 0.5 | 0.58 | 19.4 |
| 11.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 10.102 | 139.58 | 127 | 70 | 1 | 1 | 59.9 | 0.5 | 0.58 | 20.0 |
| 12.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 10.602 | 149.26 | 126 | 71 | 1 | 1 | 59.9 | 0.5 | 0.58 | 20.4 |
| 12.5 | 0 | 0.00 | 3.24 | 1 | 60.0 | 11.102 | 150.95 | 2 | 0 | 1 | 1 | 59.9 | 0.5 | 0.58 | 20.4 |
| 13.0 | 0 | 0.00 | 1.20 | 1 | 60.0 | 11.602 | 150.95 | 0 | 0 | 1 | 1 | 59.9 | 0.5 | 0.58 | 20.4 |
| 13.5 | 0 | 0.00 | 0.00 | 1 | 60.0 | 12.102 | 150.95 | 0 | 0 | 1 | 1 | 59.9 | 0.5 | 0.58 | 20.4 |
| 14.0 | 0 | 0.00 | 0.00 | 1 | 60.0 | 12.602 | 150.95 | 0 | 0 | 1 | 1 | 59.9 | 0.5 | 0.58 | 20.4 |
| 14.5 | 0 | 0.00 | 0.00 | 1 | 60.0 | 13.102 | 150.95 | 0 | 0 | 1 | 1 | 59.9 | 0.5 | 0.58 | 20.4 |
| 15.0 | 0 | 0.00 | 0.00 | 1 | 60.0 | 13.602 | 150.95 | 0 | 0 | 1 | 1 | 59.9 | 0.5 | 0.58 | 20.4 |
| 15.5 | 0 | 0.00 | 0.00 | 1 | 60.0 | 14.102 | 150.95 | 0 | 0 | 1 | 1 | 59.9 | 0.5 | 0.58 | 20.4 |
| 16.0 | 0 | 0.00 | 0.00 | 1 | 60.0 | 14.602 | 150.95 | 0 | 0 | 1 | 1 | 59.9 | 0.5 | 0.58 | 20.4 |
| 16.5 | 0 | 0.00 | 0.00 | 1 | 60.0 | 15.102 | 150.95 | 0 | 0 | 1 | 1 | 59.9 | 0.5 | 0.58 | 20.4 |
| 17.0 | 0 | 0.00 | 0.00 | 1 | 60.0 | 15.602 | 150.95 | 0 | 0 | 1 | 1 | 59.9 | 0.5 | 0.58 | 20.4 |
| 17.5 | 0 | 0.00 | 0.00 | 1 | 60.0 | 16.102 | 150.95 | 0 | 0 | 1 | 1 | 59.9 | 0.5 | 0.58 | 20.4 |
| 18.0 | 0 | 0.00 | 0.00 | 1 | 60.0 | 16.602 | 150.95 | 0 | 0 | 1 | 1 | 59.9 | 0.5 | 0.58 | 20.4 |
| 18.5 | 0 | 0.00 | 0.00 | 1 | 60.0 | 17.102 | 150.95 | 0 | 0 | 1 | 1 | 59.9 | 0.5 | 0.58 | 20.4 |
| 19.0 | 0 | 0.00 | 0.00 | 1 | 60.0 | 17.602 | 150.95 | 0 | 0 | 1 | 1 | 59.9 | 0.5 | 0.58 | 20.4 |
| 19.5 | 0 | 0.00 | 0.00 | 1 | 60.0 | 18.102 | 150.95 | 0 | 0 | 1 | 1 | 59.9 | 0.5 | 0.58 | 20.4 |
| 20.0 | 0 | 13.80 | 13.40 | 0 | 60.0 | 18.602 | 150.95 | 0 | 0 | 1 | 1 | 59.9 | 0.5 | 0.58 | 20.4 |
| 20.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 19.102 | 150.95 | 0 | 0 | 1 | 1 | 59.9 | 0.5 | 0.00 | 21.0 |
| 21.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 19.602 | 150.95 | 0 | 0 | 1 | 1 | 59.9 | 0.5 | 0.00 | 21.3 |
| 21.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 20.102 | 150.95 | 0 | 0 | 1 | 1 | 59.9 | 0.5 | 0.00 | 21.9 |
| 22.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 20.602 | 150.95 | 0 | 0 | 1 | 1 | 59.9 | 0.5 | 0.00 | 22.3 |
| 22.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 21.102 | 150.95 | 0 | 0 | 1 | 1 | 59.9 | 0.5 | 0.00 | 22.9 |
| 23.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 21.602 | 150.95 | 0 | 0 | 1 | 1 | 59.9 | 0.5 | 0.00 | 23.3 |
| 23.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 22.102 | 150.95 | 0 | 0 | 1 | 1 | 59.9 | 0.5 | 0.00 | 23.9 |
| 24.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 22.602 | 150.95 | 0 | 0 | 1 | 1 | 59.9 | 0.5 | 0.00 | 24.3 |
| 24.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 23.102 | 150.95 | 0 | 0 | 1 | 1 | 59.9 | 0.5 | 0.00 | 24.9 |
| 25.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 23.602 | 150.95 | 0 | 0 | 1 | 1 | 59.9 | 0.5 | 0.00 | 25.3 |
| 25.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 24.102 | 151.61 | 88 | 85 | 2 | 2 | 59.9 | 0.5 | 0.00 | 25.9 |
| 26.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 24.602 | 165.16 | 194 | 93 | 2 | 2 | 59.9 | 0.5 | 0.00 | 26.3 |
| 26.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 25.102 | 179.89 | 180 | 88 | 2 | 2 | 59.9 | 0.5 | 0.00 | 26.9 |
| 27.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 25.602 | 193.43 | 166 | 84 | 2 | 2 | 59.9 | 0.5 | 0.00 | 27.3 |
| 27.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 26.102 | 205.98 | 156 | 81 | 2 | 2 | 59.9 | 0.5 | 0.00 | 27.9 |
| 28.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 26.602 | 217.81 | 149 | 79 | 2 | 2 | 59.9 | 0.5 | 0.00 | 28.3 |
| 28.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 27.102 | 229.06 | 143 | 77 | 2 | 2 | 59.9 | 0.5 | 0.00 | 28.9 |
| 29.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 27.602 | 239.87 | 137 | 74 | 2 | 2 | 59.9 | 0.5 | 0.00 | 29.3 |

… (362 more rows and more columns in the original file)

## fp6\_v2/traces/extra\_toggling.csv

[Open the file](output/fp6_v2/traces/extra_toggling.csv) · CSV table, 23 KB

| t\_s | mcu\_on | vbat | vcap | pfail | flow\_gpm | water\_gal | foam\_ml | pump\_rpm | duty | starts | starts\_60s | disp\_flow | disp\_set\_pct | disp\_del\_pct | disp\_trip\_gal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 0 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.0 | 0.00 | 0.0 |
| 0.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 1.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 1.5 | 1 | 13.80 | 13.40 | 0 | 7.1 | 0.036 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.5 | 0.00 | 0.0 |
| 2.0 | 1 | 13.80 | 13.40 | 0 | 9.2 | 0.106 | 0.00 | 0 | 0 | 0 | 0 | 8.0 | 0.5 | 0.00 | 0.0 |
| 2.5 | 1 | 13.80 | 13.40 | 0 | 9.8 | 0.185 | 0.00 | 0 | 0 | 0 | 0 | 9.5 | 0.5 | 0.00 | 0.1 |
| 3.0 | 1 | 13.80 | 13.40 | 0 | 9.9 | 0.267 | 0.00 | 0 | 0 | 0 | 0 | 9.8 | 0.5 | 0.00 | 0.2 |
| 3.5 | 1 | 13.80 | 13.40 | 0 | 10.0 | 0.350 | 0.00 | 0 | 0 | 0 | 0 | 9.9 | 0.5 | 0.00 | 0.3 |
| 4.0 | 1 | 13.80 | 13.40 | 0 | 10.0 | 0.434 | 0.00 | 0 | 0 | 0 | 0 | 9.9 | 0.5 | 0.00 | 0.3 |
| 4.5 | 1 | 13.80 | 13.40 | 0 | 10.0 | 0.517 | 0.00 | 0 | 0 | 0 | 0 | 9.9 | 0.5 | 0.00 | 0.4 |
| 5.0 | 1 | 13.80 | 13.40 | 0 | 10.0 | 0.600 | 0.00 | 0 | 0 | 0 | 0 | 9.9 | 0.5 | 0.00 | 0.5 |
| 5.5 | 1 | 13.80 | 13.40 | 0 | 10.0 | 0.684 | 0.00 | 0 | 0 | 0 | 0 | 9.9 | 0.5 | 0.00 | 0.6 |
| 6.0 | 1 | 13.80 | 13.40 | 0 | 10.0 | 0.767 | 0.00 | 0 | 0 | 0 | 0 | 9.9 | 0.5 | 0.00 | 0.7 |
| 6.5 | 1 | 13.80 | 13.40 | 0 | 10.0 | 0.850 | 0.00 | 0 | 0 | 0 | 0 | 9.9 | 0.5 | 0.00 | 0.8 |
| 7.0 | 1 | 13.80 | 13.40 | 0 | 10.0 | 0.934 | 0.00 | 0 | 0 | 0 | 0 | 9.9 | 0.5 | 0.00 | 0.8 |
| 7.5 | 1 | 13.80 | 13.40 | 0 | 10.0 | 1.017 | 0.00 | 0 | 0 | 0 | 0 | 9.9 | 0.5 | 0.00 | 0.9 |
| 8.0 | 1 | 13.80 | 13.40 | 0 | 10.0 | 1.100 | 0.00 | 0 | 0 | 0 | 0 | 9.9 | 0.5 | 0.00 | 1.0 |
| 8.5 | 1 | 13.80 | 13.40 | 0 | 10.0 | 1.184 | 0.00 | 0 | 0 | 0 | 0 | 9.9 | 0.5 | 0.00 | 1.1 |
| 9.0 | 1 | 13.80 | 13.40 | 0 | 10.0 | 1.267 | 0.00 | 0 | 0 | 0 | 0 | 9.9 | 0.5 | 0.00 | 1.2 |
| 9.5 | 1 | 13.80 | 13.40 | 0 | 10.0 | 1.350 | 0.00 | 0 | 0 | 0 | 0 | 9.9 | 0.5 | 0.00 | 1.3 |
| 10.0 | 1 | 13.80 | 13.40 | 0 | 10.0 | 1.434 | 0.00 | 0 | 0 | 0 | 0 | 9.9 | 0.5 | 0.00 | 1.3 |
| 10.5 | 1 | 13.80 | 13.40 | 0 | 10.0 | 1.517 | 0.00 | 21 | 60 | 1 | 1 | 9.9 | 0.5 | 0.00 | 1.4 |
| 11.0 | 1 | 13.80 | 13.40 | 0 | 10.0 | 1.600 | 5.83 | 80 | 55 | 1 | 1 | 9.9 | 0.5 | 0.00 | 1.5 |
| 11.5 | 1 | 13.80 | 13.40 | 0 | 10.0 | 1.684 | 11.55 | 77 | 55 | 1 | 1 | 9.9 | 0.5 | 0.00 | 1.6 |
| 12.0 | 1 | 13.80 | 13.40 | 0 | 10.0 | 1.767 | 14.36 | 6 | 0 | 1 | 1 | 9.9 | 0.5 | 0.00 | 1.7 |
| 12.5 | 1 | 13.80 | 13.40 | 0 | 10.0 | 1.850 | 14.36 | 0 | 0 | 1 | 1 | 9.9 | 0.5 | 0.00 | 1.8 |
| 13.0 | 1 | 13.80 | 13.40 | 0 | 10.0 | 1.934 | 14.36 | 0 | 0 | 1 | 1 | 9.9 | 0.5 | 0.00 | 1.8 |
| 13.5 | 1 | 13.80 | 13.40 | 0 | 10.0 | 2.017 | 14.36 | 0 | 0 | 1 | 1 | 9.9 | 0.5 | 0.00 | 1.9 |
| 14.0 | 1 | 13.80 | 13.40 | 0 | 10.0 | 2.100 | 14.36 | 0 | 0 | 1 | 1 | 9.9 | 0.5 | 0.00 | 2.0 |
| 14.5 | 1 | 13.80 | 13.40 | 0 | 10.0 | 2.184 | 14.36 | 0 | 0 | 1 | 1 | 9.9 | 0.5 | 0.00 | 2.1 |
| 15.0 | 1 | 13.80 | 13.40 | 0 | 10.0 | 2.267 | 14.36 | 0 | 0 | 1 | 1 | 9.9 | 0.5 | 0.00 | 2.2 |
| 15.5 | 1 | 13.80 | 13.40 | 0 | 10.0 | 2.350 | 14.36 | 0 | 0 | 1 | 1 | 9.9 | 0.5 | 0.00 | 2.3 |
| 16.0 | 1 | 13.80 | 13.40 | 0 | 10.0 | 2.434 | 14.36 | 0 | 0 | 1 | 1 | 9.9 | 0.5 | 0.00 | 2.3 |
| 16.5 | 1 | 13.80 | 13.40 | 0 | 10.0 | 2.517 | 14.36 | 21 | 60 | 2 | 2 | 9.9 | 0.5 | 0.00 | 2.4 |
| 17.0 | 1 | 13.80 | 13.40 | 0 | 10.0 | 2.600 | 18.83 | 78 | 56 | 2 | 2 | 9.9 | 0.5 | 0.00 | 2.5 |
| 17.5 | 1 | 13.80 | 13.40 | 0 | 10.0 | 2.684 | 24.70 | 80 | 56 | 2 | 2 | 9.9 | 0.5 | 0.00 | 2.6 |
| 18.0 | 1 | 13.80 | 13.40 | 0 | 10.0 | 2.767 | 27.66 | 6 | 0 | 2 | 2 | 9.9 | 0.5 | 0.00 | 2.7 |
| 18.5 | 1 | 13.80 | 13.40 | 0 | 10.0 | 2.850 | 27.66 | 0 | 0 | 2 | 2 | 9.9 | 0.5 | 0.00 | 2.8 |
| 19.0 | 1 | 13.80 | 13.40 | 0 | 10.0 | 2.934 | 27.66 | 0 | 0 | 2 | 2 | 9.9 | 0.5 | 0.00 | 2.8 |
| 19.5 | 1 | 13.80 | 13.40 | 0 | 10.0 | 3.017 | 27.66 | 0 | 0 | 2 | 2 | 9.9 | 0.5 | 0.00 | 2.9 |
| 20.0 | 1 | 13.80 | 13.40 | 0 | 10.0 | 3.100 | 27.66 | 0 | 0 | 2 | 2 | 9.9 | 0.5 | 0.00 | 3.0 |
| 20.5 | 1 | 13.80 | 13.40 | 0 | 10.0 | 3.184 | 27.66 | 0 | 0 | 2 | 2 | 9.9 | 0.5 | 0.00 | 3.1 |
| 21.0 | 1 | 13.80 | 13.40 | 0 | 10.0 | 3.267 | 27.66 | 0 | 0 | 2 | 2 | 9.9 | 0.5 | 0.00 | 3.2 |
| 21.5 | 1 | 13.80 | 13.40 | 0 | 10.0 | 3.350 | 27.66 | 0 | 0 | 2 | 2 | 9.9 | 0.5 | 0.00 | 3.3 |
| 22.0 | 1 | 13.80 | 13.40 | 0 | 10.0 | 3.434 | 27.66 | 0 | 0 | 2 | 2 | 9.9 | 0.5 | 0.00 | 3.3 |
| 22.5 | 1 | 13.80 | 13.40 | 0 | 10.0 | 3.517 | 27.66 | 21 | 60 | 3 | 3 | 9.9 | 0.5 | 0.00 | 3.4 |
| 23.0 | 1 | 13.80 | 13.40 | 0 | 10.0 | 3.600 | 33.01 | 80 | 56 | 3 | 3 | 9.9 | 0.5 | 0.00 | 3.5 |
| 23.5 | 1 | 13.80 | 13.40 | 0 | 10.0 | 3.684 | 38.93 | 80 | 56 | 3 | 3 | 9.9 | 0.5 | 0.00 | 3.6 |
| 24.0 | 1 | 13.80 | 13.40 | 0 | 10.0 | 3.767 | 41.89 | 6 | 0 | 3 | 3 | 9.9 | 0.5 | 0.00 | 3.7 |
| 24.5 | 1 | 13.80 | 13.40 | 0 | 10.0 | 3.850 | 41.89 | 0 | 0 | 3 | 3 | 9.9 | 0.5 | 0.00 | 3.8 |
| 25.0 | 1 | 13.80 | 13.40 | 0 | 10.0 | 3.934 | 41.89 | 0 | 0 | 3 | 3 | 9.9 | 0.5 | 0.00 | 3.8 |
| 25.5 | 1 | 13.80 | 13.40 | 0 | 10.0 | 4.017 | 41.89 | 0 | 0 | 3 | 3 | 9.9 | 0.5 | 0.00 | 3.9 |
| 26.0 | 1 | 13.80 | 13.40 | 0 | 10.0 | 4.100 | 41.89 | 0 | 0 | 3 | 3 | 9.9 | 0.5 | 0.00 | 4.0 |
| 26.5 | 1 | 13.80 | 13.40 | 0 | 10.0 | 4.184 | 41.89 | 0 | 0 | 3 | 3 | 9.9 | 0.5 | 0.00 | 4.1 |
| 27.0 | 1 | 13.80 | 13.40 | 0 | 10.0 | 4.267 | 41.89 | 0 | 0 | 3 | 3 | 9.9 | 0.5 | 0.00 | 4.2 |
| 27.5 | 1 | 13.80 | 13.40 | 0 | 10.0 | 4.350 | 41.89 | 0 | 0 | 3 | 3 | 9.9 | 0.5 | 0.00 | 4.3 |
| 28.0 | 1 | 13.80 | 13.40 | 0 | 10.0 | 4.434 | 41.89 | 0 | 0 | 3 | 3 | 9.9 | 0.5 | 0.00 | 4.3 |
| 28.5 | 1 | 13.80 | 13.40 | 0 | 10.0 | 4.517 | 41.89 | 21 | 60 | 4 | 4 | 9.9 | 0.5 | 0.00 | 4.4 |
| 29.0 | 1 | 13.80 | 13.40 | 0 | 10.0 | 4.600 | 47.38 | 81 | 56 | 4 | 4 | 9.9 | 0.5 | 0.00 | 4.5 |

… (182 more rows and more columns in the original file)

## fp6\_v2/traces/extra\_truck1.csv

[Open the file](output/fp6_v2/traces/extra_truck1.csv) · CSV table, 25 KB

| t\_s | mcu\_on | vbat | vcap | pfail | flow\_gpm | water\_gal | foam\_ml | pump\_rpm | duty | starts | starts\_60s | disp\_flow | disp\_set\_pct | disp\_del\_pct | disp\_trip\_gal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 0 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.0 | 0.00 | 0.0 |
| 0.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.3 | 0.00 | 1830.4 |
| 1.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.3 | 0.00 | 1830.4 |
| 1.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.3 | 0.00 | 1830.4 |
| 2.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.3 | 0.00 | 1830.4 |
| 2.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.3 | 0.00 | 1830.4 |
| 3.0 | 1 | 13.80 | 13.40 | 0 | 0.1 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.3 | 0.00 | 1830.4 |
| 3.5 | 1 | 13.80 | 13.40 | 0 | 14.3 | 0.072 | 0.00 | 0 | 0 | 0 | 0 | 11.6 | 0.3 | 0.00 | 1830.4 |
| 4.0 | 1 | 13.80 | 13.40 | 0 | 18.4 | 0.212 | 0.00 | 0 | 0 | 0 | 0 | 16.8 | 0.3 | 0.00 | 1830.5 |
| 4.5 | 1 | 13.80 | 13.40 | 0 | 19.5 | 0.370 | 0.00 | 0 | 0 | 0 | 0 | 19.3 | 0.3 | 0.00 | 1830.7 |
| 5.0 | 1 | 13.80 | 13.40 | 0 | 19.9 | 0.535 | 0.00 | 0 | 0 | 0 | 0 | 19.8 | 0.3 | 0.00 | 1830.8 |
| 5.5 | 1 | 13.80 | 13.40 | 0 | 20.0 | 0.701 | 0.00 | 9 | 57 | 1 | 1 | 20.0 | 0.3 | 0.00 | 1831.0 |
| 6.0 | 1 | 13.80 | 13.40 | 0 | 20.0 | 0.867 | 5.59 | 81 | 55 | 1 | 1 | 20.0 | 0.3 | 0.00 | 1831.2 |
| 6.5 | 1 | 13.80 | 13.40 | 0 | 20.0 | 1.034 | 11.33 | 77 | 55 | 1 | 1 | 20.0 | 0.3 | 0.00 | 1831.4 |
| 7.0 | 1 | 13.80 | 13.40 | 0 | 20.0 | 1.201 | 16.99 | 77 | 55 | 1 | 1 | 20.0 | 0.3 | 0.00 | 1831.5 |
| 7.5 | 1 | 13.80 | 13.40 | 0 | 20.0 | 1.367 | 22.72 | 80 | 56 | 1 | 1 | 20.0 | 0.3 | 0.00 | 1831.7 |
| 8.0 | 1 | 13.80 | 13.40 | 0 | 20.0 | 1.534 | 28.62 | 80 | 56 | 1 | 1 | 20.0 | 0.3 | 0.00 | 1831.8 |
| 8.5 | 1 | 13.80 | 13.40 | 0 | 20.0 | 1.701 | 34.53 | 80 | 56 | 1 | 1 | 20.0 | 0.3 | 0.00 | 1832.0 |
| 9.0 | 1 | 13.80 | 13.40 | 0 | 20.0 | 1.867 | 40.44 | 80 | 56 | 1 | 1 | 20.0 | 0.3 | 0.00 | 1832.2 |
| 9.5 | 1 | 13.80 | 13.40 | 0 | 20.0 | 2.034 | 46.35 | 80 | 56 | 1 | 1 | 20.0 | 0.3 | 0.00 | 1832.4 |
| 10.0 | 1 | 13.80 | 13.40 | 0 | 20.0 | 2.201 | 49.19 | 6 | 0 | 1 | 1 | 20.0 | 0.3 | 0.00 | 1832.5 |
| 10.5 | 1 | 13.80 | 13.40 | 0 | 20.0 | 2.367 | 49.19 | 0 | 0 | 1 | 1 | 20.0 | 0.3 | 0.00 | 1832.7 |
| 11.0 | 1 | 13.80 | 13.40 | 0 | 20.0 | 2.534 | 49.19 | 0 | 0 | 1 | 1 | 20.0 | 0.3 | 0.00 | 1832.8 |
| 11.5 | 1 | 13.80 | 13.40 | 0 | 20.0 | 2.701 | 49.19 | 0 | 0 | 1 | 1 | 20.0 | 0.3 | 0.00 | 1833.0 |
| 12.0 | 1 | 13.80 | 13.40 | 0 | 20.0 | 2.867 | 49.19 | 0 | 0 | 1 | 1 | 20.0 | 0.3 | 0.00 | 1833.2 |
| 12.5 | 1 | 13.80 | 13.40 | 0 | 20.0 | 3.034 | 49.19 | 0 | 0 | 1 | 1 | 20.0 | 0.3 | 0.00 | 1833.4 |
| 13.0 | 1 | 13.80 | 13.40 | 0 | 20.0 | 3.201 | 49.19 | 0 | 0 | 1 | 1 | 20.0 | 0.3 | 0.00 | 1833.5 |
| 13.5 | 1 | 13.80 | 13.40 | 0 | 20.0 | 3.367 | 49.19 | 0 | 0 | 1 | 1 | 20.0 | 0.3 | 0.00 | 1833.7 |
| 14.0 | 1 | 13.80 | 13.40 | 0 | 20.0 | 3.534 | 49.19 | 0 | 0 | 1 | 1 | 20.0 | 0.3 | 0.00 | 1833.8 |
| 14.5 | 1 | 13.80 | 13.40 | 0 | 20.0 | 3.701 | 49.19 | 0 | 0 | 1 | 1 | 20.0 | 0.3 | 0.00 | 1834.0 |
| 15.0 | 1 | 13.80 | 13.40 | 0 | 20.0 | 3.867 | 49.19 | 0 | 0 | 1 | 1 | 20.0 | 0.3 | 0.00 | 1834.2 |
| 15.5 | 1 | 13.80 | 13.40 | 0 | 20.0 | 4.034 | 49.19 | 0 | 0 | 1 | 1 | 20.0 | 0.3 | 0.00 | 1834.4 |
| 16.0 | 1 | 13.80 | 13.40 | 0 | 20.0 | 4.201 | 49.19 | 0 | 0 | 1 | 1 | 20.0 | 0.3 | 0.00 | 1834.5 |
| 16.5 | 1 | 13.80 | 13.40 | 0 | 20.0 | 4.367 | 49.19 | 0 | 0 | 1 | 1 | 20.0 | 0.3 | 0.00 | 1834.7 |
| 17.0 | 1 | 13.80 | 13.40 | 0 | 20.0 | 4.534 | 49.19 | 0 | 0 | 1 | 1 | 20.0 | 0.3 | 0.00 | 1834.8 |
| 17.5 | 1 | 13.80 | 13.40 | 0 | 20.0 | 4.701 | 49.19 | 9 | 57 | 2 | 2 | 20.0 | 0.3 | 0.31 | 1835.0 |
| 18.0 | 1 | 13.80 | 13.40 | 0 | 20.0 | 4.867 | 54.01 | 80 | 56 | 2 | 2 | 20.0 | 0.3 | 0.31 | 1835.2 |
| 18.5 | 1 | 13.80 | 13.40 | 0 | 20.0 | 5.034 | 59.91 | 80 | 56 | 2 | 2 | 20.0 | 0.3 | 0.31 | 1835.4 |
| 19.0 | 1 | 13.80 | 13.40 | 0 | 20.0 | 5.201 | 65.82 | 80 | 56 | 2 | 2 | 20.0 | 0.3 | 0.31 | 1835.5 |
| 19.5 | 1 | 13.80 | 13.40 | 0 | 20.0 | 5.367 | 71.73 | 80 | 56 | 2 | 2 | 20.0 | 0.3 | 0.31 | 1835.7 |
| 20.0 | 1 | 13.80 | 13.40 | 0 | 20.0 | 5.534 | 77.64 | 80 | 56 | 2 | 2 | 20.0 | 0.3 | 0.31 | 1835.8 |
| 20.5 | 1 | 13.80 | 13.40 | 0 | 20.0 | 5.701 | 83.55 | 80 | 56 | 2 | 2 | 20.0 | 0.3 | 0.31 | 1836.0 |
| 21.0 | 1 | 13.80 | 13.40 | 0 | 20.0 | 5.867 | 89.46 | 80 | 56 | 2 | 2 | 20.0 | 0.3 | 0.31 | 1836.2 |
| 21.5 | 1 | 13.80 | 13.40 | 0 | 20.0 | 6.034 | 94.54 | 28 | 0 | 2 | 2 | 20.0 | 0.3 | 0.31 | 1836.4 |
| 22.0 | 1 | 13.80 | 13.40 | 0 | 20.0 | 6.201 | 94.55 | 0 | 0 | 2 | 2 | 20.0 | 0.3 | 0.31 | 1836.5 |
| 22.5 | 1 | 13.80 | 13.40 | 0 | 20.0 | 6.367 | 94.55 | 0 | 0 | 2 | 2 | 20.0 | 0.3 | 0.31 | 1836.7 |
| 23.0 | 1 | 13.80 | 13.40 | 0 | 20.0 | 6.534 | 94.55 | 0 | 0 | 2 | 2 | 20.0 | 0.3 | 0.31 | 1836.8 |
| 23.5 | 1 | 13.80 | 13.40 | 0 | 20.0 | 6.701 | 94.55 | 0 | 0 | 2 | 2 | 20.0 | 0.3 | 0.31 | 1837.0 |
| 24.0 | 1 | 13.80 | 13.40 | 0 | 20.0 | 6.867 | 94.55 | 0 | 0 | 2 | 2 | 20.0 | 0.3 | 0.31 | 1837.2 |
| 24.5 | 1 | 13.80 | 13.40 | 0 | 20.0 | 7.034 | 94.55 | 0 | 0 | 2 | 2 | 20.0 | 0.3 | 0.31 | 1837.4 |
| 25.0 | 1 | 13.80 | 13.40 | 0 | 20.0 | 7.201 | 94.55 | 0 | 0 | 2 | 2 | 20.0 | 0.3 | 0.31 | 1837.5 |
| 25.5 | 1 | 13.80 | 13.40 | 0 | 20.0 | 7.367 | 94.55 | 0 | 0 | 2 | 2 | 20.0 | 0.3 | 0.31 | 1837.7 |
| 26.0 | 1 | 13.80 | 13.40 | 0 | 20.0 | 7.534 | 94.55 | 0 | 0 | 2 | 2 | 20.0 | 0.3 | 0.31 | 1837.8 |
| 26.5 | 1 | 13.80 | 13.40 | 0 | 20.0 | 7.701 | 94.55 | 0 | 0 | 2 | 2 | 20.0 | 0.3 | 0.31 | 1838.0 |
| 27.0 | 1 | 13.80 | 13.40 | 0 | 20.0 | 7.867 | 94.55 | 0 | 0 | 2 | 2 | 20.0 | 0.3 | 0.31 | 1838.2 |
| 27.5 | 1 | 13.80 | 13.40 | 0 | 20.0 | 8.034 | 94.55 | 0 | 0 | 2 | 2 | 20.0 | 0.3 | 0.31 | 1838.4 |
| 28.0 | 1 | 13.80 | 13.40 | 0 | 20.0 | 8.201 | 94.55 | 0 | 0 | 2 | 2 | 20.0 | 0.3 | 0.31 | 1838.5 |
| 28.5 | 1 | 13.80 | 13.40 | 0 | 20.0 | 8.367 | 94.55 | 0 | 0 | 2 | 2 | 20.0 | 0.3 | 0.31 | 1838.7 |
| 29.0 | 1 | 13.80 | 13.40 | 0 | 20.0 | 8.534 | 94.55 | 0 | 0 | 2 | 2 | 20.0 | 0.3 | 0.31 | 1838.8 |

… (182 more rows and more columns in the original file)

## fp6\_v2/traces/faults.csv

[Open the file](output/fp6_v2/traces/faults.csv) · CSV table, 187 KB

| t\_s | mcu\_on | vbat | vcap | pfail | flow\_gpm | water\_gal | foam\_ml | pump\_rpm | duty | starts | starts\_60s | disp\_flow | disp\_set\_pct | disp\_del\_pct | disp\_trip\_gal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 0 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.0 | 0.00 | 0.0 |
| 0.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.3 | 0.00 | 0.0 |
| 1.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.3 | 0.00 | 0.0 |
| 1.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.3 | 0.00 | 0.0 |
| 2.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.3 | 0.00 | 0.0 |
| 2.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.3 | 0.00 | 0.0 |
| 3.0 | 1 | 13.80 | 13.40 | 0 | 0.1 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.3 | 0.00 | 0.0 |
| 3.5 | 1 | 13.80 | 13.40 | 0 | 21.4 | 0.108 | 0.00 | 0 | 0 | 0 | 0 | 18.1 | 0.3 | 0.00 | 0.0 |
| 4.0 | 1 | 13.80 | 13.40 | 0 | 27.6 | 0.317 | 0.00 | 0 | 0 | 0 | 0 | 24.6 | 0.3 | 0.00 | 0.2 |
| 4.5 | 1 | 13.80 | 13.40 | 0 | 29.3 | 0.556 | 0.00 | 0 | 0 | 0 | 0 | 28.7 | 0.3 | 0.00 | 0.5 |
| 5.0 | 1 | 13.80 | 13.40 | 0 | 29.8 | 0.802 | 0.00 | 0 | 0 | 0 | 0 | 29.4 | 0.3 | 0.00 | 0.7 |
| 5.5 | 1 | 13.80 | 13.40 | 0 | 29.9 | 1.051 | 0.00 | 9 | 57 | 1 | 1 | 29.8 | 0.3 | 0.00 | 1.0 |
| 6.0 | 1 | 13.80 | 13.40 | 0 | 30.0 | 1.301 | 5.59 | 81 | 55 | 1 | 1 | 29.8 | 0.3 | 0.00 | 1.2 |
| 6.5 | 1 | 13.80 | 13.40 | 0 | 30.0 | 1.551 | 11.33 | 77 | 55 | 1 | 1 | 29.9 | 0.3 | 0.00 | 1.5 |
| 7.0 | 1 | 13.80 | 13.40 | 0 | 30.0 | 1.801 | 16.99 | 77 | 55 | 1 | 1 | 29.9 | 0.3 | 0.00 | 1.7 |
| 7.5 | 1 | 13.80 | 13.40 | 0 | 30.0 | 2.051 | 22.72 | 80 | 56 | 1 | 1 | 29.9 | 0.3 | 0.00 | 2.0 |
| 8.0 | 1 | 13.80 | 13.40 | 0 | 30.0 | 2.301 | 28.62 | 80 | 56 | 1 | 1 | 29.9 | 0.3 | 0.00 | 2.2 |
| 8.5 | 1 | 13.80 | 13.40 | 0 | 30.0 | 2.551 | 34.53 | 80 | 56 | 1 | 1 | 29.8 | 0.3 | 0.00 | 2.5 |
| 9.0 | 1 | 13.80 | 13.40 | 0 | 30.0 | 2.801 | 40.44 | 80 | 56 | 1 | 1 | 29.9 | 0.3 | 0.00 | 2.7 |
| 9.5 | 1 | 13.80 | 13.40 | 0 | 30.0 | 3.051 | 46.35 | 80 | 56 | 1 | 1 | 29.9 | 0.3 | 0.00 | 3.0 |
| 10.0 | 1 | 13.80 | 13.40 | 0 | 30.0 | 3.301 | 49.19 | 6 | 0 | 1 | 1 | 29.8 | 0.3 | 0.00 | 3.2 |
| 10.5 | 1 | 13.80 | 13.40 | 0 | 30.0 | 3.551 | 49.19 | 0 | 0 | 1 | 1 | 29.8 | 0.3 | 0.00 | 3.5 |
| 11.0 | 1 | 13.80 | 13.40 | 0 | 30.0 | 3.801 | 49.19 | 0 | 0 | 1 | 1 | 29.9 | 0.3 | 0.00 | 3.7 |
| 11.5 | 1 | 13.80 | 13.40 | 0 | 30.0 | 4.051 | 49.19 | 0 | 0 | 1 | 1 | 29.9 | 0.3 | 0.00 | 4.0 |
| 12.0 | 1 | 13.80 | 13.40 | 0 | 30.0 | 4.301 | 49.19 | 0 | 0 | 1 | 1 | 29.8 | 0.3 | 0.00 | 4.2 |
| 12.5 | 1 | 13.80 | 13.40 | 0 | 30.0 | 4.551 | 49.19 | 0 | 0 | 1 | 1 | 29.7 | 0.3 | 0.00 | 4.5 |
| 13.0 | 1 | 13.80 | 13.40 | 0 | 30.0 | 4.801 | 49.19 | 0 | 0 | 1 | 1 | 29.9 | 0.3 | 0.00 | 4.7 |
| 13.5 | 1 | 13.80 | 13.40 | 0 | 30.0 | 5.051 | 49.19 | 0 | 53 | 2 | 2 | 29.9 | 0.3 | 0.31 | 5.0 |
| 14.0 | 1 | 13.80 | 13.40 | 0 | 30.0 | 5.301 | 53.66 | 80 | 56 | 2 | 2 | 29.7 | 0.3 | 0.31 | 5.1 |
| 14.5 | 1 | 13.80 | 13.40 | 0 | 30.0 | 5.551 | 59.56 | 80 | 56 | 2 | 2 | 29.9 | 0.3 | 0.31 | 5.5 |
| 15.0 | 1 | 13.80 | 13.40 | 0 | 30.0 | 5.801 | 65.47 | 80 | 56 | 2 | 2 | 29.9 | 0.3 | 0.31 | 5.7 |
| 15.5 | 1 | 13.80 | 13.40 | 0 | 30.0 | 6.051 | 71.38 | 80 | 56 | 2 | 2 | 29.8 | 0.3 | 0.31 | 5.9 |
| 16.0 | 1 | 13.80 | 13.40 | 0 | 30.0 | 6.301 | 77.29 | 80 | 56 | 2 | 2 | 29.9 | 0.3 | 0.31 | 6.2 |
| 16.5 | 1 | 13.80 | 13.40 | 0 | 30.0 | 6.551 | 83.19 | 80 | 56 | 2 | 2 | 29.9 | 0.3 | 0.31 | 6.4 |
| 17.0 | 1 | 13.80 | 13.40 | 0 | 30.0 | 6.801 | 89.10 | 80 | 56 | 2 | 2 | 29.8 | 0.3 | 0.31 | 6.7 |
| 17.5 | 1 | 13.80 | 13.40 | 0 | 30.0 | 7.051 | 94.51 | 36 | 0 | 2 | 2 | 29.8 | 0.3 | 0.31 | 7.0 |
| 18.0 | 1 | 13.80 | 13.40 | 0 | 30.0 | 7.301 | 94.55 | 0 | 0 | 2 | 2 | 29.9 | 0.3 | 0.31 | 7.1 |
| 18.5 | 1 | 13.80 | 13.40 | 0 | 30.0 | 7.551 | 94.55 | 0 | 0 | 2 | 2 | 29.9 | 0.3 | 0.31 | 7.5 |
| 19.0 | 1 | 13.80 | 13.40 | 0 | 30.0 | 7.801 | 94.55 | 0 | 0 | 2 | 2 | 29.8 | 0.3 | 0.31 | 7.6 |
| 19.5 | 1 | 13.80 | 13.40 | 0 | 30.0 | 8.051 | 94.55 | 0 | 0 | 2 | 2 | 29.7 | 0.3 | 0.31 | 7.9 |
| 20.0 | 1 | 13.80 | 13.40 | 0 | 30.0 | 8.301 | 94.55 | 0 | 0 | 2 | 2 | 29.9 | 0.3 | 0.31 | 8.1 |
| 20.5 | 1 | 13.80 | 13.40 | 0 | 30.0 | 8.551 | 94.55 | 0 | 0 | 2 | 2 | 29.9 | 0.3 | 0.31 | 8.4 |
| 21.0 | 1 | 13.80 | 13.40 | 0 | 30.0 | 8.801 | 94.55 | 0 | 0 | 2 | 2 | 29.7 | 0.3 | 0.31 | 8.6 |
| 21.5 | 1 | 13.80 | 13.40 | 0 | 30.0 | 9.051 | 94.55 | 0 | 44 | 3 | 3 | 29.9 | 0.3 | 0.31 | 8.9 |
| 22.0 | 1 | 13.80 | 13.40 | 0 | 30.0 | 9.301 | 98.36 | 80 | 56 | 3 | 3 | 29.9 | 0.3 | 0.31 | 9.1 |
| 22.5 | 1 | 13.80 | 13.40 | 0 | 30.0 | 9.551 | 104.26 | 80 | 56 | 3 | 3 | 29.8 | 0.3 | 0.31 | 9.4 |
| 23.0 | 1 | 13.80 | 13.40 | 0 | 30.0 | 9.801 | 110.17 | 80 | 56 | 3 | 3 | 29.9 | 0.3 | 0.31 | 9.6 |
| 23.5 | 1 | 13.80 | 13.40 | 0 | 30.0 | 10.051 | 116.08 | 80 | 56 | 3 | 3 | 29.9 | 0.3 | 0.31 | 9.9 |
| 24.0 | 1 | 13.80 | 13.40 | 0 | 30.0 | 10.301 | 121.99 | 80 | 56 | 3 | 3 | 29.8 | 0.3 | 0.31 | 10.1 |
| 24.5 | 1 | 13.80 | 13.40 | 0 | 30.0 | 10.551 | 127.90 | 80 | 56 | 3 | 3 | 29.7 | 0.3 | 0.31 | 10.4 |
| 25.0 | 1 | 13.80 | 13.40 | 0 | 30.0 | 10.801 | 133.81 | 80 | 56 | 3 | 3 | 29.9 | 0.3 | 0.31 | 10.6 |
| 25.5 | 1 | 13.80 | 13.40 | 0 | 30.0 | 11.051 | 139.69 | 66 | 0 | 3 | 3 | 29.9 | 0.3 | 0.31 | 10.9 |
| 26.0 | 1 | 13.80 | 13.40 | 0 | 30.0 | 11.301 | 140.08 | 0 | 0 | 3 | 3 | 29.8 | 0.3 | 0.31 | 11.1 |
| 26.5 | 1 | 13.80 | 13.40 | 0 | 30.0 | 11.551 | 140.08 | 0 | 0 | 3 | 3 | 29.9 | 0.3 | 0.31 | 11.4 |
| 27.0 | 1 | 13.80 | 13.40 | 0 | 30.0 | 11.801 | 140.08 | 0 | 0 | 3 | 3 | 29.9 | 0.3 | 0.31 | 11.6 |
| 27.5 | 1 | 13.80 | 13.40 | 0 | 30.0 | 12.051 | 140.08 | 0 | 0 | 3 | 3 | 29.9 | 0.3 | 0.31 | 11.9 |
| 28.0 | 1 | 13.80 | 13.40 | 0 | 30.0 | 12.301 | 140.08 | 0 | 0 | 3 | 3 | 29.9 | 0.3 | 0.31 | 12.1 |
| 28.5 | 1 | 13.80 | 13.40 | 0 | 30.0 | 12.551 | 140.08 | 0 | 0 | 3 | 3 | 29.9 | 0.3 | 0.31 | 12.4 |
| 29.0 | 1 | 13.80 | 13.40 | 0 | 30.0 | 12.801 | 140.08 | 0 | 0 | 3 | 3 | 29.9 | 0.3 | 0.31 | 12.6 |

… (1,742 more rows and more columns in the original file)

## fp6\_v2/traces/mopup.csv

[Open the file](output/fp6_v2/traces/mopup.csv) · CSV table, 615 KB

| t\_s | mcu\_on | vbat | vcap | pfail | flow\_gpm | water\_gal | foam\_ml | pump\_rpm | duty | starts | starts\_60s | disp\_flow | disp\_set\_pct | disp\_del\_pct | disp\_trip\_gal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 0 | 13.60 | 13.20 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.0 | 0.00 | 0.0 |
| 0.5 | 1 | 13.60 | 13.20 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.1 | 0.00 | 0.0 |
| 1.0 | 1 | 13.60 | 13.20 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.1 | 0.00 | 0.0 |
| 1.5 | 1 | 13.60 | 13.20 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.1 | 0.00 | 0.0 |
| 2.0 | 1 | 13.60 | 13.20 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.1 | 0.00 | 0.0 |
| 2.5 | 1 | 13.60 | 13.20 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.1 | 0.00 | 0.0 |
| 3.0 | 1 | 13.60 | 13.20 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.1 | 0.00 | 0.0 |
| 3.5 | 1 | 13.60 | 13.20 | 0 | 2.1 | 0.011 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.1 | 0.00 | 0.0 |
| 4.0 | 1 | 13.60 | 13.20 | 0 | 2.8 | 0.032 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.1 | 0.00 | 0.0 |
| 4.5 | 1 | 13.60 | 13.20 | 0 | 2.9 | 0.056 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.1 | 0.00 | 0.0 |
| 5.0 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.080 | 0.00 | 0 | 0 | 0 | 0 | 2.9 | 0.1 | 0.00 | 0.0 |
| 5.5 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.105 | 0.00 | 9 | 58 | 1 | 1 | 2.9 | 0.1 | 0.00 | 0.0 |
| 6.0 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.130 | 5.54 | 81 | 56 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.1 |
| 6.5 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.155 | 11.31 | 78 | 56 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.1 |
| 7.0 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.180 | 17.01 | 78 | 56 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.1 |
| 7.5 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.205 | 18.14 | 2 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.1 |
| 8.0 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.230 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.1 |
| 8.5 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.255 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.2 |
| 9.0 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.280 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.2 |
| 9.5 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.305 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.2 |
| 10.0 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.330 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.2 |
| 10.5 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.355 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.3 |
| 11.0 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.380 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.3 |
| 11.5 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.405 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.3 |
| 12.0 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.430 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.4 |
| 12.5 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.455 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.4 |
| 13.0 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.480 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.4 |
| 13.5 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.505 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.4 |
| 14.0 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.530 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.5 |
| 14.5 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.555 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.5 |
| 15.0 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.580 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.5 |
| 15.5 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.605 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.5 |
| 16.0 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.630 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.5 |
| 16.5 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.655 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.6 |
| 17.0 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.680 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.6 |
| 17.5 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.705 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.6 |
| 18.0 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.730 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.6 |
| 18.5 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.755 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.7 |
| 19.0 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.780 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.7 |
| 19.5 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.805 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.7 |
| 20.0 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.830 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.8 |
| 20.5 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.855 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.8 |
| 21.0 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.880 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.8 |
| 21.5 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.905 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.8 |
| 22.0 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.930 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.9 |
| 22.5 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.955 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.9 |
| 23.0 | 1 | 13.60 | 13.20 | 0 | 3.0 | 0.980 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.9 |
| 23.5 | 1 | 13.60 | 13.20 | 0 | 3.0 | 1.005 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.9 |
| 24.0 | 1 | 13.60 | 13.20 | 0 | 3.0 | 1.030 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 0.9 |
| 24.5 | 1 | 13.60 | 13.20 | 0 | 3.0 | 1.055 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 1.0 |
| 25.0 | 1 | 13.60 | 13.20 | 0 | 3.0 | 1.080 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 1.0 |
| 25.5 | 1 | 13.60 | 13.20 | 0 | 3.0 | 1.105 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 1.0 |
| 26.0 | 1 | 13.60 | 13.20 | 0 | 3.0 | 1.130 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 1.0 |
| 26.5 | 1 | 13.60 | 13.20 | 0 | 3.0 | 1.155 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 1.1 |
| 27.0 | 1 | 13.60 | 13.20 | 0 | 3.0 | 1.180 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 1.1 |
| 27.5 | 1 | 13.60 | 13.20 | 0 | 3.0 | 1.205 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 1.1 |
| 28.0 | 1 | 13.60 | 13.20 | 0 | 3.0 | 1.230 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 1.1 |
| 28.5 | 1 | 13.60 | 13.20 | 0 | 3.0 | 1.255 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 1.2 |
| 29.0 | 1 | 13.60 | 13.20 | 0 | 3.0 | 1.280 | 18.14 | 0 | 0 | 1 | 1 | 3.0 | 0.1 | 0.00 | 1.2 |

… (5,942 more rows and more columns in the original file)

## fp6\_v2/traces/two\_lines.csv

[Open the file](output/fp6_v2/traces/two_lines.csv) · CSV table, 131 KB

| t\_s | mcu\_on | vbat | vcap | pfail | flow\_gpm | water\_gal | foam\_ml | pump\_rpm | duty | starts | starts\_60s | disp\_flow | disp\_set\_pct | disp\_del\_pct | disp\_trip\_gal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.0 | 0 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 0.0 | 0.00 | 0.0 |
| 0.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 1.0 | 0.00 | 120.0 |
| 1.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 1.0 | 0.00 | 120.0 |
| 1.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 1.0 | 0.00 | 120.0 |
| 2.0 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 1.0 | 0.00 | 120.0 |
| 2.5 | 1 | 13.80 | 13.40 | 0 | 0.0 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 1.0 | 0.00 | 120.0 |
| 3.0 | 1 | 13.80 | 13.40 | 0 | 0.1 | 0.000 | 0.00 | 0 | 0 | 0 | 0 | 0.0 | 1.0 | 0.00 | 120.0 |
| 3.5 | 1 | 13.80 | 13.40 | 0 | 42.9 | 0.216 | 0.00 | 0 | 0 | 0 | 0 | 34.1 | 1.0 | 0.00 | 120.1 |
| 4.0 | 1 | 13.80 | 13.40 | 0 | 55.1 | 0.635 | 0.00 | 0 | 0 | 0 | 0 | 51.3 | 1.0 | 0.00 | 120.4 |
| 4.5 | 1 | 13.80 | 13.40 | 0 | 58.6 | 1.111 | 0.00 | 0 | 0 | 0 | 0 | 58.1 | 1.0 | 0.00 | 121.0 |
| 5.0 | 1 | 13.80 | 13.40 | 0 | 59.6 | 1.605 | 0.00 | 0 | 0 | 0 | 0 | 59.2 | 1.0 | 0.00 | 121.4 |
| 5.5 | 1 | 13.80 | 13.40 | 0 | 59.9 | 2.103 | 3.50 | 217 | 143 | 1 | 1 | 59.8 | 1.0 | 0.00 | 122.0 |
| 6.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 2.602 | 31.70 | 386 | 154 | 1 | 1 | 59.8 | 1.0 | 0.00 | 122.4 |
| 6.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 3.102 | 61.23 | 354 | 144 | 1 | 1 | 59.9 | 1.0 | 0.00 | 123.0 |
| 7.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 3.602 | 88.35 | 327 | 136 | 1 | 1 | 59.9 | 1.0 | 0.00 | 123.4 |
| 7.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 4.102 | 113.49 | 306 | 129 | 1 | 1 | 59.9 | 1.0 | 0.00 | 124.0 |
| 8.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 4.602 | 137.18 | 291 | 124 | 1 | 1 | 59.9 | 1.0 | 0.00 | 124.4 |
| 8.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 5.102 | 159.80 | 279 | 122 | 1 | 1 | 59.9 | 1.0 | 0.00 | 125.0 |
| 9.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 5.602 | 181.53 | 269 | 119 | 1 | 1 | 59.9 | 1.0 | 0.00 | 125.4 |
| 9.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 6.102 | 202.59 | 262 | 116 | 1 | 1 | 59.9 | 1.0 | 0.00 | 126.0 |
| 10.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 6.602 | 223.14 | 256 | 113 | 1 | 1 | 59.9 | 1.0 | 0.00 | 126.4 |
| 10.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 7.102 | 243.23 | 251 | 113 | 1 | 1 | 59.9 | 1.0 | 1.20 | 127.0 |
| 11.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 7.602 | 263.01 | 248 | 110 | 1 | 1 | 59.9 | 1.0 | 1.20 | 127.4 |
| 11.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 8.102 | 282.60 | 246 | 111 | 1 | 1 | 59.9 | 1.0 | 1.20 | 128.0 |
| 12.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 8.602 | 302.04 | 244 | 110 | 1 | 1 | 59.9 | 1.0 | 1.20 | 128.4 |
| 12.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 9.102 | 321.36 | 242 | 110 | 1 | 1 | 59.9 | 1.0 | 1.20 | 129.0 |
| 13.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 9.602 | 340.57 | 242 | 110 | 1 | 1 | 59.9 | 1.0 | 1.20 | 129.4 |
| 13.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 10.102 | 359.71 | 241 | 110 | 1 | 1 | 59.9 | 1.0 | 1.20 | 130.0 |
| 14.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 10.602 | 378.80 | 240 | 110 | 1 | 1 | 59.9 | 1.0 | 1.20 | 130.4 |
| 14.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 11.102 | 397.85 | 240 | 110 | 1 | 1 | 59.9 | 1.0 | 1.20 | 131.0 |
| 15.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 11.602 | 416.87 | 240 | 109 | 1 | 1 | 59.9 | 1.0 | 1.20 | 131.4 |
| 15.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 12.102 | 435.87 | 239 | 109 | 1 | 1 | 59.9 | 1.0 | 1.11 | 132.0 |
| 16.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 12.602 | 454.83 | 239 | 109 | 1 | 1 | 59.9 | 1.0 | 1.11 | 132.4 |
| 16.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 13.102 | 473.78 | 239 | 109 | 1 | 1 | 59.9 | 1.0 | 1.11 | 133.0 |
| 17.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 13.602 | 492.74 | 239 | 109 | 1 | 1 | 59.9 | 1.0 | 1.11 | 133.4 |
| 17.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 14.102 | 511.69 | 239 | 109 | 1 | 1 | 59.9 | 1.0 | 1.11 | 134.0 |
| 18.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 14.602 | 530.63 | 239 | 109 | 1 | 1 | 59.9 | 1.0 | 1.11 | 134.4 |
| 18.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 15.102 | 549.60 | 238 | 108 | 1 | 1 | 59.9 | 1.0 | 1.11 | 135.0 |
| 19.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 15.602 | 568.47 | 238 | 108 | 1 | 1 | 59.9 | 1.0 | 1.11 | 135.4 |
| 19.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 16.102 | 587.36 | 238 | 108 | 1 | 1 | 59.9 | 1.0 | 1.11 | 136.0 |
| 20.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 16.602 | 606.25 | 238 | 108 | 1 | 1 | 59.9 | 1.0 | 1.11 | 136.4 |
| 20.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 17.102 | 625.13 | 238 | 108 | 1 | 1 | 59.9 | 1.0 | 1.07 | 137.0 |
| 21.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 17.602 | 644.03 | 238 | 108 | 1 | 1 | 59.9 | 1.0 | 1.07 | 137.4 |
| 21.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 18.102 | 662.93 | 238 | 107 | 1 | 1 | 59.9 | 1.0 | 1.07 | 138.0 |
| 22.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 18.602 | 681.83 | 238 | 107 | 1 | 1 | 59.9 | 1.0 | 1.07 | 138.4 |
| 22.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 19.102 | 700.73 | 239 | 108 | 1 | 1 | 59.9 | 1.0 | 1.07 | 139.0 |
| 23.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 19.602 | 719.63 | 239 | 107 | 1 | 1 | 59.9 | 1.0 | 1.07 | 139.4 |
| 23.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 20.102 | 738.54 | 238 | 109 | 1 | 1 | 59.9 | 1.0 | 1.07 | 140.0 |
| 24.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 20.602 | 757.43 | 239 | 109 | 1 | 1 | 59.9 | 1.0 | 1.07 | 140.4 |
| 24.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 21.102 | 776.32 | 238 | 109 | 1 | 1 | 59.9 | 1.0 | 1.07 | 141.0 |
| 25.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 21.602 | 795.22 | 238 | 109 | 1 | 1 | 59.9 | 1.0 | 1.07 | 141.4 |
| 25.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 22.102 | 814.12 | 238 | 109 | 1 | 1 | 59.9 | 1.0 | 1.01 | 142.0 |
| 26.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 22.602 | 833.02 | 238 | 109 | 1 | 1 | 59.9 | 1.0 | 1.01 | 142.4 |
| 26.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 23.102 | 851.92 | 238 | 109 | 1 | 1 | 59.9 | 1.0 | 1.01 | 143.0 |
| 27.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 23.602 | 870.81 | 238 | 108 | 1 | 1 | 59.9 | 1.0 | 1.01 | 143.4 |
| 27.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 24.102 | 889.69 | 238 | 108 | 1 | 1 | 59.9 | 1.0 | 1.01 | 144.0 |
| 28.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 24.602 | 908.59 | 238 | 108 | 1 | 1 | 59.9 | 1.0 | 1.01 | 144.4 |
| 28.5 | 1 | 13.80 | 13.40 | 0 | 60.0 | 25.102 | 927.48 | 238 | 108 | 1 | 1 | 59.9 | 1.0 | 1.01 | 145.0 |
| 29.0 | 1 | 13.80 | 13.40 | 0 | 60.0 | 25.602 | 946.36 | 238 | 108 | 1 | 1 | 59.9 | 1.0 | 1.01 | 145.4 |

… (1,142 more rows and more columns in the original file)
