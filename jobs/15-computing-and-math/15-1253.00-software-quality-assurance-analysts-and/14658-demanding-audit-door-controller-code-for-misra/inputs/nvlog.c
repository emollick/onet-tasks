/*---------------------------------------------------------------------------
 * Passyunk Motion Controls, Inc.                     Philadelphia, PA
 * DCU-40 Door Control Unit firmware
 *
 * File:     nvlog.c         Rev 44      2026-03-31   P. Robertson
 * Purpose:  Event log in serial FRAM, with a working copy in RAM.
 *
 * 2026-03-31  PR  Rev 44  oldest event dropped when full, was stop-on-full
 *                         (PR-1187)
 * 2026-03-27  PR  Rev 43  memcpy result, loop bounds tidied
 * 2026-03-26  PR  Rev 42  door phases no longer logged, bytes 12-13 spare
 * 2026-02-19  PR  Rev 41  time stamp widened to 32 bits
 *
 * Record layout, 16 bytes:
 *    0      fault code
 *    1      sequence number, low byte
 *    2-3    parameter, high byte first
 *    4-7    time since power-up in ms, high byte first
 *    8-9    log count when written, high byte first
 *   10-11   fault bits, high byte first
 *   12-13   spare, FF
 *   14-15   CRC-16 over bytes 0 to 13, high byte first
 *
 * FRAM map:  0-1 format mark, 2-3 record count, 16 onward records
 *---------------------------------------------------------------------------*/
#include <string.h>
#include "dcu_hw.h"
#include "dcu_api.h"

#define NVLOG_MARK         (0x5A03U)
#define NVLOG_ADDR_MARK    (0U)
#define NVLOG_ADDR_COUNT   (2U)
#define NVLOG_ADDR_RECS    (16U)

#define NVLOG_REC_LEN      (16U)
#define NVLOG_DEPTH        (64U)
#define NVLOG_SPARE        (0xFFU)

#define CRC_START          (0xFFFFU)
#define CRC_POLY           (0x1021U)
#define CRC_TOP_BIT        (0x8000U)

#define FRAM_POLL_MAX      (400U)

static uint8_t  s_log[NVLOG_DEPTH][NVLOG_REC_LEN];
static uint16_t s_log_count;
static uint16_t s_log_seq;

/*---------------------------------------------------------------------------
 * FRAM access, one byte at a time
 *---------------------------------------------------------------------------*/
static bool fram_wait(void)
{
    uint16_t polls = 0U;
    uint16_t stat  = HW_FRAM_STAT;

    while (((stat & HW_FRAM_BUSY) != 0U) && (polls < FRAM_POLL_MAX))
    {
        stat = HW_FRAM_STAT;
        polls++;
    }

    return ((stat & (HW_FRAM_BUSY | HW_FRAM_ERROR)) == 0U);
}

static bool fram_write(uint16_t addr, uint8_t value)
{
    HW_FRAM_ADDR = addr;
    HW_FRAM_DATA = value;
    HW_FRAM_CMD  = HW_FRAM_WRITE;

    return fram_wait();
}

static bool fram_read(uint16_t addr, uint8_t *value)
{
    bool ok;

    HW_FRAM_ADDR = addr;
    HW_FRAM_CMD  = HW_FRAM_READ;
    ok = fram_wait();
    *value = (uint8_t)(HW_FRAM_DATA & 0xFFU);

    return ok;
}

static bool fram_write16(uint16_t addr, uint16_t value)
{
    bool ok_hi = fram_write(addr, (uint8_t)(value >> 8U));
    bool ok_lo = fram_write(addr + 1U, (uint8_t)(value & 0xFFU));

    return (ok_hi && ok_lo);
}

static bool fram_read16(uint16_t addr, uint16_t *value)
{
    uint8_t hi = 0U;
    uint8_t lo = 0U;
    bool ok_hi = fram_read(addr, &hi);
    bool ok_lo = fram_read(addr + 1U, &lo);

    *value = (uint16_t)((uint16_t)hi << 8U) | lo;

    return (ok_hi && ok_lo);
}

/*---------------------------------------------------------------------------
 * CRC-16 for one record, used when a record is written and when it is read
 * back at power-up
 *---------------------------------------------------------------------------*/
static uint16_t nvlog_crc(const uint8_t rec[NVLOG_REC_LEN])
{
    uint16_t crc = CRC_START;
    uint16_t i;
    uint16_t shift;

    for (i = 0U; i < sizeof(rec); i++)
    {
        crc ^= (uint16_t)((uint16_t)rec[i] << 8U);

        for (shift = 0U; shift < 8U; shift++)
        {
            if ((crc & CRC_TOP_BIT) != 0U)
            {
                crc = (uint16_t)(crc << 1U) ^ CRC_POLY;
            }
            else
            {
                crc = (uint16_t)(crc << 1U);
            }
        }
    }

    return crc;
}

/*---------------------------------------------------------------------------
 * Build one record, CRC included
 *---------------------------------------------------------------------------*/
static void nvlog_pack(uint8_t rec[NVLOG_REC_LEN], uint8_t code, uint16_t param)
{
    uint32_t now = dcu_time_ms();
    uint16_t crc;

    rec[0]  = code;
    rec[1]  = (uint8_t)(s_log_seq & 0xFFU);
    rec[2]  = param >> 8U;
    rec[3]  = param & 0xFFU;
    rec[4]  = (uint8_t)(now >> 24U);
    rec[5]  = (uint8_t)((now >> 16U) & 0xFFU);
    rec[6]  = (uint8_t)((now >> 8U) & 0xFFU);
    rec[7]  = (uint8_t)(now & 0xFFU);
    rec[8]  = (uint8_t)(s_log_count >> 8U);
    rec[9]  = (uint8_t)(s_log_count & 0xFFU);
    rec[10] = (uint8_t)(g_fault_bits >> 8U);
    rec[11] = (uint8_t)(g_fault_bits & 0xFFU);
    rec[12] = NVLOG_SPARE;
    rec[13] = NVLOG_SPARE;

    crc = nvlog_crc(rec);
    rec[14] = (uint8_t)(crc >> 8U);
    rec[15] = (uint8_t)(crc & 0xFFU);
}

static uint16_t nvlog_slot_addr(uint16_t slot)
{
    return (NVLOG_ADDR_RECS + (slot * NVLOG_REC_LEN));
}

/*---------------------------------------------------------------------------
 * Put one record in a slot, in RAM and in FRAM
 *---------------------------------------------------------------------------*/
static bool nvlog_store(uint16_t slot, uint8_t rec[NVLOG_REC_LEN])
{
    uint16_t addr = nvlog_slot_addr(slot);
    uint16_t i;
    bool     ok   = true;
    bool     done;

    (void)memcpy(&s_log[slot][0], &rec[0], NVLOG_REC_LEN);

    for (i = 0U; i < NVLOG_REC_LEN; i++)
    {
        done = fram_write(addr + i, rec[i]);
        ok   = ok && done;
    }

    return ok;
}

/*---------------------------------------------------------------------------
 * Log full: move every record down one slot so the oldest is lost, and bring
 * FRAM into line with RAM
 *---------------------------------------------------------------------------*/
static bool nvlog_drop_oldest(void)
{
    uint16_t slot;
    uint16_t i;
    bool     ok = true;
    bool     done;

    (void)memcpy(&s_log[0], &s_log[1], sizeof(s_log) - sizeof(s_log[0]));
    s_log_count = NVLOG_DEPTH - 1U;

    for (slot = 0U; slot < s_log_count; slot++)
    {
        for (i = 0U; i < NVLOG_REC_LEN; i++)
        {
            done = fram_write(nvlog_slot_addr(slot) + i, s_log[slot][i]);
            ok   = ok && done;
        }
    }

    return ok;
}

/*---------------------------------------------------------------------------
 * Read one record from FRAM into RAM. Returns false if the CRC is wrong.
 *---------------------------------------------------------------------------*/
static bool nvlog_load(uint16_t slot)
{
    uint16_t addr = nvlog_slot_addr(slot);
    uint16_t i;
    uint16_t stored;
    uint16_t actual;
    bool     ok   = true;
    bool     done;

    for (i = 0U; i < NVLOG_REC_LEN; i++)
    {
        done = fram_read(addr++, &s_log[slot][i]);
        ok   = ok && done;
    }

    stored = (uint16_t)((uint16_t)s_log[slot][14] << 8U) | s_log[slot][15];
    actual = nvlog_crc(&s_log[slot][0]);

    return (ok && (stored == actual));
}

/*---------------------------------------------------------------------------
 * Power-up. A log with a different format mark is started afresh.
 *---------------------------------------------------------------------------*/
void nvlog_init(void)
{
    uint16_t mark   = 0U;
    uint16_t stored = 0U;
    uint16_t slot   = 0U;
    bool     ok     = fram_read16(NVLOG_ADDR_MARK, &mark);
    bool     good   = true;

    s_log_count = 0U;
    s_log_seq   = 0U;

    if (ok && (mark == NVLOG_MARK))
    {
        ok = fram_read16(NVLOG_ADDR_COUNT, &stored);

        if (stored > NVLOG_DEPTH)
        {
            stored = NVLOG_DEPTH;
        }

        while ((slot < stored) && good)
        {
            good = nvlog_load(slot);

            if (good)
            {
                s_log_seq = (uint16_t)s_log[slot][1] + 1U;
                slot++;
            }
        }

        s_log_count = slot;         /* keep what reads back correctly */
    }
    else
    {
        ok = fram_write16(NVLOG_ADDR_MARK, NVLOG_MARK);
    }

    if ((!ok) || (!good))
    {
        dcu_fault_raise(DCU_FLT_NVM);
    }
}

/*---------------------------------------------------------------------------
 * Add one event. Returns false if it could not be stored.
 *---------------------------------------------------------------------------*/
bool nvlog_append(uint8_t code, uint16_t param)
{
    uint8_t rec[NVLOG_REC_LEN];
    bool    ok_drop  = true;
    bool    ok_rec;
    bool    ok_count;

    if (s_log_count >= NVLOG_DEPTH)
    {
        ok_drop = nvlog_drop_oldest();
    }

    nvlog_pack(rec, code, param);
    ok_rec = nvlog_store(s_log_count, rec);
    s_log_seq++;
    s_log_count++;
    ok_count = fram_write16(NVLOG_ADDR_COUNT, s_log_count);

    if ((!ok_drop) || (!ok_rec) || (!ok_count))
    {
        dcu_fault_raise(DCU_FLT_NVM);
    }

    return (ok_drop && ok_rec && ok_count);
}

uint16_t nvlog_count(void)
{
    return s_log_count;
}
