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
