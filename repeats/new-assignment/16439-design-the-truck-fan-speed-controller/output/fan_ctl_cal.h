/*----------------------------------------------------------------------------
 * fan_ctl_cal.h   Calibration for fan_ctl.c, CF650 / Norvane EFD-660
 *
 * Every table, gain, limit and time used by fan_ctl.c is here.
 * Included by fan_ctl.c only.
 *
 * Sources
 *   [117]   VC-CF650-117 rev B, targets and behavior
 *   [IS]    Norvane IS-2207 rev 4, EFD-660 interface sheet
 *   [R3]    CF650 fan speed request curves r3, incl. Rules tab
 *   [STAND] EFD660_stand_tests.xlsx and EFD660_step_runs.csv, June 2026
 *   [WB]    CF650_fan_control_design.xlsx, where the derivations are
 *--------------------------------------------------------------------------*/
#ifndef FAN_CTL_CAL_H
#define FAN_CTL_CAL_H

#include <stdint.h>
#include "fan_ctl.h"

/* seconds to whole task periods */
#define CAL_TICKS(s)              ((uint16_t)(((s) / FAN_CTL_DT_S) + 0.5f))

/*---- Installation ---------------------------------------------------------*/
#define CAL_PULLEY_RATIO          (1.15f)     /* fan input rpm / engine rpm [117] */

/*---- Engine state and purge [117] sec 4, [IS] sec 3 -----------------------*/
#define CAL_ENG_OFF_RPM           (300.0f)    /* below: Off                       */
#define CAL_ENG_RUN_RPM           (500.0f)    /* passed after Off: purge          */
#define CAL_T_PURGE               CAL_TICKS(45.0f)   /* counted from purge start  */
#define CAL_PURGE_END_COOLANT_C   (100.0f)    /* at or above: end purge early     */
#define CAL_PURGE_END_IMT_C       (75.0f)

/*---- Signal loss [117] sec 4 ----------------------------------------------*/
#define CAL_T_LOST                CAL_TICKS(2.0f)    /* ok false this long: lost  */
#define CAL_T_BACK                CAL_TICKS(5.0f)    /* ok true this long: back   */
#define CAL_SUB_IMT_RPM           (1900.0f)   /* substitute requests              */
#define CAL_SUB_TRANS_RPM         (1600.0f)
#define CAL_SUB_AC_RPM            (1200.0f)   /* only while compressor is on      */

/* Held value before a signal has ever been good. All are below the first
 * curve point, so they ask for no fan. They last CAL_T_LOST at most.         */
#define CAL_INIT_TEMP_C           (20.0f)
#define CAL_INIT_AC_KPA           (0.0f)

/*---- Duty, percent on-time. More duty = slower fan [IS] sec 1 -------------*/
#define CAL_DUTY_OFF              (0.0f)      /* engine stopped only              */
#define CAL_DUTY_MIN              (5.0f)      /* below this the card reads open   */
#define CAL_DUTY_PURGE            (95.0f)
#define CAL_DUTY_FAILSAFE         (5.0f)
#define CAL_DUTY_ENGAGED          (10.0f)     /* 12 % and below: fully engaged    */
#define CAL_DUTY_RELEASED         (90.0f)     /* 90 % and above: fully released   */
#define CAL_DUTY_RATE             (20.0f)     /* percent per second, max          */

/*---- Set-point [117] sec 2 ------------------------------------------------*/
#define CAL_SP_UP_RPM_S           (200.0f)
#define CAL_SP_DOWN_RPM_S         (100.0f)
#define CAL_SP_END_BAND_RPM       (30.0f)     /* this close to a reach limit that
                                               * is also the target: hold the end
                                               * duty instead of looping          */

/*---- Slip heat [IS] sec 4, [117] sec 3 ------------------------------------*/
#define CAL_SLIP_LIMIT_KW         (3.0f)      /* continuous                       */
#define CAL_SLIP_C_KW_RPM3        (1.013e-9f)
#define CAL_SLIP_TOP_MARGIN_RPM   (20.0f)     /* sit this far above the top edge,
                                               * so loop ripple and input speed
                                               * drift stay under the limit      */
#define CAL_SLIP_RELEASE_RPM      (100.0f)    /* come down when request is this
                                               * far below the bottom edge        */

/*---- Request curves [R3] ---------------------------------------------------
 * Straight line between points, end values held. 0 = no request.             */
#define CAL_HYST_TEMP_C           (2.0f)      /* falling curve sits this much lower */
#define CAL_HYST_AC_KPA           (100.0f)

#define CAL_N_COOLANT             (6u)
static const float CAL_COOLANT_C[CAL_N_COOLANT]   =
    {   92.0f,   94.0f,   97.0f,  100.0f,  103.0f,  106.0f };
static const float CAL_COOLANT_RPM[CAL_N_COOLANT] =
    {    0.0f,  600.0f, 1100.0f, 1700.0f, 2200.0f, 2650.0f };

#define CAL_N_IMT                 (5u)
static const float CAL_IMT_C[CAL_N_IMT]           =
    {   60.0f,   64.0f,   70.0f,   76.0f,   82.0f };
static const float CAL_IMT_RPM[CAL_N_IMT]         =
    {    0.0f,  600.0f, 1200.0f, 1900.0f, 2500.0f };

#define CAL_N_TRANS               (4u)
static const float CAL_TRANS_C[CAL_N_TRANS]       =
    {  108.0f,  112.0f,  118.0f,  124.0f };
static const float CAL_TRANS_RPM[CAL_N_TRANS]     =
    {    0.0f,  800.0f, 1600.0f, 2300.0f };

#define CAL_N_AC                  (4u)
static const float CAL_AC_KPA[CAL_N_AC]           =
    { 1450.0f, 1700.0f, 2000.0f, 2300.0f };
static const float CAL_AC_RPM[CAL_N_AC]           =
    {    0.0f,  600.0f, 1200.0f, 1600.0f };

/*---- Engine brake assist [R3] Rules ---------------------------------------*/
#define CAL_RET_ON_PCT            (60.0f)     /* at or above for CAL_T_RET_ON     */
#define CAL_RET_OFF_PCT           (40.0f)     /* below for CAL_T_RET_OFF          */
#define CAL_T_RET_ON              CAL_TICKS(2.0f)
#define CAL_T_RET_OFF             CAL_TICKS(5.0f)

/*---- Drive steady map and loop gains ---------------------------------------
 * Both are scheduled on FAN INPUT speed = CAL_PULLEY_RATIO x engine rpm.
 * Last column (3220 rpm) is extrapolated: the stand stops at 2900.           */
#define CAL_N_NIN                 (6u)
static const float CAL_NIN_RPM[CAL_N_NIN] =
    {  800.0f, 1400.0f, 1900.0f, 2400.0f, 2900.0f, 3220.0f };

/* Steady fan speed, rpm [STAND]. First row is the fully engaged drive (the
 * lower of the 5 and 10 % readings), last row the fully released drive (the
 * higher of the 90 and 95 % readings), so both ends are truly reachable.     */
#define CAL_N_DUTY                (17u)
static const float CAL_MAP_DUTY[CAL_N_DUTY] =
    { 10.0f, 15.0f, 20.0f, 25.0f, 30.0f, 35.0f, 40.0f, 45.0f, 50.0f,
      55.0f, 60.0f, 65.0f, 70.0f, 75.0f, 80.0f, 85.0f, 90.0f };
static const float CAL_MAP_FAN_RPM[CAL_N_DUTY][CAL_N_NIN] =
{
    {  765.0f, 1329.0f, 1784.0f, 2221.0f, 2638.0f, 2905.0f },   /* 10 % */
    {  754.0f, 1309.0f, 1755.0f, 2184.0f, 2597.0f, 2861.0f },   /* 15 % */
    {  730.0f, 1263.0f, 1696.0f, 2107.0f, 2505.0f, 2760.0f },   /* 20 % */
    {  702.0f, 1209.0f, 1621.0f, 2014.0f, 2389.0f, 2629.0f },   /* 25 % */
    {  670.0f, 1147.0f, 1535.0f, 1908.0f, 2264.0f, 2492.0f },   /* 30 % */
    {  631.0f, 1081.0f, 1441.0f, 1785.0f, 2123.0f, 2339.0f },   /* 35 % */
    {  597.0f, 1009.0f, 1341.0f, 1659.0f, 1972.0f, 2172.0f },   /* 40 % */
    {  553.0f,  928.0f, 1235.0f, 1525.0f, 1814.0f, 1999.0f },   /* 45 % */
    {  510.0f,  853.0f, 1123.0f, 1388.0f, 1646.0f, 1811.0f },   /* 50 % */
    {  467.0f,  773.0f, 1014.0f, 1250.0f, 1482.0f, 1630.0f },   /* 55 % */
    {  428.0f,  694.0f,  904.0f, 1116.0f, 1321.0f, 1452.0f },   /* 60 % */
    {  391.0f,  620.0f,  806.0f,  979.0f, 1170.0f, 1292.0f },   /* 65 % */
    {  350.0f,  545.0f,  707.0f,  864.0f, 1017.0f, 1115.0f },   /* 70 % */
    {  318.0f,  482.0f,  616.0f,  748.0f,  885.0f,  973.0f },   /* 75 % */
    {  286.0f,  426.0f,  540.0f,  652.0f,  767.0f,  841.0f },   /* 80 % */
    {  262.0f,  375.0f,  473.0f,  563.0f,  667.0f,  734.0f },   /* 85 % */
    {  241.0f,  343.0f,  421.0f,  503.0f,  591.0f,  648.0f }    /* 90 % */
};

/* Filter on measured fan speed, s. Counted in the margins.                   */
#define CAL_T_FAN_FILT_S          (0.3f)

/* PI gains, magnitudes. The drive is reverse acting; fan_ctl.c applies the
 * sign. Derivation and margins: [WB] Gains and margins.                      */
static const float CAL_KP[CAL_N_NIN] =            /* % duty per rpm           */
    {  0.2971f,  0.1292f,  0.0861f,  0.0645f,  0.0505f,  0.0438f };
static const float CAL_KI[CAL_N_NIN] =            /* % duty per rpm and s     */
    { 0.02410f, 0.01522f, 0.01278f, 0.01169f, 0.01057f, 0.00995f };

#endif /* FAN_CTL_CAL_H */
