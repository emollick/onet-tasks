# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SCW-ES-0417\_rev2.pdf

[Open the file](inputs/SCW-ES-0417_rev2.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
SCW-ES-0417 rev 2
Page 1
Sandhills Coachworks, Inc.
Express-up side window: feature specification
Document
SCW-ES-0417
Revision
2, August 31, 2026
Vehicle
Longleaf 19 shuttle, multipurpose passenger vehicle, GVWR 9,995 lb
Windows
Rear quarter, left and right, vertical travel 430 mm
Supplier
Crabtree Regulator Works, Raleigh, NC. Module CRW-WL2
Owner
Julie Lindqvist, vehicle compliance
1. Scope
This specification covers one-touch closing (express-up) of the two powered quarter windows. Express-up can
be commanded from the window switch or from the key fob with the ignition off and nobody in the vehicle. The
windows therefore rely on automatic reversal for compliance with FMVSS No. 118 (49 CFR 571.118). Sandhills
certifies the finished vehicle and will keep the supplier's evidence in its certification file.
2. Operating range
Requirements apply over the following range unless a requirement states otherwise.
Quantity
Minimum
Maximum
Note
Supply at module connector
10.0 V
16.0 V
Nominal 13.5 V
Ambient and component temperature
-30 °C
+80 °C
Nominal 23 °C
Opening at start of closing
Any
430 mm
Window may be at rest anywhere in its
travel
3. Requirements
ID
Requirement
AP-01
While closing in express-up, the window shall stop and reverse before it exerts a squeezing force of 100 N or
more on an obstruction. The obstruction is any test rod, at any opening, that FMVSS No. 118 prescribes for
automatic-reversal systems. Closing may begin from any rest position, including with the rod already in the
opening.
AP-02
After reversing on an obstruction the window shall come to rest at an opening FMVSS No. 118 accepts
following a reversal.
AP-03
With no obstruction the window shall close fully without reversing.
AP-04
With no obstruction the window shall close fully without reversing when the supply at the module falls from 13.5
V to 11.0 V in 5 ms, stays at 11.0 V for 500 ms and returns to 13.5 V in 5 ms. The event may occur at any point
in the travel.
AP-05
Full travel (430 mm to closed) shall take no more than 5.0 s at 13.5 V and 23 °C, and no more than 8.0 s at
10.0 V at the lowest operating temperature.
AP-06
Motor drive shall be removed within 0.6 s of the glass first touching the header at full close.
AP-07
Door slam and rough-road input shall not cause a reversal. Sandhills to supply the door acceleration trace
(open since revision 1).

--- page 2 of 2 ---
SCW-ES-0417 rev 2
Page 2
4. Evidence
4.1 Evidence may be physical measurement, simulation or both. The supplier shall give a verdict for each
requirement and state the conditions it covers.
4.2 Where simulation is used, the supplier shall show agreement between the model and measured data,
including at least one run that was not used to set the model up, and shall state the error.
4.3 Evidence shall be for the software and calibration release the supplier intends to ship.
5. Revision record
Rev
Date
Change
1
June 12, 2026
First issue
2
August 31, 2026
Fob closing added to scope. AP-04 hold time 200 ms changed to 500 ms. AP-05 cold
limit added.
```

## WL2\_parts\_list.xlsx

[Open the file](inputs/WL2_parts_list.xlsx) · Excel workbook, 6 KB

**Sheet: WL2 parts**

| CRW-WL2 window lift module, parts list |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Drawing WL2-000 rev F |   |   |   | Weighed TK 2026-08-12 |   |   |
| Item | Part no. | Description | Qty | Mass each (kg) | Moves with glass | Data |
| 1 | WL2-101 | Quarter glass, 4 mm tempered | 1 | 2.11 | Y | Sandhills supplied |
| 2 | WL2-114 | Glass carrier, glass-filled nylon | 1 | 0.46 | Y |   |
| 3 | WL2-115 | Clamp and pad set | 2 | 0.12 | Y | Torque 4 N·m |
| 4 | WL2-118 | Cable ferrule and slug | 2 | 0.045 | Y |   |
| 5 | WL2-120 | Guide rail, steel | 1 | 1.34 | N |   |
| 6 | WL2-131 | Cable drum | 1 | 0.052 | N | Cable pitch diameter 35.0 mm, direct on gearmotor output |
| 7 | WL2-133 | Lift cable, 1.5 mm, with conduit and tension spring | 1 | 0.11 | N | Single line, no pulley reduction |
| 8 | HD73-12L | Gearmotor, Haldane Drives | 1 | 0.61 | N | See data sheet HD-1184 |
| 9 | WL2-201 | Control board, HCS08, SW 0.9.4 | 1 | 0.048 | N | Hall input on timer capture, 8 us |
| 10 | WL2-207 | Relay, changeover, 12 V | 2 | 0.014 | N | Operate 7 ms typ, release 4 ms typ. One per motor lead, NO to supply, NC to ground |
| 11 | WL2-301 | Harness, module connector to motor, 18 AWG | 1 | 0.09 | N | Loop 0.12 ohm measured at 23 °C, both relay contacts included |
| 12 | WL2-140 | Header seal, EPDM, flocked | 1 | 0.29 | N | Sandhills supplied, glass enters near the top of travel |
| 13 | WL2-141 | Run channel, EPDM, pair | 1 | 0.44 | N | Sandhills supplied |

## apinch.c

[Open the file](inputs/apinch.c) · C file, 5 KB

```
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
```

## apinch.h

[Open the file](inputs/apinch.h) · H file, 2 KB

```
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
```

## apinch\_cal.h

[Open the file](inputs/apinch_cal.h) · H file, 2 KB

```
/* ------------------------------------------------------------------
 * apinch_cal.h    Express-up obstruction detection - calibration
 * Crabtree Regulator Works, Raleigh NC       module CRW-WL2 (LH/RH)
 *
 * Cal history
 *   A  2026-05-11 JN  first bench values
 *   B  2026-06-30 JN  BLANK_EDGES 10 -> 16, inrush was seeding a low ref
 *   C  2026-08-04 JN  N_CONF 2 -> 3
 *                     (THR_RUN 260, THR_SEAL 320, INHIBIT_CNT 16)
 *   D  2026-09-22 DW  THR_RUN 260 -> 340, THR_SEAL 320 -> 620
 *                     INHIBIT_CNT 16 -> 19
 *                     nuisance reversals at top seal in cold box
 * ------------------------------------------------------------------ */
#ifndef APINCH_CAL_H
#define APINCH_CAL_H

#define AP_CAL_REV          'D'

#define AP_THR_RUN          340u   /* rpm (normalised), open glass run     */
#define AP_THR_SEAL         620u   /* rpm (normalised), header seal zone   */
#define AP_SEAL_CNT          60    /* pos <= this: header seal zone        */
#define AP_INHIBIT_CNT       19    /* pos <= this: detection off, top stop */
#define AP_N_CONF             3u   /* consecutive edges over threshold     */
#define AP_BLANK_EDGES       16u   /* edges ignored after motor start      */
#define AP_REF_SHIFT          4u   /* reference tracking, per edge         */
#define AP_VF_SHIFT           4u   /* supply filter, per 1 ms task         */
#define AP_REV_CNT          185    /* reversal travel, counts              */
#define AP_STALL_MS          90u   /* no edge for this long = stalled      */
#define AP_DEAD_MS           25u   /* both relays released, up -> down     */
#define AP_ZERO_WINDOW       40    /* stall inside this many cnt = closed  */

#endif
```

## bench\_freerun.csv

[Open the file](inputs/bench_freerun.csv) · CSV table, 1.4 MB

| run | t\_s | v\_mod | i\_mot | hall | ecu\_pos | rly\_up | rly\_dn | glass\_open\_mm |
|---|---|---|---|---|---|---|---|---|
| F01 | 0.000 | 13.51 | 0.05 | 0 | 588 | 1 | 0 | 429.34 |
| F01 | 0.001 | 13.50 | -0.02 | 1 | 587 | 1 | 0 | 429.31 |
| F01 | 0.002 | 13.48 | 0.03 | 1 | 587 | 1 | 0 | 429.27 |
| F01 | 0.003 | 13.50 | 0.05 | 1 | 587 | 1 | 0 | 429.31 |
| F01 | 0.004 | 13.50 | -0.03 | 1 | 587 | 1 | 0 | 429.24 |
| F01 | 0.005 | 13.49 | -0.03 | 1 | 587 | 1 | 0 | 429.29 |
| F01 | 0.006 | 13.50 | -0.01 | 1 | 587 | 1 | 0 | 429.34 |
| F01 | 0.007 | 13.51 | -0.04 | 1 | 587 | 1 | 0 | 429.36 |
| F01 | 0.008 | 13.48 | 6.14 | 0 | 586 | 1 | 0 | 429.42 |
| F01 | 0.009 | 13.45 | 8.22 | 0 | 586 | 1 | 0 | 429.29 |
| F01 | 0.010 | 13.46 | 8.69 | 0 | 586 | 1 | 0 | 429.33 |
| F01 | 0.011 | 13.47 | 8.48 | 0 | 586 | 1 | 0 | 429.24 |
| F01 | 0.012 | 13.47 | 8.17 | 0 | 586 | 1 | 0 | 429.28 |
| F01 | 0.013 | 13.46 | 7.66 | 0 | 586 | 1 | 0 | 429.37 |
| F01 | 0.014 | 13.46 | 7.22 | 0 | 586 | 1 | 0 | 429.37 |
| F01 | 0.015 | 13.47 | 6.66 | 0 | 586 | 1 | 0 | 429.38 |
| F01 | 0.016 | 13.49 | 6.31 | 0 | 586 | 1 | 0 | 429.31 |
| F01 | 0.017 | 13.50 | 5.97 | 0 | 586 | 1 | 0 | 429.38 |
| F01 | 0.018 | 13.48 | 5.62 | 0 | 586 | 1 | 0 | 429.30 |
| F01 | 0.019 | 13.46 | 5.28 | 0 | 586 | 1 | 0 | 429.34 |
| F01 | 0.020 | 13.50 | 4.98 | 0 | 586 | 1 | 0 | 429.37 |
| F01 | 0.021 | 13.49 | 4.65 | 0 | 586 | 1 | 0 | 429.36 |
| F01 | 0.022 | 13.48 | 4.41 | 0 | 586 | 1 | 0 | 429.38 |
| F01 | 0.023 | 13.47 | 4.26 | 1 | 585 | 1 | 0 | 429.34 |
| F01 | 0.024 | 13.49 | 3.97 | 1 | 585 | 1 | 0 | 429.41 |
| F01 | 0.025 | 13.50 | 3.79 | 1 | 585 | 1 | 0 | 429.31 |
| F01 | 0.026 | 13.50 | 3.59 | 1 | 585 | 1 | 0 | 429.38 |
| F01 | 0.027 | 13.49 | 3.43 | 1 | 585 | 1 | 0 | 429.35 |
| F01 | 0.028 | 13.49 | 3.30 | 1 | 585 | 1 | 0 | 429.32 |
| F01 | 0.029 | 13.47 | 3.10 | 1 | 585 | 1 | 0 | 429.35 |
| F01 | 0.030 | 13.48 | 3.00 | 1 | 585 | 1 | 0 | 429.25 |
| F01 | 0.031 | 13.49 | 2.92 | 1 | 585 | 1 | 0 | 429.37 |
| F01 | 0.032 | 13.51 | 2.79 | 0 | 584 | 1 | 0 | 429.32 |
| F01 | 0.033 | 13.50 | 2.64 | 0 | 584 | 1 | 0 | 429.31 |
| F01 | 0.034 | 13.50 | 2.61 | 0 | 584 | 1 | 0 | 429.23 |
| F01 | 0.035 | 13.50 | 2.57 | 0 | 584 | 1 | 0 | 429.24 |
| F01 | 0.036 | 13.51 | 2.46 | 0 | 584 | 1 | 0 | 429.39 |
| F01 | 0.037 | 13.49 | 2.43 | 0 | 584 | 1 | 0 | 429.35 |
| F01 | 0.038 | 13.51 | 2.40 | 0 | 584 | 1 | 0 | 429.37 |
| F01 | 0.039 | 13.48 | 2.35 | 1 | 583 | 1 | 0 | 429.38 |
| F01 | 0.040 | 13.50 | 2.39 | 1 | 583 | 1 | 0 | 429.29 |
| F01 | 0.041 | 13.49 | 2.27 | 1 | 583 | 1 | 0 | 429.31 |
| F01 | 0.042 | 13.51 | 2.36 | 1 | 583 | 1 | 0 | 429.28 |
| F01 | 0.043 | 13.52 | 2.33 | 1 | 583 | 1 | 0 | 429.18 |
| F01 | 0.044 | 13.49 | 2.30 | 1 | 583 | 1 | 0 | 429.28 |
| F01 | 0.045 | 13.49 | 2.29 | 1 | 583 | 1 | 0 | 429.27 |
| F01 | 0.046 | 13.45 | 2.24 | 1 | 583 | 1 | 0 | 429.17 |
| F01 | 0.047 | 13.50 | 2.27 | 0 | 582 | 1 | 0 | 429.22 |
| F01 | 0.048 | 13.49 | 2.33 | 0 | 582 | 1 | 0 | 429.11 |
| F01 | 0.049 | 13.49 | 2.40 | 0 | 582 | 1 | 0 | 429.07 |
| F01 | 0.050 | 13.48 | 2.39 | 0 | 582 | 1 | 0 | 429.01 |
| F01 | 0.051 | 13.46 | 2.36 | 0 | 582 | 1 | 0 | 428.88 |
| F01 | 0.052 | 13.48 | 2.36 | 0 | 582 | 1 | 0 | 428.81 |
| F01 | 0.053 | 13.49 | 2.46 | 0 | 582 | 1 | 0 | 428.76 |
| F01 | 0.054 | 13.50 | 2.39 | 1 | 581 | 1 | 0 | 428.65 |
| F01 | 0.055 | 13.49 | 2.37 | 1 | 581 | 1 | 0 | 428.57 |
| F01 | 0.056 | 13.50 | 2.47 | 1 | 581 | 1 | 0 | 428.43 |
| F01 | 0.057 | 13.50 | 2.38 | 1 | 581 | 1 | 0 | 428.28 |
| F01 | 0.058 | 13.46 | 2.42 | 1 | 581 | 1 | 0 | 428.18 |

… (38,802 more rows in the original file)

## bench\_notes\_TK.docx

[Open the file](inputs/bench_notes_TK.docx) · Word document, 38 KB

#### WL2 bench notes, August 2026

Tamika Kelly. Rig on loan from Sandhills (one left quarter window, production seals), returned September 18. Module serial WL2-0007, motor HD73-12L from stock.

##### Channels

| **Column**     | **What it is**                                     | **How**                                                                |
|----------------|----------------------------------------------------|------------------------------------------------------------------------|
| v_mod          | Supply at module connector, V                      | Divider, 1 kHz                                                         |
| i_mot          | Motor current, A, + = up                           | Shunt in the motor lead, 1 kHz                                         |
| hall           | Hall line as the module sees it, 0/1               | Logic input, read at 1 kHz                                             |
| ecu_pos        | AP_GetPos(), counts                                | Debug port, 1 kHz                                                      |
| rly_up, rly_dn | Relay coil commands from the module                | Debug port                                                             |
| glass_open_mm  | Opening, top edge of glass to header, 0 = touching | Laser, 1 kHz, no filter                                                |
| load_N         | Force on the pinch gauge (pinch runs only)         | 500 N S-beam, conditioner output on its 3 Hz one-pole low-pass setting |

t_s = 0 is the express-up request in every run. One full close to the top stop was done before each free run at that run's temperature and voltage, and before the pinch set at 23 °C, 13.5 V.

##### Free runs (bench_freerun.csv)

| **Run** | **Date** | **Temp** | **Supply** | **Auto-reverse** | **Result**                                              |
|---------|----------|----------|------------|------------------|---------------------------------------------------------|
| F01     | Aug 18   | 23 °C    | 13.5 V     | Off              | Closed                                                  |
| F02     | Aug 18   | 23 °C    | 10.0 V     | Off              | Closed                                                  |
| F03     | Aug 18   | 23 °C    | 16.0 V     | Off              | Closed                                                  |
| F04     | Aug 27   | -20 °C   | 13.5 V     | Off              | Closed                                                  |
| F05     | Aug 27   | -20 °C   | 10.0 V     | Off              | Closed                                                  |
| F06     | Aug 28   | 70 °C    | 13.5 V     | Off              | Closed                                                  |
| F07     | Aug 27   | -20 °C   | 12.0 V     | On, cal C        | Reversed by itself near the top, nothing in the opening |

Auto-reverse off means both thresholds set to 65535 with the service tool. Cold box will not hold below -20 °C with the door cable through the port. F07 did the same thing three times out of three, only F07 was logged. Told Dakota.

##### Pinch runs (bench_pinch.csv)

SW 0.9.4, cal C, 23 °C, August 19. Spring gauge, 10 N/mm, fixed to the header so its face is at the listed opening. Window started about 120 mm below the gauge.

| **Run** | **Gauge at** | **Supply** | **Peak load_N** | **Result**            |
|---------|--------------|------------|-----------------|-----------------------|
| P01     | 200 mm       | 13.5 V     | 48.0 N          | Reversed, under 100 N |
| P02     | 100 mm       | 13.5 V     | 48.2 N          | Reversed, under 100 N |
| P03     | 50 mm        | 13.5 V     | 48.5 N          | Reversed, under 100 N |
| P04     | 30 mm        | 13.5 V     | 52.7 N          | Reversed, under 100 N |
| P05     | 50 mm        | 12.0 V     | 47.8 N          | Reversed, under 100 N |
| P06     | 100 mm       | 16.0 V     | 55.8 N          | Reversed, under 100 N |

##### Regulator pull (bench_pull.csv)

August 12, 23 °C. Window half open, motor unpowered. Glass loaded downward at the top edge with the hand winch, 0 to 240 N and back, three times. glass_down_mm is zeroed at the start of cycle 1. Force is what the winch adds, so glass weight is not in it. Drum did not turn.

##### Odds and ends

- Moving parts weighed on August 12, values are in the parts list.

- Seal drag at the top felt much heavier in the cold box than at room temperature. No extra squeak or chatter.

- Motor case 31 °C at most during the 23 °C runs.

## bench\_pinch.csv

[Open the file](inputs/bench_pinch.csv) · CSV table, 570 KB

| run | t\_s | v\_mod | i\_mot | hall | ecu\_pos | rly\_up | rly\_dn | glass\_open\_mm | load\_N |
|---|---|---|---|---|---|---|---|---|---|
| P01 | 0.000 | 13.47 | -0.03 | 0 | 442 | 1 | 0 | 319.35 | 0.5 |
| P01 | 0.001 | 13.49 | -0.01 | 1 | 441 | 1 | 0 | 319.32 | 0.2 |
| P01 | 0.002 | 13.50 | 0.03 | 1 | 441 | 1 | 0 | 319.41 | 0.3 |
| P01 | 0.003 | 13.52 | 0.03 | 1 | 441 | 1 | 0 | 319.34 | 0.1 |
| P01 | 0.004 | 13.50 | 0.03 | 1 | 441 | 1 | 0 | 319.40 | 0.4 |
| P01 | 0.005 | 13.52 | -0.01 | 1 | 441 | 1 | 0 | 319.37 | 0.3 |
| P01 | 0.006 | 13.51 | 0.11 | 1 | 441 | 1 | 0 | 319.32 | 0.6 |
| P01 | 0.007 | 13.52 | -0.01 | 1 | 441 | 1 | 0 | 319.31 | 0.2 |
| P01 | 0.008 | 13.46 | 6.16 | 0 | 440 | 1 | 0 | 319.39 | 0.4 |
| P01 | 0.009 | 13.47 | 8.15 | 0 | 440 | 1 | 0 | 319.39 | 0.4 |
| P01 | 0.010 | 13.49 | 8.69 | 0 | 440 | 1 | 0 | 319.35 | 0.3 |
| P01 | 0.011 | 13.44 | 8.48 | 0 | 440 | 1 | 0 | 319.36 | 0.7 |
| P01 | 0.012 | 13.46 | 8.13 | 0 | 440 | 1 | 0 | 319.37 | 0.4 |
| P01 | 0.013 | 13.47 | 7.69 | 0 | 440 | 1 | 0 | 319.36 | 0.2 |
| P01 | 0.014 | 13.49 | 7.15 | 0 | 440 | 1 | 0 | 319.34 | 0.7 |
| P01 | 0.015 | 13.46 | 6.74 | 0 | 440 | 1 | 0 | 319.37 | 0.6 |
| P01 | 0.016 | 13.46 | 6.30 | 0 | 440 | 1 | 0 | 319.38 | 0.7 |
| P01 | 0.017 | 13.49 | 5.96 | 0 | 440 | 1 | 0 | 319.40 | 0.1 |
| P01 | 0.018 | 13.48 | 5.53 | 0 | 440 | 1 | 0 | 319.37 | -0.1 |
| P01 | 0.019 | 13.48 | 5.23 | 0 | 440 | 1 | 0 | 319.38 | 0.3 |
| P01 | 0.020 | 13.48 | 4.94 | 0 | 440 | 1 | 0 | 319.40 | 0.5 |
| P01 | 0.021 | 13.47 | 4.53 | 0 | 440 | 1 | 0 | 319.39 | 0.1 |
| P01 | 0.022 | 13.47 | 4.43 | 0 | 440 | 1 | 0 | 319.31 | 0.5 |
| P01 | 0.023 | 13.48 | 4.21 | 1 | 439 | 1 | 0 | 319.43 | 0.2 |
| P01 | 0.024 | 13.49 | 3.99 | 1 | 439 | 1 | 0 | 319.33 | 0.4 |
| P01 | 0.025 | 13.46 | 3.82 | 1 | 439 | 1 | 0 | 319.37 | 0.4 |
| P01 | 0.026 | 13.49 | 3.55 | 1 | 439 | 1 | 0 | 319.36 | 0.1 |
| P01 | 0.027 | 13.50 | 3.39 | 1 | 439 | 1 | 0 | 319.33 | 0.4 |
| P01 | 0.028 | 13.49 | 3.23 | 1 | 439 | 1 | 0 | 319.41 | 0.4 |
| P01 | 0.029 | 13.47 | 3.12 | 1 | 439 | 1 | 0 | 319.33 | 0.3 |
| P01 | 0.030 | 13.48 | 2.99 | 1 | 439 | 1 | 0 | 319.35 | 0.4 |
| P01 | 0.031 | 13.48 | 2.94 | 1 | 439 | 1 | 0 | 319.32 | 0.4 |
| P01 | 0.032 | 13.49 | 2.79 | 0 | 438 | 1 | 0 | 319.39 | 0.5 |
| P01 | 0.033 | 13.49 | 2.70 | 0 | 438 | 1 | 0 | 319.33 | 0.3 |
| P01 | 0.034 | 13.48 | 2.65 | 0 | 438 | 1 | 0 | 319.34 | 0.7 |
| P01 | 0.035 | 13.51 | 2.53 | 0 | 438 | 1 | 0 | 319.31 | -0.2 |
| P01 | 0.036 | 13.49 | 2.46 | 0 | 438 | 1 | 0 | 319.35 | 0.1 |
| P01 | 0.037 | 13.50 | 2.38 | 0 | 438 | 1 | 0 | 319.26 | 0.1 |
| P01 | 0.038 | 13.49 | 2.32 | 0 | 438 | 1 | 0 | 319.34 | 0.2 |
| P01 | 0.039 | 13.50 | 2.35 | 1 | 437 | 1 | 0 | 319.37 | 0.3 |
| P01 | 0.040 | 13.51 | 2.35 | 1 | 437 | 1 | 0 | 319.30 | 0.7 |
| P01 | 0.041 | 13.49 | 2.27 | 1 | 437 | 1 | 0 | 319.40 | 0.2 |
| P01 | 0.042 | 13.50 | 2.22 | 1 | 437 | 1 | 0 | 319.36 | 0.0 |
| P01 | 0.043 | 13.49 | 2.27 | 1 | 437 | 1 | 0 | 319.40 | 0.7 |
| P01 | 0.044 | 13.49 | 2.28 | 1 | 437 | 1 | 0 | 319.27 | -0.4 |
| P01 | 0.045 | 13.49 | 2.28 | 1 | 437 | 1 | 0 | 319.25 | -0.2 |
| P01 | 0.046 | 13.50 | 2.33 | 1 | 437 | 1 | 0 | 319.31 | 0.3 |
| P01 | 0.047 | 13.49 | 2.31 | 0 | 436 | 1 | 0 | 319.23 | -0.4 |
| P01 | 0.048 | 13.47 | 2.33 | 0 | 436 | 1 | 0 | 319.25 | 0.2 |
| P01 | 0.049 | 13.47 | 2.37 | 0 | 436 | 1 | 0 | 319.18 | 0.4 |
| P01 | 0.050 | 13.48 | 2.45 | 0 | 436 | 1 | 0 | 319.19 | 0.3 |
| P01 | 0.051 | 13.50 | 2.42 | 0 | 436 | 1 | 0 | 319.04 | 0.3 |
| P01 | 0.052 | 13.48 | 2.40 | 0 | 436 | 1 | 0 | 318.91 | -0.2 |
| P01 | 0.053 | 13.47 | 2.43 | 0 | 436 | 1 | 0 | 318.98 | 0.3 |
| P01 | 0.054 | 13.49 | 2.44 | 1 | 435 | 1 | 0 | 318.80 | 1.0 |
| P01 | 0.055 | 13.51 | 2.42 | 1 | 435 | 1 | 0 | 318.75 | 0.4 |
| P01 | 0.056 | 13.48 | 2.52 | 1 | 435 | 1 | 0 | 318.62 | 0.4 |
| P01 | 0.057 | 13.48 | 2.50 | 1 | 435 | 1 | 0 | 318.54 | 0.7 |
| P01 | 0.058 | 13.48 | 2.49 | 1 | 435 | 1 | 0 | 318.43 | 0.7 |

… (13,759 more rows in the original file)

## bench\_pull.csv

[Open the file](inputs/bench_pull.csv) · CSV table, 4 KB

| cycle | dir | force\_N | glass\_down\_mm |
|---|---|---|---|
| 1 | load | 0.0 | 0.01 |
| 1 | load | 5.8 | 0.36 |
| 1 | load | 13.1 | 0.84 |
| 1 | load | 17.9 | 1.19 |
| 1 | load | 23.6 | 1.62 |
| 1 | load | 29.8 | 1.82 |
| 1 | load | 35.5 | 1.98 |
| 1 | load | 42.2 | 2.20 |
| 1 | load | 48.2 | 2.38 |
| 1 | load | 53.9 | 2.56 |
| 1 | load | 60.6 | 2.79 |
| 1 | load | 66.2 | 2.94 |
| 1 | load | 73.1 | 3.14 |
| 1 | load | 78.6 | 3.32 |
| 1 | load | 83.7 | 3.48 |
| 1 | load | 90.2 | 3.69 |
| 1 | load | 96.7 | 3.90 |
| 1 | load | 102.3 | 4.05 |
| 1 | load | 108.5 | 4.26 |
| 1 | load | 114.6 | 4.45 |
| 1 | load | 120.3 | 4.64 |
| 1 | load | 125.9 | 4.81 |
| 1 | load | 131.4 | 4.98 |
| 1 | load | 138.2 | 5.19 |
| 1 | load | 144.9 | 5.40 |
| 1 | load | 149.6 | 5.52 |
| 1 | load | 155.6 | 5.75 |
| 1 | load | 162.2 | 5.93 |
| 1 | load | 167.8 | 6.12 |
| 1 | load | 174.1 | 6.29 |
| 1 | load | 179.6 | 6.49 |
| 1 | load | 185.6 | 6.67 |
| 1 | load | 191.8 | 6.87 |
| 1 | load | 199.4 | 7.13 |
| 1 | load | 204.1 | 7.23 |
| 1 | load | 209.6 | 7.43 |
| 1 | load | 216.0 | 7.63 |
| 1 | load | 221.8 | 7.81 |
| 1 | load | 227.0 | 7.96 |
| 1 | load | 234.0 | 8.19 |
| 1 | load | 240.5 | 8.40 |
| 1 | unload | 240.2 | 8.38 |
| 1 | unload | 234.0 | 8.40 |
| 1 | unload | 227.2 | 8.38 |
| 1 | unload | 222.4 | 8.39 |
| 1 | unload | 213.8 | 8.39 |
| 1 | unload | 210.5 | 8.37 |
| 1 | unload | 203.6 | 8.39 |
| 1 | unload | 197.6 | 8.37 |
| 1 | unload | 191.3 | 8.37 |
| 1 | unload | 186.5 | 8.39 |
| 1 | unload | 179.8 | 8.20 |
| 1 | unload | 173.6 | 7.99 |
| 1 | unload | 167.4 | 7.80 |
| 1 | unload | 161.1 | 7.59 |
| 1 | unload | 155.6 | 7.42 |
| 1 | unload | 150.1 | 7.26 |
| 1 | unload | 143.2 | 7.01 |
| 1 | unload | 137.5 | 6.84 |

… (187 more rows in the original file)

## motor\_HD73-12L\_datasheet.pdf

[Open the file](inputs/motor_HD73-12L_datasheet.pdf) · PDF, 54 KB

```
HD-1184 issue D. Haldane Drives reserves the right to change specifications.
Page 1
Haldane Drives
HD73-12L window lift gearmotor, 12 V
Data sheet HD-1184, issue D. Typical values at 25 °C and 12.0 V at the motor terminals.
Parameter
Value
Type
Two-pole brushed PM motor, ferrite magnets, copper winding
Terminal resistance, brushes included
1.25 ohm
Winding inductance
1.4 mH
Torque constant / back-EMF constant
0.0238 N·m/A, V·s/rad
Armature inertia, worm included
62 g·cm2
Gear
Worm, 73:1, self-locking
Speed sensor
One hall switch, one magnet pole pair on the armature shaft. Two
edges per armature revolution, duty 47 % / 53 %
Supply range
9 to 16 V
Temperature range
-40 to +85 °C
Duty at stall
5 s maximum, 25 °C
Performance at 12.0 V, 25 °C
Output torque (N·m)
Motor speed (rpm)
Output speed (rpm)
Current (A)
0.0
4542
62.2
0.54
0.5
4164
57.0
1.30
1.0
3786
51.9
2.05
1.5
3407
46.7
2.81
2.0
3029
41.5
3.56
2.5
2651
36.3
4.31
3.0
2273
31.1
5.07
6.0 (stall)
0
0
9.6
```
