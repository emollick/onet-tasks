/* ------------------------------------------------------------------------
 * load_mgr_cal.h   Electrical load manager - calibration, S153
 * Brightmoor Rescue Body Co.   Electrical & Controls
 *
 * Every number that can change between builds is here, with its unit.
 * The reason for each value is in the S153 load manager design sheet.
 *   [LL]  LL-S153 Rev F, measured amps
 *   [TR]  TR-0418 charging system test
 *   [FR]  fixed by FR-214 Rev C, do not change without a spec change
 *
 * Rev 1.0  2026-07-16  M. Gordon   first issue for S153
 * ------------------------------------------------------------------------ */
#ifndef LOAD_MGR_CAL_H
#define LOAD_MGR_CAL_H

/* --- timing base ------------------------------------------------------- */
#define LM_CAL_DT_S             0.1f    /* s, lm_step period           [FR] */

/* --- fast idle --------------------------------------------------------- */
#define LM_CAL_FI_RPM           1200u   /* rpm, set point        [LL] [TR] */
#define LM_CAL_FI_QUALIFY_S     2.0f    /* s, permissives unbroken     [FR] */
#define LM_CAL_FI_SETTLE_S      6.0f    /* s, request to "has worked"  [TR] */
#define LM_CAL_KPH_STOPPED      0.5f    /* km/h, below this is stopped      */

/* --- signal conditioning ----------------------------------------------- */
#define LM_CAL_FILT_TAU_S       0.3f    /* s, filter on V and I        [TR] */
#define LM_CAL_V_PLAUS_MIN      5.0f    /* V, below this treat as lost      */
#define LM_CAL_V_PLAUS_MAX      20.0f   /* V, above this treat as lost      */
#define LM_CAL_I_PLAUS_ABS      1500.0f /* A, beyond this treat as lost     */

/* --- hold-off, engine running ------------------------------------------ */
#define LM_CAL_Q_SHED_AH        1.0f    /* Ah out of battery, lasting shortfall */
#define LM_CAL_LASTING_S        75.0f   /* s, shortfall is lasting, no fast idle */
#define LM_CAL_Q_FLOOR_AH       3.5f    /* Ah out of battery, hold off regardless */
#define LM_CAL_I_DISCH_A        0.5f    /* A, more than this is discharging */
#define LM_CAL_V_SHED           12.20f  /* V, low voltage hold-off          */
#define LM_CAL_V_SHED_S         2.0f    /* s, low voltage persistence       */
#define LM_CAL_STEP_S           2.0f    /* s, between hold-offs             */
#define LM_CAL_STEP_VLOW_S      1.0f    /* s, the same, voltage low         */
#define LM_CAL_START_BLANK_S    10.0f   /* s, no hold-off after start  [FR] */

/* --- return ------------------------------------------------------------ */
#define LM_CAL_REHOLD_S         600.0f  /* s, off time and re-hold guard [FR] */
#define LM_CAL_REHOLD_MAX_MULT  4u      /* x, limit of the doubling         */
#define LM_CAL_ROOM_MARGIN_A    5.0f    /* A, spare after the load is back  */
#define LM_CAL_ROOM_S           5.0f    /* s, room must last this long      */
#define LM_CAL_Q_BACK_FI_AH     0.5f    /* Ah, or less, to return at FI     */
#define LM_CAL_Q_BACK_ROAD_AH   2.5f    /* Ah, limit after one more stop     */
#define LM_CAL_STOP_S           60.0f   /* s, design traffic stop      [FR] */
#define LM_CAL_CURB_RPM         650.0f  /* rpm, curb idle              [TR] */

/* --- critical ---------------------------------------------------------- */
#define LM_CAL_CRIT_A           5.0f    /* A, discharge                [FR] */
#define LM_CAL_CRIT_S           30.0f   /* s, to set                   [FR] */
#define LM_CAL_CRIT_CLEAR_S     5.0f    /* s, below 5 A to clear            */

/* --- engine off, key on ------------------------------------------------ */
#define LM_CAL_OFF_TIME_S       300.0f  /* s, engine off               [FR] */
#define LM_CAL_OFF_V_SHED       12.0f   /* V                           [FR] */
#define LM_CAL_OFF_V_SHED_S     10.0f   /* s                           [FR] */
#define LM_CAL_OFF_V_BUZZ       11.8f   /* V                           [FR] */
#define LM_CAL_OFF_V_BUZZ_S     10.0f   /* s                           [FR] */

/* --- battery, two group 31 AGM ----------------------------------------- */
#define LM_CAL_V_DISCH          12.95f  /* V, below: discharging       [TR] */
#define LM_CAL_V_CHARGED        13.80f  /* V, above: regulator holding [TR] */
#define LM_CAL_I_CREDIT_A       8.0f    /* A, charge assumed, I lost   [TR] */
#define LM_CAL_V_REST           12.82f  /* V, at rest, 97 % charge     [TR] */
#define LM_CAL_R_SLOW_OHM       0.0044f /* ohm, 180 s value            [TR] */
#define LM_CAL_V_REST_LOW       12.64f  /* V, at rest, 80 % charge     [TR] */
#define LM_CAL_V_REST_FULL      12.85f  /* V, at rest, 100 % charge    [TR] */
#define LM_CAL_V_PER_AH         0.0052f /* V/Ah, rest V against charge [TR] */
#define LM_CAL_LEARN_A          20.0f   /* A, discharge needed to learn rest V */
#define LM_CAL_LEARN_TAU_S      10.0f   /* s, learning filter               */
#define LM_CAL_R_STOP_OHM       0.0037f /* ohm, 60 s value             [TR] */
#define LM_CAL_R_FAST_OHM       0.0026f /* ohm, 1 s value              [TR] */
#define LM_CAL_R_POL_OHM        0.0017f /* ohm, slow part              [TR] */
#define LM_CAL_TAU_POL_S        60.0f   /* s, slow part                [TR] */

/* --- alternator at the stud, 93 C air inlet ---------------------------- */
#define LM_CAL_PULLEY           3.00f   /* alternator rev per crank rev [TR] */
#define LM_CAL_ALT_PTS          11u
/* First point: output taken as nothing at 1200; not mapped below 1500.     */
#define LM_CAL_ALT_RPM  { 1200.0f, 1500.0f, 1800.0f, 2000.0f, 2500.0f, \
                          3000.0f, 3500.0f, 4000.0f, 5000.0f, 6000.0f, 7000.0f }
#define LM_CAL_ALT_A    {    0.0f,   88.0f,  148.0f,  178.0f,  226.0f, \
                           255.0f,  277.0f,  299.0f,  317.0f,  327.0f,  330.0f }

/* --- loads, A measured at 13.8 V --------------------------------------- */
#define LM_CAL_BASE_RUN_A       57.0f   /* A, chassis base, engine running  */
#define LM_CAL_CH_A { \
    31.5f,  8.5f, 12.0f,  4.2f,  8.8f,  1.4f, 17.5f, 11.0f, /* CH01-CH08 */ \
     5.6f,  5.5f, 23.0f,  6.0f, 46.0f,  8.0f,  0.0f, 11.5f, /* CH09-CH16 */ \
    11.5f,  6.5f,  9.0f, 34.0f,  7.5f,  3.0f,  0.0f,  0.0f  /* CH17-CH24 */ }

/* --- hold-off list, first off at the top. { channel, minimum off s } ---- */
/* A channel that is not in this list is never held off.                    */
#define LM_CAL_N_SHED           9u
#define LM_CAL_SHED_LIST { \
    { 21u,  10.0f },    /* C  convenience outlets, USB        */ \
    { 13u,  30.0f },    /* C  inverter                        */ \
    { 22u,  10.0f },    /* C  step and ground lights          */ \
    { 18u,  10.0f },    /* C  dome lights, high               */ \
    { 14u,  10.0f },    /* C  rear load lights, see FR-214-15 */ \
    { 19u,  10.0f },    /* B  warning lights, secondary       */ \
    { 17u,  10.0f },    /* B  scene lights, right             */ \
    { 16u,  10.0f },    /* B  scene lights, left              */ \
    { 20u, 180.0f } }   /* B  patient A/C clutch and fans     */
#define LM_CAL_DOOR_CH          14u     /* stays on with a rear door open   */

#endif
