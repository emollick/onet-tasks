/*
 * genload.h   HPT-60 generator and load management
 * Lolo Ridge Mobile Power, PCM-4 application firmware
 *
 * Behaviour:  LRMP-FD-0612 rev C
 * Signals and setpoints: LRMP-SL-0612 rev C
 *
 * 2026-09-09  R. Brown   interface frozen for HPT-60 (io_scan and HMI build against this)
 */
#ifndef GENLOAD_H
#define GENLOAD_H

#include <stdbool.h>
#include <stdint.h>

#define GL_NFEEDERS   4u        /* index 0..3 = F1..F4 */

typedef enum {
    GL_MODE_OFF  = 0,
    GL_MODE_AUTO = 1,
    GL_MODE_HAND = 2
} gl_mode_t;

typedef enum {
    GL_OFF = 0,
    GL_PREHEAT,
    GL_CRANK,
    GL_REST,
    GL_WARMUP,
    GL_SYNC,
    GL_ONLINE,
    GL_UNLOAD,
    GL_COOLDOWN,
    GL_STOPPING,
    GL_LOCKOUT
} gl_state_t;

typedef enum {
    GL_START_NONE = 0,
    GL_START_HAND,
    GL_START_SOC,
    GL_START_LOAD,
    GL_START_TOPUP
} gl_start_t;

/* fault word, latched until reset */
#define GL_FLT_ESTOP          0x0001u
#define GL_FLT_OVERCRANK      0x0002u
#define GL_FLT_LOW_OIL        0x0004u
#define GL_FLT_HIGH_COOLANT   0x0008u
#define GL_FLT_OVERSPEED      0x0010u
#define GL_FLT_LOSS_OF_SPEED  0x0020u
#define GL_FLT_VOLT_FREQ      0x0040u
#define GL_FLT_SYNC_TIMEOUT   0x0080u
#define GL_FLT_KG_FAIL_CLOSE  0x0100u
#define GL_FLT_KG_FAIL_OPEN   0x0200u

typedef struct {
    uint32_t  dt_ms;                    /* time since last call, 100 nominal */
    uint16_t  tod_min;                  /* local time of day, 0..1439 */
    gl_mode_t mode;
    bool      estop_ok;
    bool      fault_reset;
    float     soc_pct;
    float     bms_chg_lim_kw;
    float     bms_dis_lim_kw;
    float     feeder_kw[GL_NFEEDERS];
    bool      pcs_in_sync;
    bool      kg_aux;
    float     gen_rpm;
    float     gen_oil_kpa;
    float     gen_coolant_c;
    float     gen_volts;
    float     gen_hz;
    float     gen_kw;
} gl_in_t;

typedef struct {
    bool       glow_cmd;
    bool       fuel_cmd;
    bool       crank_cmd;
    bool       sync_req;
    bool       kg_cmd;
    bool       feeder_cmd[GL_NFEEDERS];
    float      pcs_chg_kw;              /* + charge, - discharge */
    gl_state_t state;
    gl_start_t start_reason;            /* reason for the latest start */
    uint16_t   faults;
} gl_out_t;

/* Setpoints, in SP number order. All float: they map 1:1 onto the HMI register block. */
typedef struct {
    float soc_start_pct;        /* SP-01 */
    float soc_start_quiet_pct;  /* SP-02 */
    float soc_start_s;          /* SP-03 */
    float load_start_kw;        /* SP-04 */
    float load_start_s;         /* SP-05 */
    float topup_soc_pct;        /* SP-06 */
    float topup_start_min;      /* SP-07 */
    float quiet_start_min;      /* SP-08 */
    float quiet_end_min;        /* SP-09 */
    float preheat_s;            /* SP-10 */
    float preheat_skip_c;       /* SP-11 */
    float crank_max_s;          /* SP-12 */
    float crank_rest_s;         /* SP-13 */
    float crank_attempts;       /* SP-14 */
    float crank_disc_rpm;       /* SP-15 */
    float crank_inhibit_rpm;    /* SP-16 */
    float warmup_min_s;         /* SP-17 */
    float warmup_temp_c;        /* SP-18 */
    float warmup_max_s;         /* SP-19 */
    float warmup_fail_s;        /* SP-20 */
    float v_ok_lo;              /* SP-21 */
    float v_ok_hi;              /* SP-22 */
    float f_ok_lo;              /* SP-23 */
    float f_ok_hi;              /* SP-24 */
    float vf_ok_s;              /* SP-25 */
    float sync_dwell_s;         /* SP-26 */
    float sync_max_s;           /* SP-27 */
    float kg_time_s;            /* SP-28 */
    float gen_target_kw;        /* SP-29 */
    float gen_max_kw;           /* SP-30 */
    float pcs_chg_max_kw;       /* SP-31 */
    float pcs_dis_max_kw;       /* SP-32 */
    float assist_on_pct;        /* SP-33 */
    float assist_off_pct;       /* SP-34 */
    float chg_ramp_kw_s;        /* SP-35 */
    float min_run_min;          /* SP-36 */
    float soc_stop_pct;         /* SP-37 */
    float soc_stop_quiet_pct;   /* SP-38 */
    float load_stop_kw;         /* SP-39 */
    float stop_delay_s;         /* SP-40 */
    float unload_ramp_kw_s;     /* SP-41 */
    float unload_kw;            /* SP-42 */
    float unload_max_s;         /* SP-43 */
    float cooldown_s;           /* SP-44 */
    float arm_delay_s;          /* SP-45 */
    float oil_trip_kpa;         /* SP-46 */
    float oil_trip_s;           /* SP-47 */
    float coolant_trip_c;       /* SP-48 */
    float coolant_trip_s;       /* SP-49 */
    float overspeed_rpm;        /* SP-50 */
    float overspeed_s;          /* SP-51 */
    float underspeed_rpm;       /* SP-52 */
    float underspeed_s;         /* SP-53 */
    float v_trip_lo;            /* SP-54 */
    float v_trip_hi;            /* SP-55 */
    float f_trip_lo;            /* SP-56 */
    float f_trip_hi;            /* SP-57 */
    float vf_trip_s;            /* SP-58 */
    float bus_max_kw;           /* SP-59 */
    float shed_delay_s;         /* SP-60 */
    float shed_soc_f2_pct;      /* SP-61 */
    float shed_soc_f3_pct;      /* SP-62 */
    float shed_soc_f4_pct;      /* SP-63 */
    float shed_soc_s;           /* SP-64 */
    float restore_min_s;        /* SP-65 */
    float restore_dwell_s;      /* SP-66 */
    float restore_margin_kw;    /* SP-67 */
    float restore_hyst_pct;     /* SP-68 */
} gl_params_t;

/*
 * Module data. The application allocates one of these statically and only ever
 * passes its address. Members after p belong to the module author.
 */
typedef struct {
    gl_params_t p;

    /* sequence */
    gl_state_t state;
    gl_start_t start_reason;
    uint16_t   faults;
    bool       kg_cmd;
    bool       reset_prev;              /* fault_reset on the last scan */
    uint8_t    cranks;                  /* attempts made in this start */
    uint32_t   state_ms;                /* time in state */
    uint32_t   run_ms;                  /* time since starter out, fuel on */
    uint32_t   req_soc_ms;
    uint32_t   req_load_ms;
    uint32_t   req_topup_ms;
    uint32_t   vf_ok_ms;
    uint32_t   sync_ms;
    uint32_t   kg_close_ms;
    uint32_t   stop_ms;

    /* faults */
    uint32_t   oil_ms;
    uint32_t   underspeed_ms;
    uint32_t   coolant_ms;
    uint32_t   overspeed_ms;
    uint32_t   vf_trip_ms;
    uint32_t   kg_open_ms;

    /* PCS setpoint */
    float      pcs_chg_kw;
    bool       assist_ok;               /* battery assist allowed */
    bool       unloaded;                /* UNLOAD ramp has reached minus the feeder total */

    /* feeders, index 0..3 = F1..F4 */
    bool       feeder_on[GL_NFEEDERS];
    float      stored_kw[GL_NFEEDERS];  /* reading at the moment it opened */
    uint32_t   off_ms[GL_NFEEDERS];
    uint32_t   shed_soc_ms[GL_NFEEDERS];
    uint32_t   overload_ms;
    uint32_t   dwell_ms;
} gl_t;

/* Fill p with the default column of the setpoint list. */
void genload_defaults(gl_params_t *p);

/* 0 if every setpoint is inside its min..max, else the SP number of the first one that is not. */
int  genload_check_params(const gl_params_t *p);

/* Power-up. Copies p. No output is valid until the first genload_step(). */
void genload_init(gl_t *m, const gl_params_t *p);

/* One scan. Writes every member of out on every call. */
void genload_step(gl_t *m, const gl_in_t *in, gl_out_t *out);

#endif /* GENLOAD_H */
