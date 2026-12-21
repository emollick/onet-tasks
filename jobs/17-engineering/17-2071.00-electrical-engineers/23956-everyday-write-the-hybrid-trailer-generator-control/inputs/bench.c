/*
 * bench.c   HPT-60 host bench for genload
 *
 * Runs genload_step() at 100 ms against a simple trailer model (battery, PCS,
 * genset, KG, feeders) for every case in the case file.
 *
 *   gcc -std=c99 -Wall -Wextra -o bench bench.c genload.c -lm
 *   ./bench camp_profile_2026-08-14.csv cases.csv
 *
 * Writes bench_log.csv      a row at every discrete output / state change and every 15 min
 *        bench_summary.csv  one row per case
 *
 * Case file items (case,t_s,item,value). Rows at t_s = 0 set up the case.
 *   start_min    clock at t = 0, minutes after midnight
 *   duration_s   length of run
 *   soc          battery SOC, %
 *   coolant      engine coolant, C
 *   mode         0 OFF, 1 AUTO, 2 HAND
 *   fail_cranks  number of crank attempts from now on that will not fire
 *   oil_loss     1 = oil pressure collapses
 *   no_sync      1 = PCS never reports in sync
 *   kg_weld      1 = KG will not open
 *   estop        1 = pressed
 *   reset        1 = reset button held
 *   add_f1..4    kW added to the profile on that feeder
 *
 * L. Taylor  2026-09-10  from the HPT-45 bench; feeders, KG weld and E-stop added
 */
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "genload.h"

#define DT_MS      100u
#define DT_S       0.1
#define DAY_MIN    1440
#define MAX_EV     400
#define LOG_S      900

#define BATT_KWH   115.0
#define PCS_EFF    0.96
#define PV_EFF     0.97
#define AMBIENT_C  18.0

typedef struct { double feeder[GL_NFEEDERS]; double pv; } prof_t;
typedef struct { char cs[8]; long t_s; char item[16]; double val; } ev_t;

typedef struct {
    double soc, pcs_act, coolant, rpm, oil;
    double crank_t, run_t, sync_t;
    double add[GL_NFEEDERS];
    bool   firing, kg_closed, crank_prev;
    int    fail_cranks;
    bool   this_crank_fails;
    bool   oil_loss, no_sync, kg_weld, estop, reset;
    int    mode, start_min;
    long   duration_s;
} plant_t;

static prof_t prof[DAY_MIN];
static ev_t   ev[MAX_EV];
static int    n_ev;

static const char *st_name[] = { "OFF", "PREHEAT", "CRANK", "REST", "WARMUP", "SYNC",
    "ONLINE", "UNLOAD", "COOLDOWN", "STOPPING", "LOCKOUT" };
static const char *rs_name[] = { "-", "HAND", "SOC", "LOAD", "TOPUP" };

static void die(const char *msg, const char *arg)
{
    fprintf(stderr, "bench: %s %s\n", msg, arg);
    exit(1);
}

static void read_profile(const char *fn)
{
    char ln[256];
    int n = 0;
    FILE *f = fopen(fn, "r");
    if (!f) die("cannot open", fn);
    while (fgets(ln, sizeof ln, f)) {
        int hh, mm;
        prof_t r;
        if (sscanf(ln, "%*d-%*d-%*d %d:%d,%lf,%lf,%lf,%lf,%lf", &hh, &mm, &r.feeder[0],
                   &r.feeder[1], &r.feeder[2], &r.feeder[3], &r.pv) == 7) {
            prof[hh * 60 + mm] = r;
            n++;
        }
    }
    fclose(f);
    if (n != DAY_MIN) die("profile needs 1440 rows:", fn);
}

static void read_cases(const char *fn)
{
    char ln[256];
    FILE *f = fopen(fn, "r");
    if (!f) die("cannot open", fn);
    while (fgets(ln, sizeof ln, f) && n_ev < MAX_EV) {
        ev_t *e = &ev[n_ev];
        if (sscanf(ln, "%7[^,],%ld,%15[^,],%lf", e->cs, &e->t_s, e->item, &e->val) == 4) n_ev++;
    }
    fclose(f);
}

static void apply(plant_t *pl, const ev_t *e)
{
    const char *s = e->item;
    if      (!strcmp(s, "start_min"))   pl->start_min = (int)e->val;
    else if (!strcmp(s, "duration_s"))  pl->duration_s = (long)e->val;
    else if (!strcmp(s, "soc"))         pl->soc = e->val;
    else if (!strcmp(s, "coolant"))     pl->coolant = e->val;
    else if (!strcmp(s, "mode"))        pl->mode = (int)e->val;
    else if (!strcmp(s, "fail_cranks")) pl->fail_cranks = (int)e->val;
    else if (!strcmp(s, "oil_loss"))    pl->oil_loss = e->val > 0.5;
    else if (!strcmp(s, "no_sync"))     pl->no_sync = e->val > 0.5;
    else if (!strcmp(s, "kg_weld"))     pl->kg_weld = e->val > 0.5;
    else if (!strcmp(s, "estop"))       pl->estop = e->val > 0.5;
    else if (!strcmp(s, "reset"))       pl->reset = e->val > 0.5;
    else if (!strncmp(s, "add_f", 5) && s[5] >= '1' && s[5] <= '4') pl->add[s[5] - '1'] = e->val;
    else die("unknown item", s);
}

static double lerp_clamp(double x, double x0, double y0, double x1, double y1)
{
    if (x <= x0) return y0;
    if (x >= x1) return y1;
    return y0 + (y1 - y0) * (x - x0) / (x1 - x0);
}

static double chg_lim(double soc) { return soc >= 99.5 ? 0.0 : lerp_clamp(soc, 88.0, 45.0, 96.0, 6.0); }
static double dis_lim(double soc) { return soc <= 5.0 ? 0.0 : lerp_clamp(soc, 6.0, 15.0, 20.0, 60.0); }

/* advance the trailer by one scan using the commands from the previous scan */
static void plant_step(plant_t *pl, const gl_out_t *o, const prof_t *pr, gl_in_t *in)
{
    double load = 0.0, batt, pv, room;
    unsigned i;

    for (i = 0; i < GL_NFEEDERS; i++) {
        double kw = o->feeder_cmd[i] ? pr->feeder[i] + pl->add[i] : 0.0;
        in->feeder_kw[i] = (float)kw;
        load += kw;
    }

    /* engine */
    if (o->crank_cmd && !pl->crank_prev) {
        pl->crank_t = 0.0;
        pl->this_crank_fails = pl->fail_cranks > 0;
        if (pl->fail_cranks > 0) pl->fail_cranks--;
    }
    pl->crank_prev = o->crank_cmd;
    if (o->crank_cmd) {
        pl->crank_t += DT_S;
        if (o->fuel_cmd && pl->crank_t >= 3.0 && !pl->this_crank_fails) pl->firing = true;
    }
    if (!o->fuel_cmd) pl->firing = false;
    if (pl->firing)        pl->rpm = fmin(1800.0, pl->rpm + 800.0 * DT_S);
    else if (o->crank_cmd) pl->rpm = fmax(180.0, pl->rpm - 220.0 * DT_S);
    else                   pl->rpm = fmax(0.0, pl->rpm - 220.0 * DT_S);
    pl->run_t = pl->rpm >= 1790.0 ? pl->run_t + DT_S : 0.0;
    pl->oil += ((pl->rpm > 500.0 && !pl->oil_loss ? 345.0 : 0.0) - pl->oil) * 0.08;
    if (pl->rpm > 500.0) pl->coolant += (84.0 - pl->coolant) * DT_S / 600.0;
    else                 pl->coolant += (AMBIENT_C - pl->coolant) * DT_S / 14400.0;

    /* PCS sync check and KG */
    pl->sync_t = o->sync_req && pl->run_t > 0.0 && !pl->no_sync ? pl->sync_t + DT_S : 0.0;
    if (o->kg_cmd) pl->kg_closed = true;
    else if (!pl->kg_weld) pl->kg_closed = false;

    /* power balance: KG open, PCS carries the bus; KG closed, PCS follows its setpoint */
    if (pl->kg_closed) pl->pcs_act += (o->pcs_chg_kw - pl->pcs_act) * 0.3;
    else               pl->pcs_act = -load;
    in->gen_kw = pl->kg_closed ? (float)(load + pl->pcs_act) : 0.0f;

    batt = pl->pcs_act >= 0.0 ? pl->pcs_act * PCS_EFF : pl->pcs_act / PCS_EFF;
    room = fmax(0.0, chg_lim(pl->soc) - batt);
    pv = fmin(pr->pv * PV_EFF, room);
    pl->soc += (batt + pv) * DT_S / 3600.0 / BATT_KWH * 100.0;
    pl->soc = fmax(0.0, fmin(100.0, pl->soc));

    in->soc_pct        = (float)pl->soc;
    in->bms_chg_lim_kw = (float)chg_lim(pl->soc);
    in->bms_dis_lim_kw = (float)dis_lim(pl->soc);
    in->gen_rpm        = (float)pl->rpm;
    in->gen_oil_kpa    = (float)pl->oil;
    in->gen_coolant_c  = (float)pl->coolant;
    in->gen_volts      = pl->rpm > 1000.0 ? (float)(208.0 * pl->rpm / 1800.0) : 0.0f;
    in->gen_hz         = pl->rpm > 1000.0 ? (float)(pl->rpm / 30.0) : 0.0f;
    in->pcs_in_sync    = pl->sync_t >= 6.0;
    in->kg_aux         = pl->kg_closed;
    in->estop_ok       = !pl->estop;
    in->fault_reset    = pl->reset;
    in->mode           = (gl_mode_t)pl->mode;
    in->dt_ms          = DT_MS;
}

static void log_row(FILE *f, const char *cs, double t, int start_min, const gl_in_t *in, const gl_out_t *o)
{
    long c = ((long)start_min * 60 + (long)(t + 0.001)) % 86400;
    double load = in->feeder_kw[0] + in->feeder_kw[1] + in->feeder_kw[2] + in->feeder_kw[3];
    fprintf(f, "%s,%.1f,%02ld:%02ld:%02ld,%s,%s,0x%04X,%d,%d,%d,%d,%d,%d%d%d%d,%.1f,%.1f,%.1f,%.2f\n",
            cs, t, c / 3600, c / 60 % 60, c % 60, st_name[o->state], rs_name[o->start_reason],
            (unsigned)o->faults, o->glow_cmd, o->fuel_cmd, o->crank_cmd, o->sync_req, o->kg_cmd,
            o->feeder_cmd[0], o->feeder_cmd[1], o->feeder_cmd[2], o->feeder_cmd[3],
            o->pcs_chg_kw, in->gen_kw, load, in->soc_pct);
}

static bool changed(const gl_out_t *a, const gl_out_t *b)
{
    return a->state != b->state || a->faults != b->faults || a->glow_cmd != b->glow_cmd ||
           a->fuel_cmd != b->fuel_cmd || a->crank_cmd != b->crank_cmd || a->sync_req != b->sync_req ||
           a->kg_cmd != b->kg_cmd || a->feeder_cmd[0] != b->feeder_cmd[0] ||
           a->feeder_cmd[1] != b->feeder_cmd[1] || a->feeder_cmd[2] != b->feeder_cmd[2] ||
           a->feeder_cmd[3] != b->feeder_cmd[3];
}

static void run_case(const char *cs, const gl_params_t *p, FILE *flog, FILE *fsum)
{
    static gl_t gl;
    plant_t  pl;
    gl_in_t  in;
    gl_out_t out, prev;
    long n, steps;
    int i, starts = 0, cranks = 0;
    unsigned k;
    double kwh = 0.0, run_s = 0.0, soc_min = 100.0, gen_max = 0.0, off_s[GL_NFEEDERS] = { 0 };

    memset(&pl, 0, sizeof pl);
    memset(&in, 0, sizeof in);
    memset(&out, 0, sizeof out);
    memset(&prev, 0, sizeof prev);
    pl.coolant = AMBIENT_C;
    pl.mode = GL_MODE_AUTO;
    for (i = 0; i < n_ev; i++)
        if (!strcmp(ev[i].cs, cs) && ev[i].t_s == 0) apply(&pl, &ev[i]);

    genload_init(&gl, p);
    steps = pl.duration_s * 10;
    for (n = 0; n < steps; n++) {
        double t = n * DT_S;
        int tod = (int)((pl.start_min + n / 600) % DAY_MIN);
        if (n > 0 && n % 10 == 0)
            for (i = 0; i < n_ev; i++)
                if (!strcmp(ev[i].cs, cs) && ev[i].t_s == n / 10) apply(&pl, &ev[i]);
        in.tod_min = (uint16_t)tod;
        plant_step(&pl, &out, &prof[tod], &in);
        genload_step(&gl, &in, &out);

        if (n == 0 || changed(&out, &prev) || n % (LOG_S * 10) == 0)
            log_row(flog, cs, t, pl.start_min, &in, &out);
        if (out.state == GL_WARMUP && prev.state == GL_CRANK) starts++;
        if (out.crank_cmd && !prev.crank_cmd) cranks++;
        if (out.fuel_cmd) run_s += DT_S;
        kwh += in.gen_kw * DT_S / 3600.0;
        if (in.gen_kw > gen_max) gen_max = in.gen_kw;
        if (in.soc_pct < soc_min) soc_min = in.soc_pct;
        for (k = 0; k < GL_NFEEDERS; k++) if (!out.feeder_cmd[k]) off_s[k] += DT_S;
        prev = out;
    }
    fprintf(fsum, "%s,%d,%d,%.2f,%.1f,%.1f,%.2f,%.2f,%.1f,%.1f,%.1f,%.1f,%s,0x%04X\n", cs, cranks, starts,
            run_s / 3600.0, kwh, gen_max, soc_min, in.soc_pct, off_s[0] / 60.0, off_s[1] / 60.0,
            off_s[2] / 60.0, off_s[3] / 60.0, st_name[out.state], (unsigned)out.faults);
}

int main(int argc, char **argv)
{
    gl_params_t p;
    FILE *flog, *fsum;
    int i, rc;

    if (argc != 3) die("usage: bench <profile.csv>", "<cases.csv>");
    read_profile(argv[1]);
    read_cases(argv[2]);

    genload_defaults(&p);
    rc = genload_check_params(&p);
    printf("default setpoints: %s (%d)\n", rc == 0 ? "in range" : "OUT OF RANGE", rc);

    flog = fopen("bench_log.csv", "w");
    fsum = fopen("bench_summary.csv", "w");
    if (!flog || !fsum) die("cannot write", "output files");
    fprintf(flog, "case,t_s,clock,state,start_reason,faults,glow,fuel,crank,sync_req,kg_cmd,"
                  "feeders_F1F2F3F4,pcs_chg_kw,gen_kw,load_kw,soc_pct\n");
    fprintf(fsum, "case,cranks,starts,fuel_on_h,gen_kwh,gen_max_kw,soc_min,soc_end,"
                  "f1_off_min,f2_off_min,f3_off_min,f4_off_min,end_state,end_faults\n");
    for (i = 0; i < n_ev; i++)
        if (i == 0 || strcmp(ev[i].cs, ev[i - 1].cs)) {
            run_case(ev[i].cs, &p, flog, fsum);
            printf("%s done\n", ev[i].cs);
        }
    fclose(flog);
    fclose(fsum);
    return 0;
}
