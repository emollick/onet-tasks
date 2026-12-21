/*---------------------------------------------------------------------------
 * Passyunk Motion Controls, Inc.                     Philadelphia, PA
 * DCU-40 Door Control Unit firmware
 *
 * File:     dcu_main.c      Rev 25      2026-03-05   V. Huang
 * Purpose:  Start-up, 5 ms system tick, fault bits and status reporting.
 *---------------------------------------------------------------------------*/
#include <string.h>
#include "dcu_hw.h"
#include "dcu_api.h"

#define TICK_COUNTS        (625U)
#define STATUS_PERIOD_MS   (100U)

uint16_t g_fault_bits = 0U;

static uint32_t      s_time_ms  = 0U;
static uint16_t      s_send_age = 0U;
static uint8_t       s_load_pct = 0U;
static door_status_t s_last[DCU_DOOR_COUNT];

/*---------------------------------------------------------------------------
 * Set a fault bit and log the event. Bits stay set until power-down.
 *---------------------------------------------------------------------------*/
void dcu_fault_raise(uint8_t code)
{
    if (code < DCU_FLT_COUNT)
    {
        g_fault_bits |= (uint16_t)((uint16_t)1U << code);
        nvlog_append(code, g_fault_bits);
    }
}

uint32_t dcu_time_ms(void)
{
    return s_time_ms;
}

/*---------------------------------------------------------------------------
 * Wait for the 5 ms timer and note how much of the last tick was used
 *---------------------------------------------------------------------------*/
static void main_wait_tick(void)
{
    uint16_t used = HW_T1_COUNT;

    if (used > TICK_COUNTS)
    {
        used = TICK_COUNTS;
    }

    /* corvex-suppress-next 10.3 */
    s_load_pct = (used * 100U) / TICK_COUNTS;

    while ((HW_T1_FLAG & HW_T1_EXPIRED) == 0U)
    {
        /* idle */
    }

    HW_T1_FLAG = 0U;
    s_time_ms += DCU_TICK_MS;
}

/*---------------------------------------------------------------------------
 * Send status to the vehicle at once when something changes, otherwise every
 * 100 ms
 *---------------------------------------------------------------------------*/
static void main_report(void)
{
    door_status_t st[DCU_DOOR_COUNT];
    uint8_t       door;
    bool          send = false;

    s_send_age++;

    if (s_send_age >= (STATUS_PERIOD_MS / DCU_TICK_MS))
    {
        send = true;
    }

    for (door = 0U; door < DCU_DOOR_COUNT; door++)
    {
        door_get_status(door, &st[door]);

        if (memcmp(&st[door], &s_last[door], sizeof(door_status_t)) != 0)
        {
            s_last[door] = st[door];
            send = true;
        }
    }

    if (send)
    {
        s_send_age = 0U;
        mvb_send_status(st, s_load_pct);
    }
}

int main(void)
{
    nvlog_init();
    edge_init();
    door_init();
    mvb_init();
    nvlog_append(DCU_FLT_RESTART, 0U);

    while (true)
    {
        main_wait_tick();
        HW_WDT_KEY = HW_WDT_SERVICE;
        mvb_poll();
        edge_tick();
        door_tick();
        main_report();
    }
}
