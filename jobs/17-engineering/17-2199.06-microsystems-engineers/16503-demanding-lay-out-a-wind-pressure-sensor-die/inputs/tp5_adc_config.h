/* tp5_adc_config.h
 * TP5 tap logger, sensor front end. Firmware v3.4
 * J. Rodriguez   2026-01-15
 * Board: TP5-PCB-203 rev F
 */
#ifndef TP5_ADC_CONFIG_H
#define TP5_ADC_CONFIG_H

#define ADC_GAIN              64
#define ADC_RATE_SPS          400
#define ADC_REF_MV            3300      /* AVDD, ratiometric */

/* Bridge excitation, through U5A / U5B.
 *   phase A: CHOP low,  EXC_A = AVDD, EXC_B = AGND
 *   phase B: CHOP high, EXC_A = AGND, EXC_B = AVDD
 * One pressure reading = (phase A - phase B) / 2.
 * Removes thermocouple offsets in the wires and PGA drift.
 */
#define EXC_CHOP_ENABLE       1
#define EXC_CHOP_HZ           50
#define EXC_SETTLE_US         900       /* after each CHOP edge */

/* Sign is fixed in the record format. Do not invert here. v1 to v3 loggers share it. */
#define PRESS_SIGN            (+1)      /* counts = AIN0 - AIN1 in phase A */

/* Temperature element, pins 6 and 7 */
#define TEMP_IDAC_UA          50
#define TEMP_R25_OHM          10000
#define TEMP_RATE_DIV         200       /* one reading every 200 pressure readings */

#define AVDD_T_PRESENT        1         /* rev E and later, unused on TP4 */

#endif
