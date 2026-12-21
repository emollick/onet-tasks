/* ------------------------------------------------------------------------
 * store.c  -  totals and settings in EEPROM
 *
 * A ring of 39 slots from 0x020 up. 1.8's bytes at 0x000-0x01F are read once
 * on the first start and never written, so worn cells there do not matter and
 * a unit can go back to 1.8. Each slot is complete in itself:
 *
 *    0  seq       4   counts up, highest good slot wins
 *    4  trip_w0   4  }
 *    8  trip_f0   4  } written ahead of time
 *   12  version   1  }
 *   13  life_w    4  }
 *   17  life_f    4  } written when saving: 11 bytes, 1.8 ms each
 *   21  state     1  }  ratio | foam_on<<4 | totals_check<<5 | default<<6
 *   22  crc       2  }  CRC-16 over bytes 0-21
 *   24  resume    1     RESUME_TAG = power dipped for an engine start
 *
 * An erase takes as long as a write, and the hold-up capacitor has no time for
 * both, so two slots are always kept erased with their first 13 bytes already
 * in. A routine save may use one, the other is for PFAIL. A save that is cut
 * off fails its CRC and the one before it still stands.
 * --------------------------------------------------------------------- */
#include "fp6.h"

#define BASE       0x020u
#define SLOT       25u
#define NSLOT      39u                 /* 0x020-0x3EE                      */
#define VERSION    0x20u
#define P_VER      12u
#define P_DYN      13u
#define P_STATE    21u
#define P_CRC      22u
#define P_TAG      24u
#define RESUME_TAG 0x5Cu

/* limits from MEM-4, used to throw out impossible 1.8 figures             */
#define MAX_W      2000000000UL        /* 20,000,000 gal in 0.01 gal       */
#define MAX_F      500000000UL         /* 500,000 L in mL                  */

totals_t g_tot;

enum { IDLE, ERASE, HEAD, SAVE };
static uint8_t  op, pos, slot;         /* what is going on, and where      */
static uint32_t seq;                   /* for the slot being made ready    */
static uint8_t  img[P_TAG];            /* what the slot is meant to hold   */

static uint8_t  rdy[3];                /* slots ready to take a save       */
static uint8_t  nrdy;
static bool     stale;                 /* rdy[0] has the old trip figures  */
static uint8_t  next;                  /* next slot to make ready          */
static bool     want, pf;
static uint8_t  last = 0xFF;           /* slot last saved                  */

static uint16_t addr(uint8_t s, uint8_t p) { return (uint16_t)(BASE + (uint16_t)s * SLOT + p); }
static uint8_t  after(uint8_t s) { return (uint8_t)(s + 1u < NSLOT ? s + 1u : 0u); }

static void     put32(uint8_t *p, uint32_t v) { uint8_t i; for (i = 0; i < 4; i++) { p[i] = (uint8_t)v; v >>= 8; } }
static uint32_t get32(const uint8_t *p) { return p[0] | (uint32_t)p[1] << 8 | (uint32_t)p[2] << 16 | (uint32_t)p[3] << 24; }

static uint16_t img_crc(void)
{
    uint16_t c = 0xFFFFu;
    uint8_t i;
    for (i = 0; i < P_CRC; i++) c = crc16(c, img[i]);
    return c;
}

/* ---- saving ---------------------------------------------------------- */
static void begin_ready(void)
{
    slot = next;
    put32(img, seq);
    put32(img + 4, g_tot.trip_w0);
    put32(img + 8, g_tot.trip_f0);
    img[P_VER] = VERSION;
    op = ERASE; pos = 0;
}

static void begin_save(void)
{
    uint8_t i;
    uint16_t c;
    slot = rdy[0];
    rdy[0] = rdy[1]; rdy[1] = rdy[2]; nrdy--;
    /* The CRC has to match what is in the cells, so read the head back.   */
    for (i = 0; i < P_DYN; i++) img[i] = hal_ee_read(addr(slot, i));
    put32(img + P_DYN, g_tot.life_w);
    put32(img + P_DYN + 4, g_tot.life_f);
    img[P_STATE] = (uint8_t)(g_tot.ratio | g_tot.foam_on << 4 | g_tot.totals_check << 5 | g_tot.mem_default << 6);
    c = img_crc();
    img[P_CRC] = (uint8_t)c; img[P_CRC + 1] = (uint8_t)(c >> 8);
    op = SAVE; pos = P_DYN;
    want = false;
}

static bool same(uint8_t from, uint8_t to)
{
    for (; from < to; from++) if (hal_ee_read(addr(slot, from)) != img[from]) return false;
    return true;
}

/* One step: start at most one byte. Never waits.                          */
void store_poll(void)
{
    if (hal_ee_busy()) return;

    switch (op) {
    case ERASE:
        /* The state byte goes first: from then on the old record is refused
         * whatever its CRC says. Cells already blank are skipped.         */
        while (pos < SLOT) {
            uint16_t a = addr(slot, (uint8_t)((pos + P_STATE) % SLOT));
            pos++;
            if (hal_ee_read(a) != 0xFF) { hal_ee_start(a, 0xFF, EE_ERASE_ONLY); return; }
        }
        op = HEAD; pos = 0;
        return;
    case HEAD:
        if (pos < P_DYN) { hal_ee_start(addr(slot, pos), img[pos], EE_WRITE_ONLY); pos++; return; }
        op = IDLE;
        next = after(next);
        if (!same(0, P_DYN)) return;   /* worn cell: leave this slot out   */
        for (pos = P_DYN; pos < SLOT; pos++) if (hal_ee_read(addr(slot, pos)) != 0xFF) return;
        rdy[nrdy++] = slot;
        seq++;
        return;
    case SAVE:
        if (pos < P_TAG) { hal_ee_start(addr(slot, pos), img[pos], EE_WRITE_ONLY); pos++; return; }
        op = IDLE;
        if (same(0, P_TAG)) last = slot;
        else want = true;              /* did not take: use another slot   */
        return;
    default:
        break;
    }

    if (stale && nrdy == 3) {          /* new trip figures are in two slots */
        rdy[0] = rdy[1]; rdy[1] = rdy[2]; nrdy = 2;
        stale = false;
        want = true;
        return;
    }
    if (want && nrdy && (pf || (nrdy == 2 && !stale))) { begin_save(); return; }
    if (nrdy < (stale ? 3 : 2)) begin_ready();
}

void store_request(void) { want = true; }
bool store_idle(void)    { return op != SAVE && !want && !hal_ee_busy(); }

/* The trip figures are in the part written ahead, so both ready slots are
 * out of date. Keep one as cover for a power loss in the next 0.2 s (it would
 * save the totals right and lose only the key press) while two new ones are
 * made, then save.                                                        */
void store_trip_reset(void)
{
    if (op == ERASE || op == HEAD) op = IDLE;      /* start that slot again */
    if (nrdy > 1) nrdy = 1;
    stale = nrdy != 0;
    if (!stale) want = true;
}

void store_pfail(void)
{
    pf = true;
    /* A slot half made ready is dropped. A save half done is dropped too if
     * there is a ready slot for newer figures; if not it is let finish.   */
    if (op == ERASE || op == HEAD || (op == SAVE && nrdy)) op = IDLE;
    want = true;
}

void store_pfail_end(void) { pf = false; }

void store_mark_resume(void)
{
    if (last != 0xFF && !hal_ee_busy()) hal_ee_start(addr(last, P_TAG), RESUME_TAG, EE_WRITE_ONLY);
}

/* ---- loading --------------------------------------------------------- */
/* Reasons to doubt a 1.8 figure that looks all right, and star it (MEM-3):
 *   life water  from 32,768 gal one pulse, 1/58 gal, no longer fits a float.
 *               9 % slow to 262,144, 81 % fast to 524,288, then stopped.
 *               262144 here instead would star only the badly wrong ones.
 *   life foam   from 2,097,152 mL likewise, 5 % fast, 16 % slow past 8.4 M
 *   hours       at a save every 10 s, 277 hours of water is 100,000 writes
 *               on the same cells (unit 023)                              */
#define DOUBT_GAL  32768UL
#define DOUBT_ML   2097152UL
#define DOUBT_HRS  277u

/* 1.8 float at address a, times scale, to a whole number. Returns false for
 * anything that cannot be a total: negative, infinite, NaN or over max.   */
static bool float18(uint16_t a, uint8_t scale, uint32_t max, uint32_t *out)
{
    uint8_t b[4], i;
    uint32_t m;
    int16_t e;
    for (i = 0; i < 4; i++) b[i] = hal_ee_read((uint16_t)(a + i));
    *out = 0;
    m = get32(b);
    e = (int16_t)((m >> 23) & 0xFFu);
    if (e == 0) return (m & 0x7FFFFFFFUL) == 0;
    if (m & 0x80000000UL || e == 255) return false;
    m = ((m & 0x7FFFFFUL) | 0x800000UL) * scale;   /* under 2^31 for scale 100 */
    e = (int16_t)(e - 150);
    if (e > 0) {
        if (e > 8 || m > (max >> e)) return false;
        m <<= e;
    } else if (e < 0) {
        if (e < -31) return true;
        m = (m + (1UL << (-e - 1))) >> -e;
    }
    if (m > max) return false;
    *out = m;
    return true;
}

/* 1.8 map: ratio 0x00, life gal 0x04, life mL 0x08, trip gal 0x0C, trip mL
 * 0x10, hours 0x14, 0x5A at 0x1F. All floats.                             */
static bool import18(void)
{
    uint32_t tw, tf, hrs;
    bool good, trip;

    if (hal_ee_read(0x1F) != 0x5A) return false;
    g_tot.ratio = hal_ee_read(0x00);
    if (g_tot.ratio < RATIO_MIN || g_tot.ratio > RATIO_MAX) {
        g_tot.ratio = RATIO_DEFAULT;
        g_tot.mem_default = true;
    }
    good  = float18(0x04, 100, MAX_W, &g_tot.life_w);
    good &= float18(0x08, 1,   MAX_F, &g_tot.life_f);
    trip  = float18(0x0C, 100, MAX_W, &tw);
    trip &= float18(0x10, 1,   MAX_F, &tf);
    g_tot.trip_w0 = g_tot.life_w - tw;
    g_tot.trip_f0 = g_tot.life_f - tf;
    if (!good || !trip) g_tot.mem_default = true;  /* zeroed, say so       */

    if (!float18(0x14, 1, 1000000UL, &hrs)) hrs = 0xFFFFUL;
    g_tot.totals_check = !good || g_tot.life_w >= DOUBT_GAL * 100u || g_tot.life_f >= DOUBT_ML || hrs >= DOUBT_HRS;
    return true;
}

/* A slot made ready but never used has a good head and blanks after it. One
 * in 65,536 of those would pass the CRC by luck, and a unit makes more than
 * that in its life, so a blank or impossible state byte is refused first. */
static bool img_good(void)
{
    uint8_t r = img[P_STATE] & 0x0Fu;
    return img[P_VER] == VERSION && !(img[P_STATE] & 0x80u) && r >= RATIO_MIN && r <= RATIO_MAX &&
           img_crc() == (img[P_CRC] | (uint16_t)img[P_CRC + 1] << 8);
}

uint8_t store_load(bool *resume)
{
    uint8_t s, i, best = 0xFF, r = STORE_OK;
    uint32_t n, top = 0;

    for (s = 0; s < NSLOT; s++) {
        for (i = 0; i < P_TAG; i++) img[i] = hal_ee_read(addr(s, i));
        if (!img_good()) continue;
        n = get32(img);
        if (best == 0xFF || n > top) { best = s; top = n; }
        hal_wdt_kick();
    }
    *resume = false;
    if (best != 0xFF) {
        for (i = 0; i < P_TAG; i++) img[i] = hal_ee_read(addr(best, i));
        g_tot.trip_w0 = get32(img + 4);
        g_tot.trip_f0 = get32(img + 8);
        g_tot.life_w  = get32(img + P_DYN);
        g_tot.life_f  = get32(img + P_DYN + 4);
        g_tot.ratio   = img[P_STATE] & 0x0Fu;
        g_tot.foam_on      = img[P_STATE] >> 4 & 1u;
        g_tot.totals_check = img[P_STATE] >> 5 & 1u;
        g_tot.mem_default  = img[P_STATE] >> 6 & 1u;
        *resume = hal_ee_read(addr(best, P_TAG)) == RESUME_TAG;
        next = after(best);
        seq  = top + 1;
        last = best;
    } else {
        g_tot.ratio = RATIO_DEFAULT;
        g_tot.foam_on = false;
        next = 0; seq = 1;
        if (import18()) r = STORE_V18;
        else { r = STORE_EMPTY; g_tot.mem_default = true; }
        want = true;                   /* 1.8 stays readable until this    */
    }                                  /* save is good, so a power cut here
                                          only means importing again       */
    op = IDLE;
    return r;
}
