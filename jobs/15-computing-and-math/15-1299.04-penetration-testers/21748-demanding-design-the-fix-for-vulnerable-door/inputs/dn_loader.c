/*
 * dn_loader.c - MeadowLine door node loader
 * Shuttle Meadow Controls, Inc.
 *
 * One source for all node boards. Build with -DHW_REV=1, 2 or 3.
 * Loader version 1.7 is in every DN-1, DN-2 and DN-3 shipped. It has not
 * changed since DN-3 support went in.
 *
 * 2013-06-03  WA   first release, DN-1
 * 2014-11-18  WA   relay state kept through a load, customers complained of
 *                  doors clicking open overnight
 * 2016-08-22  WA   service listen after reset, so a node with a bad app can be
 *                  recovered without opening the wall (RMA 16-0311)
 * 2017-05-09  TT   DN-2
 * 2021-02-26  TT   DN-3
 */
#include <stdint.h>
#include <string.h>
#include "board.h"
#include "bus.h"
#include "flash.h"
#include "crc.h"

#define LOADER_VER        0x0107

#if   HW_REV == 1
  #define APP_BASE        0x00001000u     /* pages 4..61  */
  #define APP_END         0x0000F800u
  #define PAGE_SIZE       1024u
#elif HW_REV == 2
  #define APP_BASE        0x00002000u     /* pages 8..123 */
  #define APP_END         0x0001F000u
  #define PAGE_SIZE       1024u
#elif HW_REV == 3
  #define APP_BASE        0x00004000u     /* bank 1 only  */
  #define APP_END         0x0001F000u
  #define PAGE_SIZE       2048u
#else
  #error "HW_REV"
#endif

#define APP_HDR_MAGIC     0x4D4C4150u     /* "MLAP" */
#define BOOT_REQ          0xB007u
#define LISTEN_MS         3000u
#define IDLE_MS           3000u
#define BLOCK             48u

#define CMD_BOOT_ENTER    0x4F
#define CMD_BOOT_START    0x50
#define CMD_BOOT_DATA     0x51
#define CMD_BOOT_END      0x52
#define RSP_ACK           0x90
#define RSP_NAK           0x91

typedef struct {
    uint32_t magic;
    uint16_t hw;                /* 1, 2, 3                      */
    uint16_t ver;               /* 0x0402 = 4.0.2               */
    uint32_t len;               /* bytes following the header   */
    uint32_t crc;               /* CRC-32 of those bytes        */
} app_hdr_t;

static const node_cfg_t *cfg = (const node_cfg_t *)CFG_BASE;
static app_hdr_t hdr;
static uint32_t  wr;            /* next write offset from APP_BASE */

/* ------------------------------------------------------------------ */

static void ack(uint8_t seq, uint8_t code)
{
    bus_send(cfg->addr, seq, RSP_ACK, &code, 1);
}

static void nak(uint8_t seq, uint8_t code)
{
    bus_send(cfg->addr, seq, RSP_NAK, &code, 1);
}

/* The app writes the relay state to the backup register each time it moves
 * the lock. Backup registers hold as long as the 12 V supply is up. */
static void relay_restore(void)
{
    uint16_t s = BKP->LOCK_STATE;

    gpio_output(PIN_LOCK_RELAY);
    if ((s & 0xFF00u) == 0xA500u)
        gpio_write(PIN_LOCK_RELAY, s & 1u);
    else
        gpio_write(PIN_LOCK_RELAY, 0);
}

static int app_ok(void)
{
    const app_hdr_t *h = (const app_hdr_t *)APP_BASE;

    if (h->magic != APP_HDR_MAGIC)
        return 0;
    if (h->len == 0 || h->len > APP_END - APP_BASE - sizeof *h)
        return 0;
    return crc32((const uint8_t *)(APP_BASE + sizeof *h), h->len) == h->crc;
}

static void jump_app(void)
{
    const uint32_t *v = (const uint32_t *)(APP_BASE + 0x100);

    bus_deinit();
    irq_disable_all();
    vector_base(APP_BASE + 0x100);
    set_msp(v[0]);
    ((void (*)(void))v[1])();
}

static int for_me(const frame_t *f)
{
    return f->addr == cfg->addr || f->addr == BUS_BROADCAST;
}

/* ------------------------------------------------------------------ */

static int do_start(const frame_t *f)
{
    uint32_t a;

    if (f->len != sizeof hdr)
        return 0;
    memcpy(&hdr, f->data, sizeof hdr);
    if (hdr.magic != APP_HDR_MAGIC)
        return 0;
    if (hdr.len == 0 || hdr.len > APP_END - APP_BASE - sizeof hdr)
        return 0;

    flash_unlock();
    for (a = APP_BASE; a < APP_END; a += PAGE_SIZE) {
        flash_erase_page(a);
        wdt_kick();
    }
    wr = sizeof hdr;
    return 1;
}

static int do_data(const frame_t *f)
{
    uint16_t blk;

    if (f->len < 3)
        return 0;
    blk = (uint16_t)(f->data[0] | (f->data[1] << 8));
    if (sizeof hdr + (uint32_t)blk * BLOCK != wr)
        return 0;                               /* out of order, host resends */
    if (wr + (f->len - 2u) > APP_END - APP_BASE)
        return 0;
    flash_program(APP_BASE + wr, &f->data[2], f->len - 2u);
    wr += f->len - 2u;
    return 1;
}

static int do_end(void)
{
    if (crc32((const uint8_t *)(APP_BASE + sizeof hdr), hdr.len) != hdr.crc)
        return 0;
    flash_program(APP_BASE, (const uint8_t *)&hdr, sizeof hdr);
    flash_lock();
    return 1;
}

static void load_loop(void)
{
    frame_t  f;
    uint32_t last = tick_ms();

    for (;;) {
        wdt_kick();
        led_toggle_every(125);

        if (!bus_receive(&f)) {
            if (tick_ms() - last > IDLE_MS && app_ok())
                return;                         /* host went away, app intact */
            continue;
        }
        if (!for_me(&f))
            continue;
        last = tick_ms();

        switch (f.cmd) {
        case CMD_BOOT_ENTER:
            if (f.addr != BUS_BROADCAST)
                ack(f.seq, 0);
            break;
        case CMD_BOOT_START:
            do_start(&f) ? ack(f.seq, 0) : nak(f.seq, 1);
            break;
        case CMD_BOOT_DATA:
            do_data(&f) ? ack(f.seq, 0) : nak(f.seq, 2);
            break;
        case CMD_BOOT_END:
            if (do_end()) {
                ack(f.seq, 0);
                bus_flush();
                return;
            }
            nak(f.seq, 3);
            break;
        default:
            break;                              /* not a loader command */
        }
    }
}

/* ------------------------------------------------------------------ */

int main(void)
{
    frame_t  f;
    uint32_t t0;

    clock_init();
    wdt_init(2000);
    tick_init();
    relay_restore();
    bus_init(cfg->baud);
    led_init();

    if (BKP->BOOT_FLAG == BOOT_REQ || !app_ok()) {
        BKP->BOOT_FLAG = 0;
        load_loop();
    } else {
        t0 = tick_ms();
        while (tick_ms() - t0 < LISTEN_MS) {
            wdt_kick();
            if (bus_receive(&f) && for_me(&f) && f.cmd == CMD_BOOT_ENTER) {
                load_loop();
                break;
            }
        }
    }

    while (!app_ok())
        load_loop();

    jump_app();
    return 0;
}
