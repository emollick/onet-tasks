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
