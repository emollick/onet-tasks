/*---------------------------------------------------------------------------
 * Passyunk Motion Controls, Inc.                     Philadelphia, PA
 * DCU-40 Door Control Unit firmware
 *
 * File:     edge_sense.c    Rev 19      2026-03-02   P. Robertson
 * Purpose:  Sensitive edge strips, two per door. Each strip ends in an 8k2
 *           resistor and is read through an 8k2 pull-up, so a healthy strip
 *           that nobody is touching reads close to mid scale.
 *
 * A trip is latched here the moment a strip stops reading clear. It stays
 * latched until the door controller takes it with edge_take_trip(). The door
 * controller empties the latch when the chime starts, so a strip pressed
 * during the chime still stops the door when it begins to close.
 *---------------------------------------------------------------------------*/
#include "dcu_hw.h"
#include "dcu_api.h"

/* Strip voltage limits, ADC counts (12 bit) */
#define EDGE_PRESSED_MAX   (1699U)
#define EDGE_CLEAR_MAX     (2400U)
#define EDGE_BROKEN_MIN    (3401U)
#define EDGE_MID_SCALE     (2048U)

#define EDGE_ADC_POLL_MAX  (200U)

static uint16_t     s_edge_filt[DCU_DOOR_COUNT][DCU_STRIP_COUNT];
static edge_state_t s_edge_state[DCU_DOOR_COUNT][DCU_STRIP_COUNT];
static bool         s_edge_trip[DCU_DOOR_COUNT];

/* ADC channel for each strip. Front door on connector J6, rear door on J7. */
static const uint16_t s_edge_chan[DCU_DOOR_COUNT][DCU_STRIP_COUNT] =
{
    { 8U, 9U },
    { 10U, 11U }
};

/*---------------------------------------------------------------------------
 * Convert one channel. Returns full scale (read as a broken strip) if the
 * converter does not answer.
 *---------------------------------------------------------------------------*/
static uint16_t edge_convert(uint16_t chan)
{
    uint16_t polls = 0U;
    uint16_t raw   = HW_ADC_MASK;
    bool     done  = false;

    (void)HW_ADC_BUF;                   /* drop any old result */
    HW_ADC_CTRL = HW_ADC_START | chan;

    while ((polls < EDGE_ADC_POLL_MAX) && (!done))
    {
        if (HW_ADC_STAT & HW_ADC_DONE)
        {
            raw  = HW_ADC_BUF & HW_ADC_MASK;
            done = true;
        }
        polls++;
    }

    return raw;
}

/*---------------------------------------------------------------------------
 * Three quarters old, one quarter new. Settles in about 50 ms.
 *---------------------------------------------------------------------------*/
static uint16_t edge_filter(uint16_t old_value, uint16_t raw)
{
    uint32_t acc = (uint32_t)old_value * 3U;

    acc += raw;

    return (uint16_t)(acc / 4U);
}

/*---------------------------------------------------------------------------
 * Filtered counts to strip state
 *---------------------------------------------------------------------------*/
static edge_state_t edge_classify(uint16_t counts)
{
    edge_state_t state;

    if (counts <= EDGE_PRESSED_MAX)
    {
        state = EDGE_PRESSED;
    }
    else if (counts <= EDGE_CLEAR_MAX)
    {
        state = EDGE_CLEAR;
    }
    else if (counts >= EDGE_BROKEN_MIN)
    {
        state = EDGE_FAULT;
    }
    else
    {
        /* 2401 to 3400 is not used by the 8k2 strip */
    }

    return state;
}

void edge_init(void)
{
    uint8_t door;
    uint8_t strip;

    for (door = 0U; door < DCU_DOOR_COUNT; door++)
    {
        for (strip = 0U; strip < DCU_STRIP_COUNT; strip++)
        {
            s_edge_filt[door][strip]  = EDGE_MID_SCALE;
            s_edge_state[door][strip] = EDGE_CLEAR;
        }
        s_edge_trip[door] = false;
    }
}

/*---------------------------------------------------------------------------
 * Called every system tick, before door_tick()
 *---------------------------------------------------------------------------*/
void edge_tick(void)
{
    uint8_t      door;
    uint8_t      strip;
    uint16_t     raw;
    edge_state_t now;

    for (door = 0U; door < DCU_DOOR_COUNT; door++)
    {
        for (strip = 0U; strip < DCU_STRIP_COUNT; strip++)
        {
            raw = edge_convert(s_edge_chan[door][strip]);
            s_edge_filt[door][strip] = edge_filter(s_edge_filt[door][strip], raw);
            now = edge_classify(s_edge_filt[door][strip]);

            if (now != EDGE_CLEAR)
            {
                s_edge_trip[door] = true;
            }

            if ((now == EDGE_FAULT) && (s_edge_state[door][strip] != EDGE_FAULT))
            {
                dcu_fault_raise(DCU_FLT_EDGE);
            }

            s_edge_state[door][strip] = now;
        }
    }
}

/*---------------------------------------------------------------------------
 * Last state of one strip. An unknown door or strip reads as a fault.
 *---------------------------------------------------------------------------*/
edge_state_t edge_read(uint8_t door, uint8_t leaf)
{
    edge_state_t state = EDGE_FAULT;

    if ((door < DCU_DOOR_COUNT) && (leaf < DCU_STRIP_COUNT))
    {
        state = s_edge_state[door][leaf];
    }

    return state;
}

/*---------------------------------------------------------------------------
 * Return the trip latch for one door and clear it
 *---------------------------------------------------------------------------*/
bool edge_take_trip(uint8_t door)
{
    bool trip = true;

    if (door < DCU_DOOR_COUNT)
    {
        trip = s_edge_trip[door];
        s_edge_trip[door] = false;
    }

    return trip;
}
