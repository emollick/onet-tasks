/* ------------------------------------------------------------------------
 * load_mgr.h    Electrical load manager - interface
 * Brightmoor Rescue Body Co.   Electrical & Controls
 * Platform: BCM-24 body controller (Cortex-M4F, single precision FPU)
 *
 * Rev 3.0  2026-07-06  T. Garrett   struct passing, rear door input, valid
 *                                   flags for V and I. INTERFACE IS FROZEN
 *                                   for S153 - the BCM build already uses it.
 * Rev 2.1  2023-02-14  T. Garrett   status byte for crew display
 * Rev 2.0  2021-09-30  T. Garrett   first multiplexed version (S149)
 * ------------------------------------------------------------------------ */
#ifndef LOAD_MGR_H
#define LOAD_MGR_H

#include <stdint.h>
#include <stdbool.h>

/* Output channel n (CH01..CH24) is bit n-1 in every request / enable word. */
#define LM_CH(n)      ((uint32_t)1u << ((n) - 1u))
#define LM_NUM_CH     24u

/* eng_state */
#define LM_ENG_OFF    0u      /* key on, engine not turning            */
#define LM_ENG_CRANK  1u
#define LM_ENG_RUN    2u      /* chassis reports run, idle or above     */

/* status byte to crew display */
#define LM_ST_NORMAL      0u
#define LM_ST_FAST_IDLE   1u  /* fast idle requested, nothing shed      */
#define LM_ST_SHEDDING    2u  /* one or more requested loads held off   */
#define LM_ST_CRITICAL    3u  /* see FR-214-12                          */

/* fault bits */
#define LM_FLT_VSTUD      0x01u
#define LM_FLT_IBATT      0x02u

typedef struct {
    float    v_stud;        /* V, module power stud, 10 Hz raw             */
    float    i_batt;        /* A, + = charging, - = discharging, 10 Hz raw */
    bool     v_stud_ok;     /* false = open, short or out of range         */
    bool     i_batt_ok;     /* false = sensor lost on LIN                  */
    uint16_t eng_rpm;       /* crankshaft rpm                              */
    uint8_t  eng_state;     /* LM_ENG_xxx                                  */
    float    veh_kph;
    bool     in_park;
    bool     park_brake;    /* true = set                                  */
    bool     svc_brake;     /* true = pedal pressed                        */
    bool     fi_inhibit;    /* true = chassis will not accept fast idle    */
    bool     rear_door;     /* true = either rear door open                */
    uint32_t req;           /* what the crew has switched on               */
} lm_in_t;

typedef struct {
    uint32_t out_en;        /* to high-side drivers                        */
    bool     fi_req;        /* fast idle request to chassis                */
    uint16_t fi_rpm;        /* set point, 50 rpm steps, 900-1400           */
    uint8_t  status;        /* LM_ST_xxx                                   */
    bool     alarm;         /* crew buzzer                                 */
    uint8_t  faults;        /* LM_FLT_xxx                                  */
} lm_out_t;

void lm_init(void);                                 /* once, at key-on      */
void lm_step(const lm_in_t *in, lm_out_t *out);     /* every 100 ms         */

#endif
