/*
 * File:     bsp_cone.h
 * Product:  CS-400 four-row cone seeder, controller board PCB-2231 rev C
 * Document: SRS-0417, CS-400_IO_and_scaling.xlsx
 * Issue:    C, 2026-04-30, P. Hudson
 *
 * Board support functions used by the cone drive module. Implemented in
 * bsp_cone.c (STM32G071, Cortex-M0+, 64 MHz) and tested on the bench.
 * A host build must supply its own versions.
 */
#ifndef BSP_CONE_H
#define BSP_CONE_H

#include <stdbool.h>
#include <stdint.h>

/*
 * Ground wheel encoder, x4 decoded by TIM3. Free-running 16-bit counter:
 * 65535 is followed by 0, and 0 going backward is followed by 65535.
 * Counts up when the planter moves forward. It is never reset.
 */
uint16_t bsp_wheel_count(void);

/*
 * The next three return the logic level at the MCU pin, true = high.
 * No filtering or inversion is applied. Polarity is in the IO list.
 */
bool bsp_trip_level(void);
bool bsp_index_level(void);
bool bsp_drv_fault_level(void);

/*
 * Issue n step pulses, spaced evenly by TIM1 over the 10 ms that follow.
 * n = 0 keeps the motor still. n must not be more than 255. A batch is
 * always finished before the next tick. The direction pin is fixed, so the
 * cone turns only in the seeding direction.
 */
void bsp_step_issue(uint16_t n);

/* Drop any pulses of the current batch that have not gone out yet. */
void bsp_step_abort(void);

/* Stepper driver enable. The cone has holding torque only when enabled. */
void bsp_motor_enable(bool on);

/* Funnel-lift solenoid. Energized = funnel up, seed drops onto the cone. */
void bsp_funnel_solenoid(bool on);

#endif /* BSP_CONE_H */
