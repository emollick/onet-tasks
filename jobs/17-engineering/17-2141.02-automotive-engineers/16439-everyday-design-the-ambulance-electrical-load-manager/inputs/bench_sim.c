/* ------------------------------------------------------------------------
 * bench_sim.c   Desktop replay bench for the load manager
 * C. Johnston   rev 5   2026-07-09
 *
 * Plays a recorded call through load_mgr with a simple electrical model of
 * the S153 (alternator per TR-0418, two group 31 AGMs, measured load amps)
 * and the chassis fast idle response.
 *
 *   gcc -std=c99 -O2 -o bench bench_sim.c load_mgr.c -lm
 *   ./bench call_S153-0001_20260630.csv out.csv [-ifault T] [-vfault T]
 *
 *   -ifault T   battery current sensor drops out at T seconds
 *   -vfault T   stud voltage signal drops out at T seconds
 *
 * Events and totals go to the screen, a 1 Hz trace goes to out.csv.
 * The log's rpm is what the engine does with no fast idle request.
 * ------------------------------------------------------------------------ */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include "load_mgr.h"

#define DT        0.1f
#define PULLEY    3.00f
#define AH_RATED  200.0f
#define V_REG     14.0f
#define R0        0.0026f      /* battery pair + cable to stud */
#define R1        0.0016f      /* slow part, 60 s              */
#define TAU1      60.0f
#define CLASS_A   0x000FFFu    /* CH01..CH12 */
#define MAXROW    8000

typedef struct {
    int t, eng, rpm, park, pbrk, sbrk, kph, door;
    uint32_t req;
} row_t;
static row_t row[MAXROW];

/* amps as drawn on the unit, CH01..CH24; a few percent off the load list */
static const float amps[24] = {
    31.1f,  8.6f, 12.2f,  4.2f,  8.6f, 1.4f, 17.1f, 11.2f,
     5.6f,  5.6f, 23.5f,  6.1f, 45.2f, 8.1f,  0.0f, 11.6f,
    11.4f,  6.5f,  8.9f, 34.8f,  7.3f, 3.0f,  0.0f,  0.0f };
#define BASE_RUN  56.4f
#define BASE_OFF  15.0f

#define NP 10
static const float a_rpm[NP] = {1500,1800,2000,2500,3000,3500,4000,5000,6000,7000};
static const float a_25[NP]  = { 112, 174, 206, 262, 294, 314, 334, 350, 360, 363};
static const float a_93[NP]  = {  88, 148, 178, 226, 255, 277, 299, 317, 327, 330};

static float interp(const float *y, float x)
{
    int i;
    if (x <= a_rpm[0]) return (x < 1200.0f) ? 0.0f : y[0] * (x - 1200.0f) / 300.0f;
    if (x >= a_rpm[NP-1]) return y[NP-1];
    for (i = 0; x > a_rpm[i+1]; i++) { }
    return y[i] + (y[i+1]-y[i]) * (x-a_rpm[i]) / (a_rpm[i+1]-a_rpm[i]);
}

static uint32_t seed = 418u;
static float noise(float pk)
{
    seed = seed * 1664525u + 1013904223u;
    return pk * (2.0f * (float)(seed >> 8) / 16777215.0f - 1.0f);
}

static float ocv(float soc) { return 11.80f + 1.05f * soc; }

static int load_log(const char *fn)
{
    char line[512], *p;
    int n = 0, c;
    FILE *f = fopen(fn, "r");
    if (!f) { perror(fn); exit(1); }
    while (fgets(line, sizeof line, f) && n < MAXROW) {
        int v[30];
        if (line[0] < '0' || line[0] > '9') continue;      /* headers */
        p = line;
        for (c = 0; c < 30; c++) { v[c] = (int)strtol(p, &p, 10); if (*p == ',') p++; }
        row[n].t = v[0];  row[n].eng = v[1];  row[n].rpm = v[2];  row[n].park = v[3];
        row[n].pbrk = v[4]; row[n].sbrk = v[5]; row[n].kph = v[6]; row[n].door = v[7];
        row[n].req = 0u;
        for (c = 0; c < 22; c++) if (v[8+c]) row[n].req |= LM_CH(c + 1);
        n++;
    }
    fclose(f);
    return n;
}

int main(int argc, char **argv)
{
    int n, k, j, c, nshed[24] = {0}, a_miss = 0, last_fi = 0, last_st = -1;
    float tif = 1e9f, tvf = 1e9f, soc = 0.97f, vp = 0.0f, talt = 36.0f, rpm = 0.0f;
    float v = 12.8f, ib = 0.0f, ah = 0.0f, ahmin = 0.0f, vmin_run = 99.0f, tvmin = 0.0f;
    float fi_late = 0.0f, fi_late_max = 0.0f, tfi = 0.0f, t_low = 0.0f, t_low_max = 0.0f;
    uint32_t prev_req = 0u, prev_out = 0u;
    uint8_t prev_eng = 0u;
    lm_in_t in;
    lm_out_t out;
    FILE *fo;

    if (argc < 3) { printf("usage: bench log.csv out.csv [-ifault T] [-vfault T]\n"); return 1; }
    for (k = 3; k + 1 < argc; k += 2) {
        if (!strcmp(argv[k], "-ifault")) tif = (float)atof(argv[k+1]);
        if (!strcmp(argv[k], "-vfault")) tvf = (float)atof(argv[k+1]);
    }
    n = load_log(argv[1]);
    fo = fopen(argv[2], "w");
    if (!fo) { perror(argv[2]); return 1; }
    fprintf(fo, "t_s,eng,rpm,v_stud,i_batt,i_load,i_alt_max,soc_pct,ah_run,fi_req,status,alarm,faults,req_hex,out_hex\n");
    memset(&in, 0, sizeof in);
    memset(&out, 0, sizeof out);
    lm_init();

    for (k = 0; k < n; k++) for (j = 0; j < 10; j++) {
        const row_t *r = &row[k];
        float t = (float)r->t + DT * (float)j;
        float tgt = (float)r->rpm, cap = 0.0f, load, net, oc = ocv(soc);
        bool ok = r->park && r->pbrk && !r->sbrk && r->kph == 0 && r->eng == 2;

        /* chassis: follows the request only while its own permissives hold */
        if (ok && out.fi_req && (float)out.fi_rpm > tgt) tgt = (float)out.fi_rpm;
        if (r->eng != 2) rpm = tgt;
        else if (rpm < tgt) rpm = fminf(tgt, rpm + 250.0f * DT);
        else rpm = fmaxf(tgt, rpm - 400.0f * DT);

        /* electrical */
        talt += DT * (((r->eng == 2) ? 90.0f : 45.0f) - talt) / 420.0f;
        if (r->eng == 2) {
            float w = (talt - 25.0f) / 68.0f;
            cap = interp(a_25, rpm * PULLEY) * (1.0f - w) + interp(a_93, rpm * PULLEY) * w;
        }
        load = (r->eng == 2) ? BASE_RUN : BASE_OFF;
        for (c = 0; c < 24; c++) if (out.out_en & LM_CH(c + 1)) load += amps[c];
        if (r->eng == 1) load += 420.0f;
        net = cap - load;
        if (net >= 0.0f && r->eng == 2) {
            float acc = fminf(60.0f, 3.0f + 420.0f * (1.0f - soc));
            ib = fminf(acc, net);
            v  = oc + 0.25f + (V_REG - oc - 0.25f) * ib / acc;
            vp += DT * (0.0f - vp) / TAU1;
        } else {
            ib = net;
            vp += DT * (-ib * R1 - vp) / TAU1;
            v  = oc + ib * R0 - vp;
        }
        soc += ib * DT / 3600.0f / AH_RATED;
        if (soc > 1.0f) soc = 1.0f;

        /* totals */
        if (r->eng == 2 && prev_eng != 2u) ah = 0.0f;
        if (r->eng == 2) {
            ah += ib * DT / 3600.0f;
            if (ah > 0.0f) ah = 0.0f;
            if (ah < ahmin) ahmin = ah;
            if (v < vmin_run) { vmin_run = v; tvmin = t; }
            t_low = (v < 12.1f) ? t_low + DT : 0.0f;
            if (t_low > t_low_max) t_low_max = t_low;
        }

        /* controller */
        in.v_stud_ok = t < tvf;
        in.i_batt_ok = t < tif;
        in.v_stud = in.v_stud_ok ? v + noise(0.04f) : 0.0f;
        in.i_batt = in.i_batt_ok ? ib + noise(2.0f) : 0.0f;
        in.eng_rpm = (uint16_t)(rpm + 0.5f);
        in.eng_state = (uint8_t)r->eng;
        in.veh_kph = (float)r->kph;
        in.in_park = r->park != 0;
        in.park_brake = r->pbrk != 0;
        in.svc_brake = r->sbrk != 0;
        in.fi_inhibit = false;
        in.rear_door = r->door != 0;
        in.req = r->req;
        lm_step(&in, &out);

        /* events */
        for (c = 0; c < 24; c++) {
            uint32_t b = LM_CH(c + 1);
            if (!(in.req & b) || !(prev_req & b)) continue;
            if ((prev_out & b) && !(out.out_en & b)) {
                nshed[c]++;
                printf("%7.1f  shed    CH%02d   V %.2f  I %+7.1f  rpm %4.0f\n", t, c + 1, v, ib, rpm);
            }
            if (!(prev_out & b) && (out.out_en & b))
                printf("%7.1f  restore CH%02d   V %.2f  I %+7.1f  rpm %4.0f\n", t, c + 1, v, ib, rpm);
        }
        if ((int)out.fi_req != last_fi) {
            printf("%7.1f  fast idle %s (%u)\n", t, out.fi_req ? "ON" : "off", (unsigned)out.fi_rpm);
            last_fi = (int)out.fi_req;
        }
        if ((int)out.status != last_st) {
            printf("%7.1f  status %u\n", t, (unsigned)out.status);
            last_st = (int)out.status;
        }
        if ((in.req & CLASS_A) != (out.out_en & CLASS_A)) a_miss++;
        if (!ok && out.fi_req) { fi_late += DT; if (fi_late > fi_late_max) fi_late_max = fi_late; }
        else fi_late = 0.0f;
        if (out.fi_req) tfi += DT;
        prev_req = in.req;
        prev_out = out.out_en;
        prev_eng = (uint8_t)r->eng;

        if (j == 9)
            fprintf(fo, "%d,%d,%.0f,%.2f,%.1f,%.1f,%.1f,%.2f,%.2f,%d,%u,%d,%u,%06X,%06X\n",
                    r->t, r->eng, rpm, v, ib, load, cap, 100.0f * soc, ah, (int)out.fi_req,
                    (unsigned)out.status, (int)out.alarm, (unsigned)out.faults,
                    (unsigned)in.req, (unsigned)out.out_en);
    }
    fclose(fo);

    printf("\n--- totals, %d s ---\n", n);
    printf("lowest stud voltage, engine running   %.2f V at %.1f s\n", vmin_run, tvmin);
    printf("longest time below 12.1 V, running    %.1f s\n", t_low_max);
    printf("deepest net discharge, engine running %.2f Ah\n", -ahmin);
    printf("fast idle on                          %.0f s\n", tfi);
    printf("fast idle held after permissive lost  %.1f s max\n", fi_late_max);
    printf("class A request/output mismatch       %d steps\n", a_miss);
    printf("sheds by channel                     ");
    for (c = 0; c < 24; c++) if (nshed[c]) printf(" CH%02d:%d", c + 1, nshed[c]);
    printf("\n");
    return 0;
}
