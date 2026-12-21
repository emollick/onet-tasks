/* ------------------------------------------------------------------------
 * load_mgr_cal.h   Electrical load manager - calibration, S153 Type I
 * Brightmoor Rescue Body Co.   Electrical & Controls
 *
 * Every number that can change between builds is here, with its unit.
 * Include from load_mgr.c only. Why each number is what it is: see the
 * design sheet, section 3. Bracketed notes give the source.
 *   FR = FR-214 Rev C    LL = LL-S153 Rev F    TR = TR-0418
 *
 * Rev 1.0  2026-07-16  M. Gordon   first issue for S153-0001
 * ------------------------------------------------------------------------ */
#ifndef LOAD_MGR_CAL_H
#define LOAD_MGR_CAL_H

#include "load_mgr.h"

/* ---- time base --------------------------------------------------------- */
#define CAL_DT_S            0.1f        /* s     lm_step period        [FR-01]  */
#define CAL_STEPS(s)        ((uint16_t)((s) * 10.0f + 0.5f)) /* s to 100 ms steps;
                                           keep the 10 in line with CAL_DT_S    */

/* ---- fast idle --------------------------------------------------------- */
#define CAL_FI_RPM          1200u       /* rpm   fixed set point       [FR-05]  */
#define CAL_FI_ARM_S        2.0f        /* s     permissives unbroken  [FR-04]  */
#define CAL_FI_STOP_KPH     0.5f        /* km/h  at or below = stopped          */
#define CAL_FI_WORK_S       5.0f        /* s     fast idle gets this long
                                                 before any hold-off   [FR-03]  */

/* ---- signal conditioning ----------------------------------------------- */
#define CAL_FILT_TAU_S      1.0f        /* s     low-pass on V and I            */

/* ---- battery current worked out from voltage (current sensor lost) ----- */
#define CAL_EST_OCV_V       12.90f      /* V     rest voltage assumed           */
#define CAL_EST_R_OHM       0.0037f     /* ohm   60 s battery + cable  [TR 2]   */
#define CAL_EST_CHG_A       8.0f        /* A     charge credited when the stud
                                                 is at CAL_V_REG_OK_V or above  */

/* ---- hold-off, engine running ------------------------------------------ */
#define CAL_I_SHORT_A       5.0f        /* A     discharge that counts as a
                                                 shortage, also critical [FR-12]*/
#define CAL_RPM_UP          1125u       /* rpm   engine is at fast idle speed   */
#define CAL_T_SHORT_S       10.0f       /* s     shortage at that speed, per
                                                 step                           */
#define CAL_AH_SHED         3.0f        /* Ah    net discharge since start      */
#define CAL_I_DRAIN_A       1.0f        /* A     still discharging, Ah rule     */
#define CAL_V_HARD_V        12.20f      /* V     low-voltage rule               */
#define CAL_I_HARD_A        130.0f      /* A     used for it if stud V is lost  */
#define CAL_T_HARD_S        2.0f        /* s     low-voltage rule, confirm      */
#define CAL_GAP_HARD_S      2.0f        /* s     between steps, low voltage     */
#define CAL_GAP_STEP_S      4.0f        /* s     between steps, all other rules */
#define CAL_T_START_S       10.0f       /* s     no hold-off after start [FR-10]*/

/* ---- bringing loads back ----------------------------------------------- */
#define CAL_T_AGAIN_S       600.0f      /* s     one hold-off per this [FR-08]  */
#define CAL_RPM_ROOM_MAX    1200u       /* rpm   room is never worked out at
                                                 more than this                 */
#define CAL_RPM_CURB        650u        /* rpm   curb idle             [TR 1]   */
#define CAL_ROOM_MARGIN_A   10.0f       /* A     left over after the load is on */
#define CAL_V_REG_OK_V      13.80f      /* V     alternator is in regulation    */
#define CAL_I_CHG_OK_A      1.0f        /* A     used for it if stud V is lost  */
#define CAL_AH_BACK         1.0f        /* Ah    battery recovered to this      */
#define CAL_T_ROOM_S        10.0f       /* s     all of it true this long       */
#define CAL_I_RECH_A        16.0f       /* A     most the battery takes back
                                                 while moving          [TR 2]   */
#define CAL_TAU_SLOW_S      300.0f      /* s     averaging time for the share of
                                                 time spent at curb idle        */

/* ---- engine off, key on ------------------------------------------------ */
#define CAL_T_OFF_S         300.0f      /* s     engine off            [FR-11]  */
#define CAL_V_OFF_V         12.00f      /* V     low battery           [FR-11]  */
#define CAL_T_V_OFF_S       10.0f       /* s                           [FR-11]  */
#define CAL_V_BUZZ_V        11.80f      /* V     buzzer                [FR-11]  */
#define CAL_T_BUZZ_S        10.0f       /* s                           [FR-11]  */

/* ---- critical ----------------------------------------------------------- */
#define CAL_T_CRIT_S        30.0f       /* s                           [FR-12]  */

/* ---- alternator, 93 C inlet, read at the stud               [TR 1] ----- */
#define CAL_PULLEY          3.00f       /* -     alternator rpm / crank rpm     */
#define CAL_ALT_N           10u
#define CAL_ALT_RPM   { 1500.0f, 1800.0f, 2000.0f, 2500.0f, 3000.0f, \
                        3500.0f, 4000.0f, 5000.0f, 6000.0f, 7000.0f } /* rpm, shaft */
#define CAL_ALT_A     {   88.0f,  148.0f,  178.0f,  226.0f,  255.0f, \
                         277.0f,  299.0f,  317.0f,  327.0f,  330.0f } /* A          */

/* ---- loads, measured amps                               [LL Rev F] ----- */
#define CAL_BASE_A          57.0f       /* A     chassis base, engine running   */
#define CAL_LOAD_A { \
    31.5f,  8.5f, 12.0f,  4.2f,   /* CH01-04  A                              */ \
     8.8f,  1.4f, 17.5f, 11.0f,   /* CH05-08  A                              */ \
     5.6f,  5.5f, 23.0f,  6.0f,   /* CH09-12  A                              */ \
    46.0f,  8.0f,  0.0f, 11.5f,   /* CH13 inverter, 14 rear load, 15 spare, 16 */ \
    11.5f,  6.5f,  9.0f, 34.0f,   /* CH17-20                                 */ \
     7.5f,  3.0f,  0.0f,  0.0f }  /* CH21, CH22, 23-24 spare                 */

/* Hold-off list, first to go at the top. Class A and spare channels are not
 * in it, so they always follow the crew switch.   { channel, min off s }     */
#define CAL_SHED_N          9u
#define CAL_SHED_LIST { \
    { 21u, CAL_STEPS( 10.0f) },   /* C  convenience outlets, USB             */ \
    { 13u, CAL_STEPS( 30.0f) },   /* C  inverter                             */ \
    { 22u, CAL_STEPS( 10.0f) },   /* C  step and ground lights               */ \
    { 18u, CAL_STEPS( 10.0f) },   /* C  dome lights, high                    */ \
    { 14u, CAL_STEPS( 10.0f) },   /* C  rear load lights                     */ \
    { 19u, CAL_STEPS( 10.0f) },   /* B  warning lights, secondary            */ \
    { 17u, CAL_STEPS( 10.0f) },   /* B  scene lights, right                  */ \
    { 16u, CAL_STEPS( 10.0f) },   /* B  scene lights, left                   */ \
    { 20u, CAL_STEPS(180.0f) } }  /* B  patient A/C                          */
#define CAL_DOOR_CH         14u         /* kept on while a rear door is open
                                                                       [FR-15]  */
#endif
