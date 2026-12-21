/* ------------------------------------------------------------------------
 * link.c  -  CD-2 cab display, LNK-CD2 rev 1. 19200 8N1, half duplex
 *
 * The frame goes out from interrupts. The line is let go in the transmit
 * complete interrupt, after the last stop bit. 1.8 waited a fixed 12 ms, and
 * its frame took 15.6 ms when the words LOW FOAM were in it (SR-2448).
 * --------------------------------------------------------------------- */
#include "fp6.h"

#define N_STATUS 24u
#define TX_LEN   (N_STATUS + 5u)
#define RX_LEN   8u
#define QUIET_MS 2000u                 /* DSP-2                            */

static uint8_t  tx[TX_LEN];
static volatile uint8_t  tx_i, tx_n;
static uint8_t  rx[RX_LEN];
static volatile uint8_t  rx_i;         /* RX_LEN = full, main loop owns it */
static volatile uint32_t rx_ms;

static uint8_t  seq, key_count;
static bool     have_count, seen;
static uint32_t ok_ms;

uint16_t crc16(uint16_t c, uint8_t b)
{
    uint8_t i;
    c ^= b;
    for (i = 0; i < 8; i++) c = (c & 1u) ? (uint16_t)((c >> 1) ^ 0xA001u) : (uint16_t)(c >> 1);
    return c;
}

void app_isr_dre(void)
{
    if (tx_i < tx_n) hal_uart_put(tx[tx_i++]);
    if (tx_i >= tx_n) hal_uart_dre_irq(false);
}

void app_isr_txc(void)
{
    if (tx_i >= tx_n) { hal_rs485_de(false); tx_n = tx_i = 0; }
}

void app_isr_rx(uint8_t b)
{
    uint32_t now = app_ms();
    if (rx_i >= RX_LEN) return;
    if (rx_i && now - rx_ms > 3u) rx_i = 0;        /* gap ends a frame     */
    rx_ms = now;
    if (rx_i == 0 && b != 0xA5u) return;
    rx[rx_i++] = b;
}

void link_init(void) { hal_rs485_de(false); }

void link_abort(void)
{
    hal_uart_dre_irq(false);
    hal_rs485_de(false);
    tx_i = tx_n = 0;
}

static uint8_t *p32(uint8_t *p, uint32_t v) { uint8_t i; for (i = 0; i < 4; i++) { *p++ = (uint8_t)v; v >>= 8; } return p; }

void link_send(uint16_t flags, uint16_t vbat_mv)
{
    uint8_t *p = tx, i, s;
    uint16_t v, c = 0xFFFFu;

    if (tx_n) return;                  /* last one still going: cannot be  */
    *p++ = 0xA5; *p++ = N_STATUS; *p++ = 0x10;
    v = (uint16_t)((meter_flow() + 5u) / 10u);
    *p++ = (uint8_t)v; *p++ = (uint8_t)(v >> 8);
    *p++ = g_tot.ratio;
    *p++ = g_tot.foam_on ? pump_delivered() : 0;
    p = p32(p, (g_tot.life_w - g_tot.trip_w0) / 10u);
    p = p32(p, g_tot.life_f - g_tot.trip_f0);
    p = p32(p, g_tot.life_w / 10u);
    p = p32(p, g_tot.life_f);
    *p++ = (uint8_t)flags; *p++ = (uint8_t)(flags >> 8);
    v = (uint16_t)((vbat_mv + 50u) / 100u);
    *p++ = (uint8_t)(v > 255u ? 255u : v);
    *p++ = ++seq;
    for (i = 0; i < TX_LEN - 2u; i++) c = crc16(c, tx[i]);
    *p++ = (uint8_t)c; *p = (uint8_t)(c >> 8);

    s = hal_irq_save();
    rx_i = 0;
    tx_i = 0; tx_n = TX_LEN;
    hal_rs485_de(true);
    hal_irq_restore(s);
    hal_uart_dre_irq(true);
}

/* Every reply repeats the last key and its count. A change of count is one
 * press. The first reply after a restart, or after the display has been away,
 * only tells us where the count stands.                                   */
uint8_t link_key(void)
{
    uint8_t i, k = 0;
    uint16_t c = 0xFFFFu;

    if (!link_ok()) have_count = false;
    if (rx_i < RX_LEN) return 0;
    for (i = 0; i < RX_LEN - 2u; i++) c = crc16(c, rx[i]);
    if (rx[1] == 3u && rx[2] == 0x20u && rx[5] == seq &&
        rx[6] == (uint8_t)c && rx[7] == (uint8_t)(c >> 8)) {
        if (have_count && rx[4] != key_count) k = rx[3];
        key_count = rx[4];
        have_count = seen = true;
        ok_ms = app_ms();
    }
    rx_i = 0;
    return k;
}

bool link_ok(void) { return app_ms() - ok_ms < QUIET_MS && (seen || app_ms() < QUIET_MS); }
