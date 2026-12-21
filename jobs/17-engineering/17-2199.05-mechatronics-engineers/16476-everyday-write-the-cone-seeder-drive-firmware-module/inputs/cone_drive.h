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
