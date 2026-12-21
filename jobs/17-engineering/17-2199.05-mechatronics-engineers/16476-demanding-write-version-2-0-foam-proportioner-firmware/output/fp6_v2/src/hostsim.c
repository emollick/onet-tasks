/* ------------------------------------------------------------------------
 * hostsim.c  -  FP-6 plant model for the PC
 * Boxelder Skid & Pump, Inc.                        E. Gibson   2026-01-29
 *
 * Stands in for hal_avr.c. Water, flow sensor, pump, battery, hold-up cap,
 * EEPROM and a CD-2 display. Time moves when the application calls a hal_
 * function or returns from app_loop(), and that is when interrupts get in.
 * It is a plant model, not an AVR emulator. Typical values throughout.
 *
 *   ./fp6sim scenarios.txt <scenario> <trace.csv>
 *
 * A trace row every 0.5 s. A summary goes to the screen at the end.
 * If the board browns out the program saves itself to a .state file and
 * runs itself again, so your static variables really do come back as reset.
 * --------------------------------------------------------------------- */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <setjmp.h>
#include "hal.h"

#define T1_TICK_US   4
#define T1_WRAP_US   (65536LL * T1_TICK_US)
#define BYTE_US      521          /* 10 bits at 19200                      */
#define NEVER        (1LL << 62)

enum { V_HALL, V_PFAIL, V_CAPT, V_OVF, V_TICK, V_RX, V_DRE, V_TXC, NVEC };
enum { R_RUN, R_BOD, R_WDT };

typedef struct {
    long long t, t_end, t_boot;
    int    ev, boot, reset_bits;
    unsigned rng;
    /* plant */
    double vbat, vramp_from, vramp_to; long long vramp_t0, vramp_len;
    int    vfile_on; long long vfile_t0; char vfile[200];
    double vcap, cap_uF;
    double flow_set, flow, water_gal, fph;
    double rpm, amps, hph, foam_ml, pk_amps;
    int    chatter, stall, lowfoam, link, pulse_n;
    long long t_flow, t_flow2, t_hall;
    /* outputs */
    int    duty, rail, led, de;
    int    pf, ie, inisr, wdt_on; long long wdt_t;
    unsigned char pend[NVEC];
    uint16_t icr; long long t1_base, t_ovf;
    /* uart */
    int    ub_full, sh_busy, sh_bad, dre_en; uint8_t ub, sh; long long t_sh;
    uint8_t rxd; uint8_t dbuf[80]; int dn; long long dlast;
    uint8_t reply[16]; int rn, ri; long long t_reply;
    uint8_t kbits, kcount;
    int    fok, fbad;
    long   d_flow, d_set, d_del, d_tw, d_tf, d_lw, d_lf, d_flags;
    /* eeprom */
    uint8_t ee[1024]; unsigned wear[1024];
    long long t_ee; int ee_a, ee_m; uint8_t ee_d; int ee_clash;
    /* counting */
    int    running, starts; long long st_t[4096];
    long long t_plant, t_trace;
} sim_t;

static sim_t S;
static jmp_buf out;
static FILE *tr;

typedef struct { long long t; char cmd[20]; char a[160]; double x, y; } ev_t;
static ev_t E[400]; static int nE;
static double vf_t[6000], vf_v[6000]; static int nvf;

static const double KF[][2] = {{2.2,28.0},{3,37.6},{5,46.9},{8,52.1},{12,55.0},
    {20,57.0},{40,58.1},{80,58.6},{150,58.3},{250,58.0}};
static const double PV[][2] = {{25,0},{60,8.6},{100,9.1},{200,9.5},{400,9.6},
    {600,9.3},{700,9.0}};

static double lut(const double t[][2], int n, double x) {
    int i;
    if (x <= t[0][0]) return t[0][1];
    for (i = 1; i < n; i++)
        if (x <= t[i][0])
            return t[i-1][1] + (t[i][1]-t[i-1][1])*(x-t[i-1][0])/(t[i][0]-t[i-1][0]);
    return t[n-1][1];
}

/* ---- display ---------------------------------------------------------- */
static uint16_t crc16(const uint8_t *p, int n) {
    uint16_t c = 0xFFFF; int i;
    while (n--) { c ^= *p++; for (i = 0; i < 8; i++) c = (c & 1) ? (c >> 1) ^ 0xA001 : c >> 1; }
    return c;
}
static long le(const uint8_t *p, int n) { unsigned long v = 0; while (n--) v = (v << 8) | p[n]; return (long)v; }

static void disp_byte(uint8_t b, int bad) {
    if (S.dn && S.t - S.dlast > 3000) { S.fbad++; S.dn = 0; }
    S.dlast = S.t;
    if (bad) b ^= 0x5A;
    if (S.dn == 0 && b != 0xA5) return;
    S.dbuf[S.dn++] = b;
    if (S.dn >= 2 && (S.dbuf[1] > 64)) { S.fbad++; S.dn = 0; return; }
    if (S.dn >= 2 && S.dn == S.dbuf[1] + 5) {
        uint16_t c = crc16(S.dbuf, S.dn - 2);
        if (S.dbuf[S.dn-2] == (c & 255) && S.dbuf[S.dn-1] == (c >> 8) &&
            S.dbuf[2] == 0x10 && S.dbuf[1] == 24) {
            const uint8_t *p = S.dbuf + 3;
            S.fok++;
            S.d_flow = le(p,2); S.d_set = p[2]; S.d_del = p[3];
            S.d_tw = le(p+4,4); S.d_tf = le(p+8,4); S.d_lw = le(p+12,4);
            S.d_lf = le(p+16,4); S.d_flags = le(p+20,2);
            S.reply[0] = 0xA5; S.reply[1] = 3; S.reply[2] = 0x20;
            S.reply[3] = S.kbits; S.reply[4] = S.kcount; S.reply[5] = p[23];
            c = crc16(S.reply, 6); S.reply[6] = c & 255; S.reply[7] = c >> 8;
            S.rn = 8; S.ri = 0; S.t_reply = S.t + 3000 + BYTE_US;
        } else S.fbad++;
        S.dn = 0;
    }
}

/* ---- plant, 1 ms step ------------------------------------------------- */
static void plant(void) {
    double vin, i, va, per; int was;
    while (S.ev < nE && E[S.ev].t <= S.t) {
        ev_t *e = &E[S.ev++];
        if (!strcmp(e->cmd,"vbat"))        { S.vbat = e->x; S.vramp_len = 0; S.vfile_on = 0; }
        else if (!strcmp(e->cmd,"vramp"))  { S.vramp_from = S.vbat; S.vramp_to = e->x; S.vramp_t0 = S.t; S.vramp_len = (long long)(e->y*1000)+1; }
        else if (!strcmp(e->cmd,"vfile"))  { S.vfile_on = 1; S.vfile_t0 = S.t; }
        else if (!strcmp(e->cmd,"flow"))   S.flow_set = e->x;
        else if (!strcmp(e->cmd,"chatter"))S.chatter = (int)e->x;
        else if (!strcmp(e->cmd,"stall"))  S.stall = (int)e->x;
        else if (!strcmp(e->cmd,"lowfoam"))S.lowfoam = (int)e->x;
        else if (!strcmp(e->cmd,"link"))   S.link = (int)e->x;
        else if (!strcmp(e->cmd,"key")) {
            S.kbits = !strncmp(e->a,"FOAM",4) ? 1 : !strncmp(e->a,"UP",2) ? 2 : !strncmp(e->a,"DOWN",4) ? 4 : 8;
            S.kcount++;
        }
    }
    if (S.vfile_on && nvf) {
        double tm = (S.t - S.vfile_t0) / 1000.0; int k = (int)tm;
        if (k >= nvf) { S.vfile_on = 0; S.vbat = vf_v[nvf-1]; } else S.vbat = vf_v[k];
    } else if (S.vramp_len) {
        double f = (double)(S.t - S.vramp_t0) / S.vramp_len;
        if (f >= 1) { S.vbat = S.vramp_to; S.vramp_len = 0; } else S.vbat = S.vramp_from + f*(S.vramp_to-S.vramp_from);
    }
    /* hold-up cap behind D3 */
    vin = S.vbat - 0.4;
    i = S.boot ? 14 + 18*S.rail + 9*S.led + 36*S.de : 1;
    S.vcap -= i * 1e-3 * 1e-3 / (S.cap_uF * 1e-6);
    if (S.vcap < 0) S.vcap = 0;
    if (vin > S.vcap) S.vcap = vin;
    was = S.pf;
    if (S.vbat < 7.9) S.pf = 1; else if (S.vbat > 8.3) S.pf = 0;
    if (S.pf && !was) S.pend[V_PFAIL] = 1;
    /* water */
    S.flow += (S.flow_set - S.flow) * 0.0025;
    if (fabs(S.flow - S.flow_set) < 0.01) S.flow = S.flow_set;
    S.water_gal += S.flow / 60000.0;
    S.t_flow2 = S.t_flow2 > S.t ? S.t_flow2 : NEVER;
    if (S.flow >= 2.2) {
        per = S.flow * lut(KF,10,S.flow) / 60000.0;
        if (S.fph + per >= 1) {
            S.t_flow = S.t + (long long)(1000.0*(1-S.fph)/per) + 1; S.fph += per - 1;
            if (S.chatter && (++S.pulse_n % 3) == 0) {
                S.rng = S.rng*1103515245u + 12345u;
                S.t_flow2 = S.t_flow + 500 + (S.rng >> 16) % 900;
            }
        } else S.fph += per;
    }
    /* pump: 56 rpm per volt, 1.6 V of load, 3.0 V to break away */
    va = S.duty / 255.0 * S.vbat;
    if (S.stall) S.rpm = 0;
    else {
        double tgt = 56.0 * (va - 1.6);
        if (S.rpm < 1 && va < 3.0) tgt = 0;
        if (tgt < 0) tgt = 0;
        S.rpm += (tgt - S.rpm) / 120.0;
        if (S.rpm < 1 && tgt == 0) S.rpm = 0;
    }
    S.amps = S.duty ? (va - S.rpm/56.0) / 0.35 : 0;
    if (S.amps < 0) S.amps = 0;
    if (S.amps > S.pk_amps) S.pk_amps = S.amps;
    if (S.duty && !S.running) { S.running = 1; S.st_t[S.starts++ & 4095] = S.t; }
    if (!S.duty && S.rpm < 10) S.running = 0;
    S.foam_ml += S.rpm / 60000.0 * lut(PV,7,S.rpm);
    per = S.rpm * 4 / 60000.0;
    if (per > 0) {
        if (S.hph + per >= 1) { S.t_hall = S.t + (long long)(1000.0*(1-S.hph)/per) + 1; S.hph += per - 1; }
        else S.hph += per;
    }
}

static int starts60(void) {
    int n = 0, k;
    for (k = S.starts-1; k >= 0 && k > S.starts-4000 && S.st_t[k & 4095] > S.t - 60000000LL; k--) n++;
    return n;
}
static unsigned maxwear(void) { unsigned m = 0; int i; for (i = 0; i < 1024; i++) if (S.wear[i] > m) m = S.wear[i]; return m; }

static void trace(void) {
    fprintf(tr, "%.1f,%d,%.2f,%.2f,%d,%.1f,%.3f,%.2f,%.0f,%d,%d,%d,%.1f,%.1f,%.2f,%.1f,%ld,%.1f,%ld,0x%04lX,%d,%d,%u\n",
        S.t/1e6, S.boot, S.vbat, S.vcap, S.pf, S.flow, S.water_gal, S.foam_ml, S.rpm, S.duty,
        S.starts, starts60(), S.d_flow/10.0, S.d_set/10.0, S.d_del/100.0, S.d_tw/10.0, S.d_tf,
        S.d_lw/10.0, S.d_lf, S.d_flags, S.fok, S.fbad, maxwear());
}

/* ---- time ------------------------------------------------------------- */
static void dispatch(void) {
    int v, again = 1;
    while (again && S.ie && !S.inisr) {
        again = 0;
        if (S.dre_en && !S.ub_full) S.pend[V_DRE] = 1; else S.pend[V_DRE] = 0;
        for (v = 0; v < NVEC; v++) if (S.pend[v]) {
            S.pend[v] = 0; S.inisr = 1; S.ie = 0;
            switch (v) {
            case V_HALL:  app_isr_hall(); break;
            case V_PFAIL: app_isr_pfail(); break;
            case V_CAPT:  app_isr_flow(S.icr); break;
            case V_OVF:   app_isr_t1_ovf(); break;
            case V_TICK:  app_isr_tick(); break;
            case V_RX:    app_isr_rx(S.rxd); break;
            case V_DRE:   app_isr_dre(); break;
            case V_TXC:   app_isr_txc(); break;
            }
            S.inisr = 0; S.ie = 1; S.t += 3; again = 1; break;
        }
    }
}

static void advance(int us) {
    long long lim = S.t + us, n; int live = S.boot && S.t >= S.t_boot;
    for (;;) {
        n = S.t_plant;
        if (S.t_flow < n) n = S.t_flow;
        if (S.t_flow2 < n) n = S.t_flow2;
        if (S.t_hall < n) n = S.t_hall;
        if (S.t_ovf < n) n = S.t_ovf;
        if (S.t_sh < n) n = S.t_sh;
        if (S.t_reply < n) n = S.t_reply;
        if (S.t_ee < n) n = S.t_ee;
        if (n > lim) break;
        if (n > S.t) S.t = n;
        if (S.t_flow <= S.t)  { S.t_flow = NEVER;  if (live && S.rail) { S.icr = (uint16_t)((S.t - S.t1_base)/T1_TICK_US); S.pend[V_CAPT] = 1; } }
        if (S.t_flow2 <= S.t) { S.t_flow2 = NEVER; if (live && S.rail) { S.icr = (uint16_t)((S.t - S.t1_base)/T1_TICK_US); S.pend[V_CAPT] = 1; } }
        if (S.t_hall <= S.t)  { S.t_hall = NEVER;  if (live && S.rail) S.pend[V_HALL] = 1; }
        if (S.t_ovf <= S.t)   { S.t_ovf += T1_WRAP_US; S.pend[V_OVF] = 1; }
        if (S.t_ee <= S.t) {
            uint8_t *c = &S.ee[S.ee_a];
            *c = S.ee_m == EE_ERASE_ONLY ? 0xFF : S.ee_m == EE_WRITE_ONLY ? (*c & S.ee_d) : S.ee_d;
            S.t_ee = NEVER;
        }
        if (S.t_sh <= S.t) {
            if (!S.de) S.sh_bad = 1;
            if (S.link) disp_byte(S.sh, S.sh_bad);
            if (S.ub_full) { S.sh = S.ub; S.ub_full = 0; S.sh_bad = !S.de; S.t_sh = S.t + BYTE_US; }
            else { S.sh_busy = 0; S.t_sh = NEVER; S.pend[V_TXC] = 1; }
        }
        if (S.t_reply <= S.t) {
            S.rxd = S.reply[S.ri++];
            if (live && !S.de && S.link) S.pend[V_RX] = 1;
            S.t_reply = S.ri < S.rn ? S.t + BYTE_US : NEVER;
        }
        if (S.t_plant <= S.t) {
            plant();
            S.t_plant += 1000;
            if (live) S.pend[V_TICK] = 1;
            if (S.t >= S.t_trace) { trace(); S.t_trace += 500000; }
            if (S.t >= S.t_end) longjmp(out, 1 + R_RUN);
            if (S.boot && S.vcap - 0.35 < 4.3) {
                if (S.t_ee != NEVER) { S.ee[S.ee_a] ^= (uint8_t)(0x40 | S.ee_d); S.t_ee = NEVER; }
                longjmp(out, 1 + R_BOD);
            }
            if (S.boot && S.wdt_on && S.t - S.wdt_t > 250000) longjmp(out, 1 + R_WDT);
        }
        if (live) dispatch();
        if (S.t > lim) lim = S.t;
    }
    S.t = lim;
    if (live) dispatch();
}

/* ---- hal -------------------------------------------------------------- */
uint8_t hal_reset_cause(void) { return (uint8_t)S.reset_bits; }
void hal_irq_enable(void) { if (!S.inisr) S.ie = 1; advance(1); }
uint8_t hal_irq_save(void) { uint8_t r = (uint8_t)S.ie; S.ie = 0; return r; }
void hal_irq_restore(uint8_t s) { if (!S.inisr) S.ie = s; advance(1); }
void hal_wdt_start(void) { S.wdt_on = 1; S.wdt_t = S.t; }
void hal_wdt_kick(void) { S.wdt_t = S.t; }
uint16_t hal_t1_now(void) { if (!S.inisr) advance(1); return (uint16_t)((S.t - S.t1_base)/T1_TICK_US); }
bool hal_t1_ovf_pending(void) { return S.pend[V_OVF]; }
void hal_motor_duty(uint8_t d) { S.duty = d; }
void hal_sensor_rail(bool on) { S.rail = on; }
void hal_led(bool on) { S.led = on; }
bool hal_pfail(void) { if (!S.inisr) advance(1); return S.pf; }
bool hal_low_foam(void) { return S.lowfoam; }
uint16_t hal_adc_vbat(void) { double v; if (!S.inisr) advance(104); v = S.vbat/0.01953; return (uint16_t)(v > 1023 ? 1023 : v); }
uint16_t hal_adc_motor(void) { double v; if (!S.inisr) advance(104); v = S.amps/0.0488; return (uint16_t)(v > 1023 ? 1023 : v); }
bool hal_ee_busy(void) { if (!S.inisr) advance(1); return S.t_ee != NEVER; }
uint8_t hal_ee_read(uint16_t a) { if (S.t_ee != NEVER) S.ee_clash++; if (!S.inisr) advance(1); return S.ee[a & 1023]; }
void hal_ee_start(uint16_t a, uint8_t d, uint8_t m) {
    if (S.t_ee != NEVER) { S.ee_clash++; return; }
    S.ee_a = a & 1023; S.ee_d = d; S.ee_m = m; S.wear[S.ee_a]++;
    S.t_ee = S.t + (m == EE_ERASE_WRITE ? 3400 : 1800);
    if (!S.inisr) advance(1);
}
void hal_rs485_de(bool on) { if (S.sh_busy && !on) S.sh_bad = 1; S.de = on; }
void hal_uart_put(uint8_t b) {
    if (!S.sh_busy) { S.sh = b; S.sh_busy = 1; S.sh_bad = !S.de; S.t_sh = S.t + BYTE_US; }
    else { S.ub = b; S.ub_full = 1; }
}
void hal_uart_dre_irq(bool on) { S.dre_en = on; if (!S.inisr) advance(1); }

/* ---- scenarios -------------------------------------------------------- */
static void seed_f(int a, double v) { float f = (float)v; memcpy(&S.ee[a], &f, 4); }

static void load(const char *file, const char *name) {
    FILE *f = fopen(file, "r"); char ln[300], w[40], c[20], a[160] = ""; int in = 0; double t; ev_t *e;
    if (!f) { printf("cannot open %s\n", file); exit(2); }
    while (fgets(ln, sizeof ln, f)) {
        char *h = strchr(ln, '#'); if (h) *h = 0;
        if (sscanf(ln, "scenario %39s", w) == 1) { in = !strcmp(w, name); continue; }
        if (!in) continue;
        if (sscanf(ln, " duration %lf", &t) == 1) S.t_end = (long long)(t*1e6);
        else if (sscanf(ln, " cap %lf", &t) == 1) S.cap_uF = t;
        else if (sscanf(ln, " eeprom %19s", c) == 1) {
            if (!strcmp(c, "v18")) {
                double q[6] = {5,0,0,0,0,0};
                sscanf(ln, " eeprom v18 %lf %lf %lf %lf %lf %lf", q,q+1,q+2,q+3,q+4,q+5);
                S.ee[0] = (uint8_t)q[0]; seed_f(4,q[1]); seed_f(8,q[2]); seed_f(12,q[3]); seed_f(16,q[4]); seed_f(20,q[5]);
                S.ee[0x1F] = 0x5A;
            }
        } else if (sscanf(ln, " at %lf %19s %159[^\n]", &t, c, a) >= 2 && nE < 400) {
            e = &E[nE++]; memset(e, 0, sizeof *e); e->t = (long long)(t*1e6); strcpy(e->cmd, c);
            strcpy(e->a, a); sscanf(a, "%lf %lf", &e->x, &e->y);
            if (!strcmp(c, "vfile")) {
                char p[160]; FILE *g; double x, v; sscanf(a, "%159s", p); g = fopen(p, "r");
                if (!g) { printf("cannot open %s\n", p); exit(2); }
                nvf = 0; while (fgets(ln, sizeof ln, g) && nvf < 6000) if (sscanf(ln, "%lf,%lf", &x, &v) == 2) { vf_t[nvf] = x; vf_v[nvf++] = v; }
                fclose(g);
            }
        }
    }
    fclose(f);
    if (!S.t_end) { printf("no scenario %s\n", name); exit(2); }
}

int main(int argc, char **argv) {
    char st[260], cmd[900]; int r, resume = argc > 4;
    FILE *f;
    if (argc < 4) { printf("usage: %s scenarios.txt scenario trace.csv\n", argv[0]); return 2; }
    memset(&S, 0, sizeof S); memset(S.ee, 0xFF, 1024);
    S.cap_uF = 470; S.link = 1; S.t_flow = S.t_flow2 = S.t_hall = S.t_ee = S.t_sh = S.t_reply = NEVER;
    S.reset_bits = RST_POWER; S.rng = 417;
    load(argv[1], argv[2]);
    sprintf(st, "%.250s.state", argv[3]);
    if (resume) {
        f = fopen(st, "rb"); if (!f || fread(&S, sizeof S, 1, f) != 1) return 3; fclose(f);
        tr = fopen(argv[3], "a");
    } else {
        tr = fopen(argv[3], "w");
        fprintf(tr, "t_s,mcu_on,vbat,vcap,pfail,flow_gpm,water_gal,foam_ml,pump_rpm,duty,starts,starts_60s,"
            "disp_flow,disp_set_pct,disp_del_pct,disp_trip_gal,disp_trip_ml,disp_life_gal,disp_life_ml,disp_flags,frames_ok,frames_bad,ee_max_writes\n");
    }
    r = setjmp(out);
    if (r == 0) {
        S.boot = 0; S.t_ovf = NEVER; S.t_boot = NEVER;
        while (S.vcap - 0.35 < 4.45) advance(1000);
        advance(65000);
        S.boot = 1; S.t_boot = S.t; S.t1_base = S.t; S.t_ovf = S.t + T1_WRAP_US;
        app_init();
        for (;;) { advance(100); app_loop(); }
    }
    r--;
    fclose(tr);
    if (r == R_RUN) {
        printf("%-12s water %.1f gal  foam %.0f mL  starts %d  peak %.0f A  frames ok %d bad %d  ee max writes/cell %u  ee clashes %d\n",
            argv[2], S.water_gal, S.foam_ml, S.starts, S.pk_amps, S.fok, S.fbad, maxwear(), S.ee_clash);
        remove(st);
        return 0;
    }
    printf("  %.3f s  %s reset\n", S.t/1e6, r == R_BOD ? "brown-out" : "WATCHDOG");
    S.reset_bits = r == R_BOD ? RST_BOD : RST_WDT;
    S.duty = S.rail = S.led = S.de = S.ie = S.inisr = S.wdt_on = S.dre_en = S.ub_full = S.sh_busy = 0;
    S.t_sh = S.t_flow = S.t_flow2 = S.t_hall = NEVER; memset(S.pend, 0, NVEC);
    S.boot = 0;
    f = fopen(st, "wb"); fwrite(&S, sizeof S, 1, f); fclose(f);
    sprintf(cmd, "\"%s\" \"%s\" \"%s\" \"%s\" resume", argv[0], argv[1], argv[2], argv[3]);
    fflush(stdout);
    return system(cmd) ? 1 : 0;
}
