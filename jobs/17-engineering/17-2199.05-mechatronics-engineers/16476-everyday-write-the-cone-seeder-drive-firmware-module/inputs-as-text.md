# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CS-400\_IO\_and\_scaling.xlsx

[Open the file](inputs/CS-400_IO_and_scaling.xlsx) · Excel workbook, 12 KB

**Sheet: IO list**

| CS-400 controller PCB-2231 rev C, IO list |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| R. Cooper, 2026-04-30, schematic 2231-C sheet 3 to 5 |   |   |   |   |   |   |   |
| Connector | MCU pin | Net | Dir | Signal | Electrical | Active state at MCU pin | Notes |
| J2-1 | PA6 | ENC\_A | In | Ground wheel encoder A | 5 V push-pull, divided | Quadrature | 600 PPR, TIM3 CH1 |
| J2-2 | PA7 | ENC\_B | In | Ground wheel encoder B | 5 V push-pull, divided | Quadrature | TIM3 CH2. Swapped on rev B boards, corrected on rev C |
| J3-1 | PB4 | TRIP\_N | In | Plot trip, operator thumb switch | NO contact to ground, 10k pull-up, 1 ms RC | Low = pressed | Contact bounce up to 15 ms seen on the bench |
| J3-3 | PB5 | INDEX | In | Cone home flag, Hall sensor | Push-pull 3.3 V | High = flag present | Flag 9° wide (400 steps) |
| J3-5 | PB6 | FUNNEL\_LS | In | Funnel raised limit switch | NO contact to ground, pull-up | Low = raised | Not fitted on CS-400. Reserved for CS-600 |
| J3-7 | PB7 | SEAT\_SW | In | Seat switch | NC contact, pull-up | High = operator off seat | Application firmware |
| J4-1 | PA8 | STEP | Out | Stepper step pulse | 3.3 V to driver | Rising edge = one step | TIM1 CH1, driven by the BSP only |
| J4-2 | PB0 | DIR | Out | Stepper direction | 3.3 V to driver | High = seeding direction | Set once by the BSP |
| J4-3 | PB1 | DRV\_EN | Out | Stepper driver enable | 3.3 V to driver | High = enabled | Driver needs 20 ms from enable to first step |
| J4-4 | PB2 | DRV\_FAULT\_N | In | Stepper driver fault | Open drain, 10k pull-up | Low = fault | Overcurrent, overtemperature, undervoltage. Valid whenever the board is powered |
| J5-1 | PC6 | FUNNEL\_SOL | Out | Funnel-lift solenoid | Low-side FET, 12 V 3 A | High = energized | Held for 250 ms per plot. Coil rated 25% duty |
| J5-3 | PC7 | HORN | Out | Operator horn | Low-side FET | High = on | Application firmware |
| J6-1 | PA11 | CAN\_RX | In | Console CAN | Transceiver U7 | - | 250 kbit/s, application firmware |
| J6-2 | PA12 | CAN\_TX | Out | Console CAN | Transceiver U7 | - | 250 kbit/s, application firmware |
| - | PA0 | VBAT\_SNS | In | Battery voltage | 11:1 divider | Analog | Application firmware |

**Sheet: Scaling**

| Mechanical scaling |   |   |   |
|---|---|---|---|
| Cone | Value | Unit | Source |
| Motor full steps | 200 | steps/rev | NEMA 23, 1.8° |
| Driver microstepping | 8 |   | DIP switches set at assembly, drawing 4410-22 |
| Belt reduction, motor to cone | 10 | :1 | Two-stage timing belt, 20T to 50T and 18T to 72T |
| Steps per cone revolution | 16000 | steps |   |
| Home flag width | 9 | degrees | Drawing 4410-31 |
| Home flag width | 400 | steps |   |
| Maximum step rate | 12000 | steps/s | 450 rpm at the motor, torque margin 1.6 |
| Maximum acceleration | 60000 | steps/s² | Bench test 2026-04-09 |
| Ground wheel | Value | Unit | Source |
| Encoder | 600 | PPR |   |
| Counts per wheel revolution, x4 | 2400 | counts |   |
| Rolling circumference, nominal | 1.87 | m | At 22 psi, loaded |
| Nominal calibration | 128342 | counts/100 m | For reference only |
| Calibration of SN 003, 2026-04-29 | Value | Unit | Source |
| Run 1 | 128310 | counts/100 m | M. Weaver, taped 100 m, test strip 3 |
| Run 2 | 128371 | counts/100 m |   |
| Run 3 | 128345 | counts/100 m |   |
| Mean, used as counts\_per\_100m | 128342 | counts/100 m | Set in the field log configuration |

**Sheet: Parameters**

| Configuration parameters (cone\_cfg\_t) |   |   |   |   |   |
|---|---|---|---|---|---|
| Field | Unit | Minimum | Maximum | Default | Notes |
| counts\_per\_100m | counts | 100000 | 160000 | 128342 | Set by the operator with a 100 m calibration run. Limits are inclusive |
| plot\_length\_mm | mm | 1500 | 15000 | 5000 | Limits are inclusive |
| start\_offset\_mm | mm | 0 | 1000 | 300 | Flag to furrow opener distance. Also gives the seed time to settle on the cone. Limits are inclusive |
| Ground speed at which the maximum step rate is reached |   |   |   |   |   |
| Plot length, mm | m/s | mph |   |   |   |
| 1500 | 1.125 | 2.5166 |   |   |   |
| 2000 | 1.5 | 3.3554 |   |   |   |
| 3000 | 2.25 | 5.0331 |   |   |   |
| 5000 | 3.75 | 8.3885 |   |   |   |
| 8000 | 6 | 13.4216 |   |   |   |
| 15000 | 11.25 | 25.1656 |   |   |   |

## Makefile

[Open the file](inputs/Makefile) · file, 1 KB

```
# Host build of the CS-400 cone drive unit tests (SWP-012 section 5)
# Keep all files in one folder.
#   make test   builds, runs, and writes test_results.txt

CC      ?= gcc
CFLAGS  := -std=c99 -Wall -Wextra -Wconversion -pedantic -Werror -O1

.PHONY: test clean

test: test_cone_drive
	@./test_cone_drive > test_results.txt; r=$$?; cat test_results.txt; exit $$r

test_cone_drive: cone_drive.c test_cone_drive.c cone_drive.h bsp_cone.h nv_test.h
	$(CC) $(CFLAGS) -o $@ cone_drive.c test_cone_drive.c

clean:
	rm -f test_cone_drive test_results.txt
```

## SRS-0417\_cone\_drive\_module.docx

[Open the file](inputs/SRS-0417_cone_drive_module.docx) · Word document, 149 KB

| **Document** | **Product**                                            | **Issue**     | **Author**  | **Reviewed**                     |
|--------------|--------------------------------------------------------|---------------|-------------|----------------------------------|
| SRS-0417     | CS-400 four-row cone seeder, controller PCB-2231 rev C | B, 2026-05-07 | C. Gonzalez | P. Hudson, R. Cooper, 2026-05-08 |

| **Issue** | **Date**   | **Change**                                                                                                                                  |
|-----------|------------|---------------------------------------------------------------------------------------------------------------------------------------------|
| A         | 2026-04-16 | First issue                                                                                                                                 |
| B         | 2026-05-07 | Missed-trip counter and lag fault added after field day of 2026-04-29. Homing now stops on the center of the flag. Interface header agreed. |

#### 1 Purpose

The CS-400 plants small research plots. The seed for one plot is dropped from a funnel onto a cone, and the cone makes exactly one revolution while the planter covers the length of the plot. On earlier models a ground wheel turned the cone through a change gearbox. On the CS-400 a stepper motor turns it, and the cone drive module gears the motor electronically to the ground wheel encoder.

This document covers the module cone_drive.c. The operator console, the application task and the board support package are outside it. Signal polarity, scaling and parameter ranges are in CS-400_IO_and_scaling.xlsx. One cone revolution is 16,000 steps. All step figures below are in the same microsteps.

#### 2 States

(picture)

*Figure 1. States and transitions.*

| **State** | **Motor** | **Meaning**                                                                     |
|-----------|-----------|---------------------------------------------------------------------------------|
| IDLE      | Off       | At rest, cone position not known. State after power-up.                         |
| HOMING    | On        | Cone turning slowly to find the home flag. Also clears leftover seed.           |
| READY     | On        | Cone held on the home flag, waiting for a trip.                                 |
| RUN       | On        | Plot in progress, from the accepted trip until the revolution has been checked. |
| STOPPING  | On        | Controlled stop after an operator command.                                      |
| FAULT     | Off       | Fault latched until cleared.                                                    |

#### 3 Requirements

**General**

| **ID** | **Requirement**                                                                                                                                                                                                                                                                               |
|--------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| CD-01  | All work is done in cone_drive_tick(), called every 10 ms. Each tick shall call bsp_step_issue() exactly once, in every state, with 0 when the cone is at rest. The one exception is the tick that raises a fault, which calls bsp_step_abort() instead.                                      |
| CD-02  | cone_drive_init() shall switch the motor and solenoid off, enter IDLE, and clear the fault and all counters. If the configuration is missing or out of range it shall return CONE_ERR_PARAM, and cone_drive_home() shall return CONE_ERR_PARAM until a valid configuration has been accepted. |
| CD-03  | cone_drive_configure() shall be accepted in IDLE and READY only and shall otherwise return CONE_ERR_STATE. Values outside the ranges in the Parameters sheet shall return CONE_ERR_PARAM and leave the existing configuration in force.                                                       |

**Motion**

| **ID** | **Requirement**                                                                                                                                                                                                                                                                                                 |
|--------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| CD-10  | The number of steps issued shall not change by more than 6 from one tick to the next, up or down, and shall not exceed 120 in any tick (12,000 steps/s, 60,000 steps/s²). This applies to every motion, including the end of a plot and the stop on the home flag. Only a fault may stop the cone more sharply. |
| CD-11  | The motor shall be enabled in HOMING, READY, RUN and STOPPING and off in IDLE and FAULT. The first step shall be issued no sooner than 20 ms after the motor is enabled.                                                                                                                                        |

**Homing**

| **ID** | **Requirement**                                                                                                                                                                                                              |
|--------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| CD-20  | cone_drive_home() shall be accepted in IDLE and READY and shall otherwise return CONE_ERR_STATE. Homing speed shall be 20 steps per tick.                                                                                    |
| CD-21  | The home reference is the leading edge of the flag, that is, the change from flag absent to flag present. If the cone is already on the flag when homing starts, it shall leave the flag and come round to the leading edge. |
| CD-22  | The cone shall stop 180 steps after the tick in which the leading edge is first seen, and the module shall then enter READY. The flag is 400 steps wide, so this is near its center.                                         |
| CD-23  | If no leading edge is seen within 17,600 steps, fault CONE_FLT_HOME shall be raised.                                                                                                                                         |

**Trip**

| **ID** | **Requirement**                                                                                                                                                                                                                                                     |
|--------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| CD-30  | A trip shall be accepted when the trip input has been active in three consecutive ticks. It shall then have to be inactive in three consecutive ticks before another trip can be accepted. The same applies at power-up. The input shall be filtered in all states. |
| CD-31  | The trip origin, from which ground travel is measured, is the wheel count read in the first of the three active ticks.                                                                                                                                              |
| CD-32  | A trip accepted in READY shall start RUN and energize the funnel solenoid for 250 ms.                                                                                                                                                                               |
| CD-33  | A trip accepted in RUN shall be ignored and shall add 1 to missed_trips. A trip accepted in any other state shall be ignored and not counted.                                                                                                                       |

**Plot**

(picture)

*Figure 2. Cone target against ground travel.*

| **ID** | **Requirement**                                                                                                                                                                                                                                                                            |
|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| CD-40  | In RUN the cone target shall be 0 until the start offset has been covered, shall then rise in proportion to ground travel, and shall reach 16,000 steps when a further plot length has been covered. It shall stay at 16,000 after that. Rounding error shall not build up along the plot. |
| CD-41  | The target shall be based on the furthest point reached since the trip origin. If the planter stops or rolls back, the cone shall wait until that point is passed again. The stop may last any length of time.                                                                             |
| CD-42  | The wheel counter may wrap at any time, in either direction, without effect on the target.                                                                                                                                                                                                 |
| CD-43  | The cone shall never be ahead of the target. With a start offset of at least 100 mm and a steady ground speed calling for up to 5,000 steps/s, it shall not be more than 320 steps (2% of a revolution) behind it, including at the start of the plot.                                     |
| CD-44  | Each plot shall issue exactly 16,000 steps in total.                                                                                                                                                                                                                                       |
| CD-45  | In the second tick after the last steps of the plot were issued, the module shall read the home flag. If the flag is present it shall add 1 to plots_done and enter READY. The cone need not be homed again between plots.                                                                 |

**Stop**

| **ID** | **Requirement**                                                                                                                                                                                                                                                                                                         |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| CD-50  | cone_drive_stop() in HOMING, READY or RUN shall enter STOPPING, switch the solenoid off and bring the cone to rest within CD-10. The module shall enter IDLE, and switch the motor off, only after the last batch of steps has been played out. In the other states the command has no effect. The plot is not counted. |

**Faults**

| **ID** | **Requirement**                                                                                                                                                      |
|--------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| CD-60  | A fault shall abort the steps in progress, switch the motor and solenoid off in the same tick, and latch. The first fault is kept.                                   |
| CD-61  | CONE_FLT_DRIVER: driver fault input active in two consecutive ticks, in any state. It is tested before anything else in the tick.                                    |
| CD-62  | CONE_FLT_HOME: see CD-23.                                                                                                                                            |
| CD-63  | CONE_FLT_LAG: lag_steps above 1,600 in ten consecutive ticks of RUN. This means the ground speed is too high for the plot length.                                    |
| CD-64  | CONE_FLT_INDEX: home flag absent at the check in CD-45. This means the cone has slipped or the motor has lost steps. The plot is not counted.                        |
| CD-65  | cone_drive_clear_fault() shall return to IDLE. It shall return CONE_ERR_STATE if no fault is latched, and CONE_ERR_ACTIVE if the driver fault input is still active. |

**Status**

| **ID** | **Requirement**                                                                                                                                                                                                                                                                                                                                                                                 |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| CD-70  | cone_steps is the number of steps issued since homing or the plot began, including any issued in STOPPING. It is set to 0 on entry to READY from HOMING and otherwise keeps its last value until the next homing or plot. lag_steps is the target minus cone_steps after the steps of the present tick have been counted. It is 0 outside RUN. plots_done and missed_trips count from power-up. |

**Implementation and test**

| **ID** | **Requirement**                                                                                                                                                                                                                                             |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| CD-80  | The module shall follow SWP-012. It shall use no more than 128 bytes of static RAM on the target.                                                                                                                                                           |
| CD-90  | Every requirement from CD-01 to CD-70 shall be covered by at least one host unit test.                                                                                                                                                                      |
| CD-91  | The field log of 2026-04-29 shall be replayed through the module against a simulated cone. The simulated cone is homed before the first row of the log is applied. The test shall check the plots done, the missed trips and the steps issued in each plot. |

## SWP-012\_C\_coding\_rules.pdf

[Open the file](inputs/SWP-012_C_coding_rules.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Neuse Valley Plot Equipment, Inc.   SWP-012 Issue 3
Page 1
SWP-012 C Coding Rules for Controller Firmware
Issue 3, 2024-09-16
Owner: T. Watson
Approved: D. Vandenberg
These rules apply to all C source that runs on company controller boards. Sections 1 to 4 apply to product code.
Section 5 applies to host unit tests.
1 Language
1.1
C99. No compiler extensions in modules above the board support package.
1.2
Code shall compile without warnings with -Wall -Wextra -Wconversion -pedantic.
1.3
Use the types in stdint.h and stdbool.h. Plain int is allowed only where a library or a test macro calls for
it.
1.4
No floating point. Our boards have no FPU, and the software library adds about 6 KB of flash.
1.5
No dynamic memory, no recursion, no variable-length arrays.
1.6
No goto. Every loop shall have a fixed upper bound. Every switch shall have a default, and cases shall
not fall through. Several labels on one case are allowed.
2 Structure
2.1
Module data shall be static, at file scope, and gathered in one struct where practical. Only functions
declared in the module header may be visible outside the file.
2.2
Hardware is reached only through the board support functions.
2.3
No function shall be longer than 60 lines, counted from opening to closing brace.
2.4
Code called from the 10 ms task shall not wait or poll. Its time budget is 200 µs per module at 64 MHz.
64-bit division takes up to about 12 µs on the Cortex-M0+, so use no more than two in any tick.
2.5
Check pointer arguments for NULL in public functions.
3 Names and numbers
3.1
Public names start with the module name. Macros and enumerators are upper case. Everything else is
lower case with underscores.
3.2
Show the unit in the name where there is one, for example offset_mm or lag_steps.
3.3
Every constant taken from a requirement or from hardware shall be a named constant, defined once at
the top of the file with its unit and source. Derive related constants from each other. Do not retype them.
3.4
Where integer arithmetic could overflow, state the largest value in a comment and show that it fits.
4 Comments and traceability
4.1
Each file starts with a header comment in the form below. For a module, the description explains the
method: how it is divided up, the main algorithm, and why it meets its limits. Ten to thirty lines is usual. It
serves as the design description of the module.
4.2
Cite the requirement number beside the code that meets it, for example /* CD-42 */.
4.3
Comment on why, not on what the next line does.

--- page 2 of 2 ---
Neuse Valley Plot Equipment, Inc.   SWP-012 Issue 3
Page 2
/*
 * File:     name.c
 * Product:  product and board
 * Document: requirement document, other references
 * Issue:    letter, date, author
 *
 * Description.
 */
5 Host unit tests
5.1
Each module has one test file, test_<module>.c, which uses nv_test.h and contains its own
simulated board support functions. Rules 1.4 and 2.3 do not apply to it.
5.2
The module is tested through its public functions and the simulated board only. Do not include the .c file
or reach into its static data.
5.3
Each test name starts with the main requirement it covers, for example
CD42_counter_wrap_forward. Further requirements covered are listed in a comment above the
test.
5.4
The test file header shall contain a table giving, for each requirement, the tests that cover it.
5.5
Check expected values that come from the requirements, worked out in the test or in a comment. Do not
copy them from the output of the module.
5.6
Test each limit at the limit and just past it. Test each fault by causing it and by showing that it stays off
just short of the threshold.
5.7
The test run writes test_results.txt, which is filed with the source. A module is not released with a failing
test.
```

## bsp\_cone.h

[Open the file](inputs/bsp_cone.h) · H file, 2 KB

```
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
```

## cone\_drive.h

[Open the file](inputs/cone_drive.h) · H file, 3 KB

```
/*
 * File:     cone_drive.h
 * Product:  CS-400 four-row cone seeder, controller board PCB-2231 rev C
 * Document: SRS-0417 (requirements), SWP-012 (coding rules)
 * Issue:    B, 2026-05-07, agreed C. Gonzalez / P. Hudson
 *
 * Public interface of the cone drive module. The application firmware
 * (P. Hudson) already builds against this file. Do not change it without
 * raising a new issue.
 *
 * All functions are called from the same cooperative 10 ms task. None of them
 * is called from an interrupt, so no locking is needed in the module.
 */
#ifndef CONE_DRIVE_H
#define CONE_DRIVE_H

#include <stdbool.h>
#include <stdint.h>

typedef enum {
    CONE_OK = 0,
    CONE_ERR_PARAM,       /* configuration missing or out of range        */
    CONE_ERR_STATE,       /* command not allowed in the present state     */
    CONE_ERR_ACTIVE       /* fault cannot be cleared, cause still present */
} cone_result_t;

typedef enum {
    CONE_ST_IDLE = 0,
    CONE_ST_HOMING,
    CONE_ST_READY,
    CONE_ST_RUN,
    CONE_ST_STOPPING,
    CONE_ST_FAULT
} cone_state_t;

typedef enum {
    CONE_FLT_NONE = 0,
    CONE_FLT_DRIVER,      /* stepper driver reports a fault               */
    CONE_FLT_HOME,        /* home flag not found                          */
    CONE_FLT_LAG,         /* cone cannot keep up with ground speed        */
    CONE_FLT_INDEX        /* cone not on home flag at end of plot         */
} cone_fault_t;

typedef struct {
    uint32_t counts_per_100m;   /* wheel encoder calibration, counts      */
    uint16_t plot_length_mm;    /* one cone revolution is spread over this */
    uint16_t start_offset_mm;   /* travel from trip to start of plot      */
} cone_cfg_t;

typedef struct {
    cone_state_t state;
    cone_fault_t fault;
    uint16_t     cone_steps;    /* see SRS-0417 CD-70                     */
    int32_t      lag_steps;     /* see SRS-0417 CD-70                     */
    uint32_t     plots_done;
    uint32_t     missed_trips;
} cone_status_t;

/* Call once at power-up, after the board support package is running. */
cone_result_t cone_drive_init(const cone_cfg_t *cfg);

/* Replace the configuration. Takes effect from the next trip. */
cone_result_t cone_drive_configure(const cone_cfg_t *cfg);

/* Home the cone. Also used by the operator to clean out leftover seed. */
cone_result_t cone_drive_home(void);

/* Controlled stop. */
void cone_drive_stop(void);

cone_result_t cone_drive_clear_fault(void);

/* Call every 10 ms. */
void cone_drive_tick(void);

void cone_drive_get_status(cone_status_t *out);

#endif /* CONE_DRIVE_H */
```

## field\_log\_2026-04-29.csv

[Open the file](inputs/field_log_2026-04-29.csv) · CSV table, 54 KB

| # Neuse Valley Plot Equipment | Inc. - field log |   |
|---|---|---|
| # File: field\_log\_2026-04-29.csv   Logger: LB-07   Job: CS-400 / SRS-0417 |   |   |
| # Recorded 2026-04-29 13:52 by M. Weaver | test strip 3 | Clayton NC |
| # Planter: CS-400 mule SN 003 | mechanical cone gearbox fitted | so no cone signals in this log |
| # Encoder and thumb switch wired to PCB-2231 rev C | raw values | 10 ms sample interval |
| # Encoder calibration 128342 counts/100 m. Plot length 5000 mm | start offset 300 mm | alley about 1.5 m |
| # 6 plots. Stopped in plot 4 to clear a flag | planter settled back slightly. Thumb switch pressed again by mistake in plot 5. |   |
| t\_ms | wheel\_cnt | trip\_lvl |
| 0 | 41872 | 1 |
| 10 | 41872 | 1 |
| 20 | 41872 | 1 |
| 30 | 41872 | 1 |
| 40 | 41872 | 1 |
| 50 | 41872 | 1 |
| 60 | 41872 | 1 |
| 70 | 41872 | 1 |
| 80 | 41872 | 1 |
| 90 | 41872 | 1 |
| 100 | 41872 | 1 |
| 110 | 41872 | 1 |
| 120 | 41872 | 1 |
| 130 | 41872 | 1 |
| 140 | 41872 | 1 |
| 150 | 41872 | 1 |
| 160 | 41872 | 1 |
| 170 | 41872 | 1 |
| 180 | 41872 | 1 |
| 190 | 41872 | 1 |
| 200 | 41872 | 1 |
| 210 | 41872 | 1 |
| 220 | 41872 | 1 |
| 230 | 41872 | 1 |
| 240 | 41872 | 1 |
| 250 | 41872 | 1 |
| 260 | 41872 | 1 |
| 270 | 41872 | 1 |
| 280 | 41872 | 1 |
| 290 | 41872 | 1 |
| 300 | 41872 | 1 |
| 310 | 41872 | 1 |
| 320 | 41872 | 1 |
| 330 | 41872 | 1 |
| 340 | 41872 | 1 |
| 350 | 41872 | 1 |
| 360 | 41872 | 1 |
| 370 | 41872 | 1 |
| 380 | 41872 | 1 |
| 390 | 41872 | 1 |
| 400 | 41872 | 1 |
| 410 | 41872 | 1 |
| 420 | 41872 | 1 |
| 430 | 41872 | 1 |
| 440 | 41872 | 1 |
| 450 | 41872 | 1 |
| 460 | 41872 | 1 |
| 470 | 41872 | 1 |
| 480 | 41872 | 1 |
| 490 | 41872 | 1 |
| 500 | 41872 | 1 |
| 510 | 41872 | 1 |

… (4,037 more rows in the original file)

## nv\_test.h

[Open the file](inputs/nv_test.h) · H file, 3 KB

```
/*
 * File:     nv_test.h
 * Product:  Common, host unit tests
 * Document: SWP-012 section 5
 * Issue:    D, 2025-02-11, T. Watson
 *
 * Minimal unit test macros. Include from one .c file only.
 *
 *   NV_TEST(CD01_one_issue_per_tick) { ... NV_CHECK(x); ... }
 *   int main(void) { NV_RUN(CD01_one_issue_per_tick); return NV_SUMMARY(); }
 */
#ifndef NV_TEST_H
#define NV_TEST_H

#include <stdio.h>

static int nv_run_count;
static int nv_fail_count;
static int nv_test_failed;

#define NV_TEST(name) static void nv_t_##name(void)

#define NV_CHECK(cond)                                                      \
    do {                                                                    \
        if (!(cond)) {                                                      \
            printf("    %s:%d: check failed: %s\n", __FILE__, __LINE__,     \
                   #cond);                                                  \
            nv_test_failed = 1;                                             \
        }                                                                   \
    } while (0)

#define NV_CHECK_EQ(actual, expected)                                       \
    do {                                                                    \
        long nv_a = (long)(actual);                                         \
        long nv_e = (long)(expected);                                       \
        if (nv_a != nv_e) {                                                 \
            printf("    %s:%d: %s = %ld, expected %ld\n", __FILE__,         \
                   __LINE__, #actual, nv_a, nv_e);                          \
            nv_test_failed = 1;                                             \
        }                                                                   \
    } while (0)

#define NV_RUN(name)                                                        \
    do {                                                                    \
        nv_test_failed = 0;                                                 \
        nv_t_##name();                                                      \
        nv_run_count++;                                                     \
        nv_fail_count += nv_test_failed;                                    \
        printf("%s  %s\n", nv_test_failed ? "FAIL" : "PASS", #name);        \
    } while (0)

#define NV_SUMMARY()                                                        \
    (printf("%d tests, %d failed\n", nv_run_count, nv_fail_count),          \
     (nv_fail_count == 0) ? 0 : 1)

#endif /* NV_TEST_H */
```
