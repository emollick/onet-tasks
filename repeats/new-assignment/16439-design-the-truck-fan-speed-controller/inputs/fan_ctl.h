/*----------------------------------------------------------------------------
 * fan_ctl.h   Fan speed control, electronic viscous fan drive
 * Kellar Truck & Bus, Vehicle Controls         Module FCTL, chassis ECU (CEC2)
 *
 * 2026-05-19  L. King   first issue for CF650 / EFD-660
 * 2026-06-02  L. King   split ac_comp_on out of the A/C pressure signal,
 *                       added FAN_SRC_DEFAULT
 *
 * Interface is frozen for the CF650 B-sample build. The scheduler and the
 * dash already use these names, so please leave this file as it is.
 *
 * Build:  C99, -Wall -Wextra clean, single precision (no double), <math.h>,
 *         <stdbool.h> and <stdint.h> only, no heap, no OS calls.
 * Timing: FanCtl_Init() once at power-up, FanCtl_Step() every 100 ms.
 * Tables, gains, limits and times go in fan_ctl_cal.h as named constants,
 * not as numbers in fan_ctl.c.
 *--------------------------------------------------------------------------*/
#ifndef FAN_CTL_H
#define FAN_CTL_H

#include <stdbool.h>
#include <stdint.h>

#define FAN_CTL_DT_S   (0.1f)      /* task period, s */

/* Scaling, range checks and message timeouts are done in base software.
 * xxx_ok goes false in the same task that a signal is out of range or late;
 * the value itself is then not defined. */
typedef struct
{
    float eng_rpm;       bool eng_rpm_ok;      /* EEC1   SPN 190, rpm        */
    float coolant_C;     bool coolant_ok;      /* ET1    SPN 110, degC, 1 degC per count */
    float imt_C;         bool imt_ok;          /* IC1    SPN 105, degC, 1 degC per count */
    float trans_oil_C;   bool trans_oil_ok;    /* TRF1   SPN 177, degC       */
    float ac_head_kPa;   bool ac_head_ok;      /* hardwired AI-07, kPa gauge */
    bool  ac_comp_on;                          /* compressor clutch command  */
    float retarder_pct;  bool retarder_ok;     /* ERC1   SPN 520, made positive: 0..100 % of retarding torque */
    float fan_rpm;       bool fan_rpm_ok;      /* EFD-660 Hall sensor, rpm   */
} FanCtl_In_t;

typedef enum
{
    FAN_MODE_OFF = 0,        /* engine not running, coil off                  */
    FAN_MODE_PURGE,          /* pump-out after start                          */
    FAN_MODE_CLOSED_LOOP,    /* speed feedback                                */
    FAN_MODE_OPEN_LOOP,      /* no speed feedback, duty from steady map       */
    FAN_MODE_FAILSAFE        /* drive held fully engaged                      */
} FanCtl_Mode_t;

typedef enum
{
    FAN_SRC_NONE = 0,
    FAN_SRC_COOLANT,
    FAN_SRC_IMT,
    FAN_SRC_TRANS_OIL,
    FAN_SRC_AC,
    FAN_SRC_RETARDER,
    FAN_SRC_DEFAULT          /* a substitute request is winning               */
} FanCtl_Source_t;

typedef struct
{
    float           duty_pct;      /* to PWM driver, 0..100 % on-time         */
    float           fan_req_rpm;   /* winning request before any limiting     */
    float           fan_sp_rpm;    /* set-point used by the speed loop        */
    FanCtl_Source_t source;        /* which request is winning                */
    FanCtl_Mode_t   mode;
} FanCtl_Out_t;

void FanCtl_Init(void);
void FanCtl_Step(const FanCtl_In_t *in, FanCtl_Out_t *out);

#endif /* FAN_CTL_H */
