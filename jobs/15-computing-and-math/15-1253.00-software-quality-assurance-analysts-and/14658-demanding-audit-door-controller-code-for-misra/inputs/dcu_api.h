/*---------------------------------------------------------------------------
 * Passyunk Motion Controls, Inc.                     Philadelphia, PA
 * DCU-40 Door Control Unit firmware
 *
 * File:     dcu_api.h       Rev 27      2026-03-05   P. Robertson
 * Purpose:  Shared types, fault codes and module interfaces.
 *           Included by every unit in the build.
 *---------------------------------------------------------------------------*/
#ifndef DCU_API_H
#define DCU_API_H

#include <stdint.h>
#include <stdbool.h>

/* Doors and edge strips */
#define DCU_DOOR_COUNT     (2U)
#define DCU_DOOR_FRONT     (0U)
#define DCU_STRIP_COUNT    (2U)

/* System tick */
#define DCU_TICK_MS        (5U)
#define DCU_MS_TO_TICKS(ms)  (ms / DCU_TICK_MS)

/* Fault codes. The code is also the bit number in g_fault_bits. */
#define DCU_FLT_RESTART    (0U)
#define DCU_FLT_EDGE       (1U)
#define DCU_FLT_OBSTRUCT   (2U)
#define DCU_FLT_LOCK       (3U)
#define DCU_FLT_NVM        (4U)
#define DCU_FLT_TIMEOUT    (5U)
#define DCU_FLT_LIFESIGN   (6U)
#define DCU_FLT_COUNT      (7U)

typedef enum
{
    DOOR_CLOSED_LOCKED = 0,
    DOOR_OPENING       = 1,
    DOOR_OPEN          = 2,
    DOOR_WARN          = 3,
    DOOR_CLOSING       = 4,
    DOOR_LOCKING       = 5,
    DOOR_REVERSING     = 6,
    DOOR_FAULTED       = 7
} door_phase_t;

typedef enum
{
    DOOR_CMD_NONE  = 0,
    DOOR_CMD_OPEN  = 1,
    DOOR_CMD_CLOSE = 2
} door_cmd_t;

typedef enum
{
    EDGE_CLEAR   = 0,
    EDGE_PRESSED = 1,
    EDGE_FAULT   = 2
} edge_state_t;

typedef struct
{
    door_phase_t phase;
    bool         locked;
    uint16_t     pos_mm;
    uint16_t     force_dn;      /* leaf force, 0.1 N */
    bool         obstructed;
    uint16_t     reversals;
} door_status_t;

/* dcu_main.c */
extern uint16_t g_fault_bits;
void     dcu_fault_raise(uint8_t code);
uint32_t dcu_time_ms(void);

/* door_ctrl.c */
void     door_init(void);
void     door_tick(void);
bool     door_command(uint8_t door, door_cmd_t cmd);
void     door_get_status(uint8_t door, door_status_t *status);

/* edge_sense.c */
void         edge_init(void);
void         edge_tick(void);
edge_state_t edge_read(uint8_t door, uint8_t strip);
bool         edge_take_trip(uint8_t door);

/* nvlog.c */
void     nvlog_init(void);
bool     nvlog_append(uint8_t code, uint16_t param);
uint16_t nvlog_count(void);

/* mvb_link.c */
void     mvb_init(void);
void     mvb_poll(void);
void     mvb_send_status(const door_status_t st[DCU_DOOR_COUNT], uint8_t load_pct);

#endif /* DCU_API_H */
