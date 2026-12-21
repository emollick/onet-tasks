/* apinch.h   Express-up obstruction detection, public interface
 * Crabtree Regulator Works   SW 0.9.4
 */
#ifndef APINCH_H
#define APINCH_H

#include <stdint.h>

typedef enum { AP_IDLE = 0, AP_UP, AP_DEAD, AP_DOWN } AP_State_t;

typedef enum {
    AP_EVT_NONE = 0,
    AP_EVT_PINCH,          /* obstruction detected, reversing          */
    AP_EVT_STALL_MID,      /* stalled away from the top, reversing     */
    AP_EVT_CLOSED,         /* stalled at the top, position re-zeroed   */
    AP_EVT_REV_DONE        /* reversal travel complete                 */
} AP_Event_t;

typedef struct {
    uint16_t thr_run, thr_seal;
    int16_t  seal_cnt, inhibit_cnt;
    uint8_t  n_conf, blank_edges, ref_shift, vf_shift;
    int16_t  rev_cnt;
    uint16_t stall_ms, dead_ms;
    int16_t  zero_window;
} AP_Cal_t;

extern AP_Cal_t AP_Cal;     /* RAM copy, loaded from apinch_cal.h */

void AP_Init(uint16_t vbat_mV);

/* Express-up request from the switch or the fob. Ignored if not idle. */
void AP_RequestUp(void);

/* Input-capture ISR, both edges of the hall line.
 * tcap: free-running 16-bit timer, 8 us per tick.                    */
void AP_HallEdgeISR(uint16_t tcap);

/* 1 ms task. vbat_mV: supply at the module connector.                */
void AP_Task1ms(uint16_t vbat_mV);

/* Relay coil commands. Both off = both motor leads to ground.        */
uint8_t AP_RelayUp(void);
uint8_t AP_RelayDown(void);

/* Position: hall counts below the top reference, + = more open.      */
int16_t    AP_GetPos(void);
void       AP_SetPos(int16_t cnt);       /* bench / service tool use  */
uint16_t   AP_GetRpmN(void);
uint16_t   AP_GetRef(void);
AP_State_t AP_GetState(void);
AP_Event_t AP_GetLastEvent(void);

#endif
