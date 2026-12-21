/*---------------------------------------------------------------------------
 * Passyunk Motion Controls, Inc.                     Philadelphia, PA
 * DCU-40 Door Control Unit firmware
 *
 * File:     mvb_link.c      Rev 22      2026-02-24   V. Huang
 * Purpose:  Process data exchange with the vehicle control unit over MVB.
 *
 * From vehicle, every 32 ms:            To vehicle, on request from dcu_main:
 *    0-1   life sign, low byte first       0-1   life sign, low byte first
 *    2     door number                     2-3   fault bits, low byte first
 *    3     command 1 open, 2 close         4-7   front door
 *    4-15  not used                        8-11  rear door
 *                                         12-13  events in log, low byte first
 *                                         14     processor load, %
 *                                         15     spare, 0
 *---------------------------------------------------------------------------*/
#include "dcu_hw.h"
#include "dcu_api.h"

#define MVB_CMD_OPEN       (1U)
#define MVB_CMD_CLOSE      (2U)

#define MVB_LIFE_MAX_MS    (500U)

/* Offsets in the telegram to the vehicle */
#define TX_DOOR_FIRST      (4U)
#define TX_DOOR_LEN        (4U)
#define TX_LOG_LO          (12U)
#define TX_LOG_HI          (13U)
#define TX_LOAD            (14U)
#define TX_SPARE           (15U)

/* Flag bits in byte 1 of each door group */
#define TX_F_LOCKED        (0x01U)
#define TX_F_OBSTRUCTED    (0x02U)
#define TX_F_EDGE          (0x04U)

static volatile uint8_t * const s_mvb_rx = (volatile uint8_t *)HW_MVB_RX_BASE;
static volatile uint8_t * const s_mvb_tx = (volatile uint8_t *)HW_MVB_TX_BASE;

static uint16_t s_life_rx;
static uint16_t s_life_tx;
static uint16_t s_life_age;
static bool     s_life_lost;

static door_cmd_t mvb_decode(uint8_t raw)
{
    door_cmd_t cmd;

    switch (raw)
    {
        case MVB_CMD_OPEN:
            cmd = DOOR_CMD_OPEN;
            break;

        case MVB_CMD_CLOSE:
            cmd = DOOR_CMD_CLOSE;
            break;

        default:
            cmd = DOOR_CMD_NONE;
            break;
    }

    return cmd;
}

void mvb_init(void)
{
    s_life_rx   = 0U;
    s_life_tx   = 0U;
    s_life_age  = 0U;
    s_life_lost = false;
    HW_MVB_CTRL = HW_MVB_RXACK;
}

/*---------------------------------------------------------------------------
 * Take a telegram if one has arrived. Called every system tick. A telegram
 * with an unchanged life sign is ignored.
 *---------------------------------------------------------------------------*/
void mvb_poll(void)
{
    uint16_t life;
    uint8_t  door;
    uint8_t  raw;

    if (s_life_age < UINT16_MAX)
    {
        s_life_age++;
    }

    if (HW_MVB_STAT & HW_MVB_RXRDY)
    {
        /* corvex-suppress-next 11.3 (DR-06) */
        life = *(volatile uint16_t *)&s_mvb_rx[0];
        door = s_mvb_rx[2];
        raw  = s_mvb_rx[3];
        HW_MVB_CTRL = HW_MVB_RXACK;

        if (life != s_life_rx)
        {
            s_life_rx   = life;
            s_life_age  = 0U;
            s_life_lost = false;
            door_command(door, mvb_decode(raw));
        }
    }

    if ((s_life_age > (MVB_LIFE_MAX_MS / DCU_TICK_MS)) && (!s_life_lost))
    {
        s_life_lost = true;
        dcu_fault_raise(DCU_FLT_LIFESIGN);
    }
}

/*---------------------------------------------------------------------------
 * Flag byte for one door
 *---------------------------------------------------------------------------*/
static uint8_t mvb_flags(uint8_t door, const door_status_t *st)
{
    uint8_t flags = 0U;
    uint8_t strip;

    if (st->locked)
    {
        flags |= TX_F_LOCKED;
    }

    if (st->obstructed)
    {
        flags |= TX_F_OBSTRUCTED;
    }

    for (strip = 0U; strip < DCU_STRIP_COUNT; strip++)
    {
        if (edge_read(door, strip) != EDGE_CLEAR)
        {
            flags |= TX_F_EDGE;
        }
    }

    return flags;
}

/*---------------------------------------------------------------------------
 * Send door status. Skipped if the card is still busy with the last one; the
 * next call sends fresh data.
 *---------------------------------------------------------------------------*/
void mvb_send_status(const door_status_t st[DCU_DOOR_COUNT], uint8_t load_pct)
{
    uint8_t  door;
    uint8_t  base;
    uint16_t events;

    if (HW_MVB_STAT & HW_MVB_TXBSY)
    {
        /* still sending */
    }
    else
    {
        s_life_tx++;
        *(volatile uint16_t *)&s_mvb_tx[0] = s_life_tx;
        *(volatile uint16_t *)&s_mvb_tx[2] = g_fault_bits;

        for (door = 0U; door < DCU_DOOR_COUNT; door++)
        {
            base = TX_DOOR_FIRST + (door * TX_DOOR_LEN);
            s_mvb_tx[base]      = (uint8_t)st[door].phase;
            s_mvb_tx[base + 1U] = mvb_flags(door, &st[door]);
            s_mvb_tx[base + 2U] = (uint8_t)(st[door].pos_mm / 4U);
            s_mvb_tx[base + 3U] = (uint8_t)(st[door].force_dn / 16U);
        }

        events = nvlog_count();
        s_mvb_tx[TX_LOG_LO] = (uint8_t)(events & 0xFFU);
        s_mvb_tx[TX_LOG_HI] = (uint8_t)(events >> 8U);
        s_mvb_tx[TX_LOAD]   = load_pct;
        s_mvb_tx[TX_SPARE]  = 0U;
        HW_MVB_CTRL = HW_MVB_TXGO;
    }
}
