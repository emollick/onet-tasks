/*---------------------------------------------------------------------------
 * Passyunk Motion Controls, Inc.                     Philadelphia, PA
 * DCU-40 Door Control Unit firmware
 *
 * File:     door_ctrl.c     Rev 33      2026-03-10   P. Robertson
 * Purpose:  Door sequence, obstruction response and locking for both doors.
 *
 * 2026-03-10  PR  Rev 33  lock retry added (PR-1174)
 * 2026-01-22  PR  Rev 32  dwell hold while open is requested
 * 2025-11-03  PR  Rev 31  ported from DCU-32
 *---------------------------------------------------------------------------*/
#include "dcu_hw.h"
#include "dcu_api.h"

/* Positions, mm */
#define POS_CLOSED_MM      (2U)
#define POS_OPEN_MM        (640U)
#define POS_SLOW_MM        (90U)

/* Motor duty, 0.1 % */
#define SPEED_OPEN         (850U)
#define SPEED_CLOSE        (620U)
#define SPEED_CREEP        (180U)
#define SPEED_STEP         (25U)

/* Timing, ms */
#define DWELL_MS           (3000U)
#define CHIME_MS           (1500U)
#define TRAVEL_MAX_MS      (8000U)
#define LOCK_CONFIRM_MS    (200U)
#define LOCK_RETRY_MS      (50U)
#define LOCK_RETRY_MAX     (2U)

/* Leaf force. 0.1 N = counts x 23 / 32. Limit 150.0 N. */
#define FORCE_GAIN         (23U)
#define FORCE_DIV          (32U)
#define FORCE_LIMIT_DN     (1500U)

typedef struct
{
    door_phase_t phase;
    uint16_t     timer;
    uint16_t     pos_mm;
    uint16_t     force_dn;
    uint16_t     speed;
    uint16_t     retry;
    uint16_t     reversals;
    bool         lock_made;
    bool         open_req;
} door_ctx_t;

static door_ctx_t s_door[DCU_DOOR_COUNT];
uint16_t door_force_peak[DCU_DOOR_COUNT];

/*---------------------------------------------------------------------------
 * Motor current (12-bit counts) to leaf force in 0.1 N
 *---------------------------------------------------------------------------*/
static uint16_t door_force(uint16_t counts)
{
    uint32_t scaled;

    scaled = (uint32_t)(counts * FORCE_GAIN);
    scaled = scaled / FORCE_DIV;

    return (uint16_t)scaled;
}

static bool door_zero_speed(void)
{
    return ((HW_DI & HW_DI_ZERO_SPEED) != 0U);
}

/*---------------------------------------------------------------------------
 * Set the motor duty and direction for one door
 *---------------------------------------------------------------------------*/
static void door_motor(uint8_t door, uint16_t duty, bool closing)
{
    uint16_t dir = HW_DIR;
    uint16_t bit = HW_DIR_REAR_CLOSE;

    if (door == DCU_DOOR_FRONT)
    {
        bit = HW_DIR_FRONT_CLOSE;
    }

    if (closing)
    {
        dir |= bit;
    }
    else
    {
        dir &= (uint16_t)(~bit);
    }

    HW_DIR = dir;

    if (door == DCU_DOOR_FRONT)
    {
        HW_PWM_FRONT = duty;
    }
    else
    {
        HW_PWM_REAR = duty;
    }
}

/*---------------------------------------------------------------------------
 * Drive or release the lock for one door
 *---------------------------------------------------------------------------*/
static void door_lock(uint8_t door, bool engage)
{
    uint16_t out = HW_DO;
    uint16_t bit = HW_DO_LOCK_REAR;

    if (door == DCU_DOOR_FRONT)
    {
        bit = HW_DO_LOCK_FRONT;
    }

    if (engage)
    {
        out |= bit;
    }
    else
    {
        out &= (uint16_t)(~bit);
    }

    HW_DO = out;
}

/*---------------------------------------------------------------------------
 * The chime sounds while either door is in the warning phase
 *---------------------------------------------------------------------------*/
static void door_chime(void)
{
    uint16_t out = HW_DO;
    uint16_t bit = HW_DO_CHIME;
    uint8_t  door;
    bool     sound = false;

    for (door = 0U; door < DCU_DOOR_COUNT; door++)
    {
        if (s_door[door].phase == DOOR_WARN)
        {
            sound = true;
        }
    }

    if (sound)
    {
        out |= bit;
    }
    else
    {
        out &= (uint16_t)(~bit);
    }

    HW_DO = out;
}

static void door_read_inputs(uint8_t door)
{
    uint16_t counts;
    uint16_t lock_bit;

    if (door == DCU_DOOR_FRONT)
    {
        counts = HW_IMOT_FRONT;
        lock_bit = HW_DI_LOCK_FRONT;
        s_door[door].pos_mm = HW_POS_FRONT;
    }
    else
    {
        counts = HW_IMOT_REAR;
        lock_bit = HW_DI_LOCK_REAR;
        s_door[door].pos_mm = HW_POS_REAR;
    }

    s_door[door].lock_made = ((HW_DI & lock_bit) != 0U);
    s_door[door].force_dn  = door_force(counts & HW_ADC_MASK);

    if (s_door[door].force_dn > door_force_peak[door])
    {
        door_force_peak[door] = s_door[door].force_dn;
    }
}

/*---------------------------------------------------------------------------
 * Next motor duty on the way up to the target. Slowing down is immediate.
 *---------------------------------------------------------------------------*/
static uint16_t door_ramp(uint16_t speed, uint16_t target)
{
    uint16_t next = target;

    if (speed + SPEED_STEP < target)
    {
        next = speed + SPEED_STEP;
    }

    return next;
}

static void door_enter(uint8_t door, door_phase_t phase)
{
    s_door[door].phase = phase;
    s_door[door].timer = 0U;
}

/*---------------------------------------------------------------------------
 * Obstruction: stop, then drive the leaf back to fully open
 *---------------------------------------------------------------------------*/
static void door_reverse(uint8_t door)
{
    door_motor(door, 0U, false);
    s_door[door].speed = 0U;

    if (s_door[door].reversals < UINT16_MAX)
    {
        s_door[door].reversals++;
    }

    dcu_fault_raise(DCU_FLT_OBSTRUCT);
    door_enter(door, DOOR_REVERSING);
}

static void door_fail(uint8_t door, uint8_t code)
{
    door_motor(door, 0U, false);
    s_door[door].speed = 0U;
    dcu_fault_raise(code);
    door_enter(door, DOOR_FAULTED);
}

/*---------------------------------------------------------------------------
 * Phase steps
 *---------------------------------------------------------------------------*/
static void door_step_opening(uint8_t door)
{
    uint16_t target = SPEED_OPEN;

    if (s_door[door].pos_mm >= POS_OPEN_MM)
    {
        door_motor(door, 0U, false);
        s_door[door].speed = 0U;
        door_enter(door, DOOR_OPEN);
    }
    else if (s_door[door].timer >= (TRAVEL_MAX_MS / DCU_TICK_MS))
    {
        door_fail(door, DCU_FLT_TIMEOUT);
    }
    else
    {
        if (s_door[door].pos_mm + POS_SLOW_MM > POS_OPEN_MM)
        {
            target = SPEED_CREEP;
        }
        s_door[door].speed = door_ramp(s_door[door].speed, target);
        door_motor(door, s_door[door].speed, false);
    }
}

static void door_step_open(uint8_t door)
{
    if (s_door[door].open_req)
    {
        s_door[door].timer = 0U;
    }
    else if (s_door[door].timer >= (DWELL_MS / DCU_TICK_MS))
    {
        (void)edge_take_trip(door);     /* start the chime with an empty latch */
        door_enter(door, DOOR_WARN);
    }
}

static void door_step_warn(uint8_t door)
{
    if (s_door[door].open_req)
    {
        door_enter(door, DOOR_OPEN);
    }
    else if (s_door[door].timer >= (CHIME_MS / DCU_TICK_MS))
    {
        s_door[door].speed = 0U;
        door_enter(door, DOOR_CLOSING);
    }
    else
    {
        /* keep sounding the chime */
    }
}

static void door_step_closing(uint8_t door)
{
    uint16_t target = SPEED_CLOSE;

    if (s_door[door].open_req || (s_door[door].force_dn >= FORCE_LIMIT_DN))
    {
        door_reverse(door);
    }
    else if (s_door[door].pos_mm <= POS_CLOSED_MM)
    {
        door_motor(door, 0U, true);
        s_door[door].speed = 0U;
        s_door[door].retry = 0U;
        door_lock(door, true);
        door_enter(door, DOOR_LOCKING);
    }
    else if (s_door[door].timer >= (TRAVEL_MAX_MS / DCU_TICK_MS))
    {
        door_fail(door, DCU_FLT_TIMEOUT);
    }
    else
    {
        if (s_door[door].pos_mm < POS_SLOW_MM)
        {
            target = SPEED_CREEP;
        }
        s_door[door].speed = door_ramp(s_door[door].speed, target);
        door_motor(door, s_door[door].speed, true);
    }
}

static void door_step_locking(uint8_t door)
{
    uint16_t limit;

    /* allow each retry a little longer than the last */
    limit = DCU_MS_TO_TICKS(LOCK_CONFIRM_MS + (s_door[door].retry * LOCK_RETRY_MS));

    if (s_door[door].lock_made)
    {
        door_enter(door, DOOR_CLOSED_LOCKED);
    }
    else if (s_door[door].timer >= limit)
    {
        if (s_door[door].retry < LOCK_RETRY_MAX)
        {
            s_door[door].retry++;
            s_door[door].timer = 0U;
            door_lock(door, true);
        }
        else
        {
            door_lock(door, false);
            door_fail(door, DCU_FLT_LOCK);
        }
    }
    else
    {
        /* wait for the lock switch */
    }
}

static void door_step_idle(uint8_t door)
{
    bool stopped = door_zero_speed();

    if (s_door[door].open_req && stopped)
    {
        door_lock(door, false);
        s_door[door].speed = 0U;
        door_enter(door, DOOR_OPENING);
    }
}

/*---------------------------------------------------------------------------
 * Public interface
 *---------------------------------------------------------------------------*/
void door_init(void)
{
    uint8_t door;

    for (door = 0U; door < DCU_DOOR_COUNT; door++)
    {
        s_door[door].phase     = DOOR_CLOSED_LOCKED;
        s_door[door].timer     = 0U;
        s_door[door].pos_mm    = 0U;
        s_door[door].force_dn  = 0U;
        s_door[door].speed     = 0U;
        s_door[door].retry     = 0U;
        s_door[door].reversals = 0U;
        s_door[door].lock_made = false;
        s_door[door].open_req  = false;
        door_force_peak[door]  = 0U;
        door_motor(door, 0U, true);
        door_lock(door, true);
    }
}

/*---------------------------------------------------------------------------
 * Called every system tick, after edge_tick()
 *---------------------------------------------------------------------------*/
void door_tick(void)
{
    uint8_t door;

    for (door = 0U; door < DCU_DOOR_COUNT; door++)
    {
        door_read_inputs(door);

        if (s_door[door].timer < UINT16_MAX)
        {
            s_door[door].timer++;
        }

        switch (s_door[door].phase)
        {
            case DOOR_OPENING:
            case DOOR_REVERSING:
                door_step_opening(door);
                break;

            case DOOR_OPEN:
                door_step_open(door);
                break;

            case DOOR_WARN:
                door_step_warn(door);
                break;

            case DOOR_CLOSING:
                door_step_closing(door);
                break;

            case DOOR_LOCKING:
                door_step_locking(door);
                break;

            case DOOR_CLOSED_LOCKED:
            case DOOR_FAULTED:
                door_step_idle(door);
                break;

            default:
                door_fail(door, DCU_FLT_TIMEOUT);
                break;
        }

        /* corvex-suppress-next 13.5 */
        if ((s_door[door].phase == DOOR_CLOSING) && edge_take_trip(door))
        {
            door_reverse(door);
        }
    }

    door_chime();
}

/*---------------------------------------------------------------------------
 * Door command from the vehicle bus. Returns false if the door number or the
 * command is not valid; the door then carries on with its last command.
 *---------------------------------------------------------------------------*/
bool door_command(uint8_t door, door_cmd_t cmd)
{
    bool valid = false;

    if (door < DCU_DOOR_COUNT)
    {
        switch (cmd)
        {
            case DOOR_CMD_OPEN:
                s_door[door].open_req = true;
                valid = true;
                break;

            case DOOR_CMD_CLOSE:
                s_door[door].open_req = false;
                valid = true;
                break;

            default:
                /* no change */
                break;
        }
    }

    return valid;
}

void door_get_status(uint8_t door, door_status_t *status)
{
    if (door < DCU_DOOR_COUNT)
    {
        status->phase      = s_door[door].phase;
        status->locked     = s_door[door].lock_made;
        status->pos_mm     = s_door[door].pos_mm;
        status->force_dn   = s_door[door].force_dn;
        status->obstructed = (s_door[door].phase == DOOR_REVERSING);
        status->reversals  = s_door[door].reversals;
    }
}
