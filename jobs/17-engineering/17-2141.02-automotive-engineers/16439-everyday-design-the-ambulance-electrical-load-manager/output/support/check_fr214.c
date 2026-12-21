/* ------------------------------------------------------------------------
 * check_fr214.c   Requirement checks the bench run does not reach
 * Brightmoor Rescue Body Co.   Electrical & Controls
 *
 * Same electrical model as bench_sim.c rev 5 (alternator, battery, sensor
 * noise, chassis fast idle), but with the call made up instead of replayed,
 * so temperature, charge, demand and failed signals can be set. A watcher
 * checks every 0.1 s step of every case against FR-214. The watcher keeps its
 * own copy of the load list and does not read load_mgr_cal.h.
 *
 *   gcc -std=c99 -O2 -Wall -Wextra -I<folder with load_mgr.h> \
 *       -o check check_fr214.c load_mgr.c -lm
 *   ./check            directed cases, then 5000 random hours (about 30 s)
 * ------------------------------------------------------------------------ */
#include <stdio.h>
#include <string.h>
#include <math.h>
#include "load_mgr.h"

#define DT 0.1

/* ---- watcher's own load list (LL-S153 Rev F) --------------------------- */
#define NS 9
static const int    S_CH[NS]  = { 21, 13, 22, 18, 14, 19, 17, 16, 20 };
static const double S_MIN[NS] = { 10, 30, 10, 10, 10, 10, 10, 10, 180 };
static const double A_LIST[24] = { 31.5,8.5,12,4.2,8.8,1.4,17.5,11,5.6,5.5,23,6,
                                   46,8,0,11.5,11.5,6.5,9,34,7.5,3,0,0 };
#define CLASS_A 0x000FFFu
#define ALL_ON  0x3FBFFFu       /* CH01-CH22 less the CH15 spare */
#define B(n)    LM_CH((unsigned)(n))
#define ALL_BC  (ALL_ON & ~CLASS_A)

/* ---- plant ------------------------------------------------------------- */
static const double R[10]   = {1500,1800,2000,2500,3000,3500,4000,5000,6000,7000};
static const double A25[10] = {112,174,206,262,294,314,334,350,360,363};
static const double A93[10] = { 88,148,178,226,255,277,299,317,327,330};
static double ip(const double *y, double x)
{
    int i;
    if (x <= 1500) return x < 1200 ? 0 : y[0] * (x - 1200) / 300;
    if (x >= 7000) return y[9];
    for (i = 0; x > R[i+1]; i++) { }
    return y[i] + (y[i+1]-y[i]) * (x-R[i]) / (R[i+1]-R[i]);
}
static unsigned long long rs = 88172645463325252ULL;
static double rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return (double)(rs >> 11) / 9007199254740992.0; }

typedef struct {
    /* plant settings */
    double soc, temp, alt, scale;       /* charge, alternator air C, output x, load x */
    double rpm, vp, v, ib;
    /* watcher */
    double t, off_t[NS], ddown, ddmax, tlow, tlowmax, vmin, trun, tperm, last_hold, steady;
    double ddmax_bc, tlow_bc;           /* same, while something could still be held */
    int    i_lost, v_blind, held[NS], nh[NS], src[NS], prev_eng, prev_door, first;
    unsigned long steps;
    uint32_t preq, pout;
    int viol[17], holds, early_rehold, off_rehold, low_rehold, est_rehold;
    lm_in_t in; lm_out_t out;
} sim_t;
static sim_t s;
static int verbose = 0;

static void bad(int fr, const char *w)
{
    if (s.viol[fr]++ < 3) printf("      !! FR-214-%02d at %.1f s: %s\n", fr, s.t, w);
}

static void begin(double soc, double temp)
{
    int i;
    memset(&s, 0, sizeof s);
    s.soc = soc; s.temp = temp; s.alt = 1; s.scale = 1; s.v = 12.8; s.vmin = 99; s.first = 1;
    for (i = 0; i < NS; i++) s.off_t[i] = -1e9;
    s.last_hold = -1e9;
    s.in.in_park = s.in.park_brake = true;
    s.in.v_stud_ok = s.in.i_batt_ok = true;
    lm_init();
}

static void step(double road_rpm)
{
    lm_in_t *in = &s.in;
    int i, k, nhold = 0, nback = 0;
    bool perm = in->eng_state == 2 && in->in_park && in->park_brake && !in->svc_brake
                && !in->fi_inhibit && in->veh_kph == 0.0f;
    double tgt = road_rpm, cap = 0, load, acc, oc = 11.80 + 1.05 * s.soc, w = (s.temp - 25) / 68;
    uint32_t chg;
    bool both = !in->v_stud_ok && !in->i_batt_ok;

    if (perm && s.out.fi_req && s.out.fi_rpm > tgt) tgt = s.out.fi_rpm;
    if (in->eng_state != 2) s.rpm = in->eng_state == 1 ? 180 : 0;
    else if (s.rpm < 600) s.rpm = 650;
    else s.rpm = s.rpm < tgt ? fmin(tgt, s.rpm + 25) : fmax(tgt, s.rpm - 40);
    if (in->eng_state == 2)
        cap = s.alt * (ip(A25, s.rpm * 3) * (1 - w) + ip(A93, s.rpm * 3) * w);
    load = in->eng_state == 2 ? 57 : 14;
    for (i = 0; i < 24; i++) if (s.out.out_en & B(i+1)) load += A_LIST[i];
    load *= s.scale;
    if (in->eng_state == 1) load += 420;
    s.ib = cap - load;
    if (s.ib >= 0) {
        acc = fmin(60, 3 + 420 * (1 - s.soc));
        s.ib = fmin(acc, s.ib);
        s.v = oc + 0.25 + (14.0 - oc - 0.25) * s.ib / acc;
        s.vp -= DT * s.vp / 60;
    } else {
        s.vp += DT * (-s.ib * 0.0016 - s.vp) / 60;
        s.v = oc + s.ib * 0.0026 - s.vp;
    }
    s.soc = fmin(1, s.soc + s.ib * DT / 3600 / 200);

    if (in->eng_state == 2 && s.prev_eng != 2) { s.ddown = 0; s.trun = 0; s.tlow = 0; }
    if (in->eng_state == 2) {
        int left = 0;
        s.trun += DT;
        for (k = 0; k < NS; k++) if ((s.out.out_en & B(S_CH[k])) && !(S_CH[k] == 14 && in->rear_door)) left = 1;
        s.ddown = fmax(0, s.ddown - s.ib * DT / 3600);
        s.ddmax = fmax(s.ddmax, s.ddown);
        s.tlow = s.v < 12.1 && !both ? s.tlow + DT : 0;     /* 07 needs one good signal */
        s.tlowmax = fmax(s.tlowmax, s.tlow);
        if (left) { s.ddmax_bc = fmax(s.ddmax_bc, s.ddown); s.tlow_bc = fmax(s.tlow_bc, s.tlow); if (s.tlow > 10.001 && !in->v_stud_ok) s.v_blind = 1; }
        s.vmin = fmin(s.vmin, s.v);
    }

    in->v_stud = in->v_stud_ok ? (float)(s.v + 0.04 * (2 * rnd() - 1)) : 0.0f;
    in->i_batt = in->i_batt_ok ? (float)(s.ib + 2.0 * (2 * rnd() - 1)) : 0.0f;
    in->eng_rpm = (uint16_t)(s.rpm + 0.5);
    lm_step(in, &s.out);
    s.t += DT; s.steps++;

    /* ---- watcher ---- */
    if (!in->i_batt_ok) s.i_lost = 1;
    chg = in->req ^ s.preq;
    if ((chg & ~CLASS_A) || (chg & CLASS_A) || (int)in->rear_door != s.prev_door) s.steady = s.t;
    if ((in->req ^ s.out.out_en) & CLASS_A) bad(2, "class A output differs from request");
    if (s.out.out_en & ~in->req) bad(2, "output on without a request");
    if (perm) s.tperm += DT; else s.tperm = 0;
    if (s.out.fi_req && !perm) bad(4, "fast idle without all permissives");
    if (s.out.fi_req && s.tperm < 2.0 - 0.001) bad(4, "fast idle inside 2 s");
    if (perm && s.tperm > 2.25 && !s.out.fi_req) bad(3, "fast idle permitted, not requested");
    if (s.out.fi_rpm != 1200) bad(5, "set point");
    for (k = 0; k < NS; k++) if (!(in->req & B(S_CH[k]))) s.held[k] = 0;   /* released */
    for (k = 0; k < NS; k++) {
        uint32_t b = B(S_CH[k]);
        bool was = (s.pout & b) != 0, is = (s.out.out_en & b) != 0, req = (in->req & b) != 0, preq = (s.preq & b) != 0;
        if (!req) continue;
        if (S_CH[k] == 14 && in->rear_door && !is) bad(15, "rear load lights off with a door open");
        if (was && preq && !is) {                                   /* hold-off */
            nhold++; s.holds++;
            for (i = 0; i < k; i++)
                if ((s.out.out_en & B(S_CH[i])) && !(S_CH[i] == 14 && in->rear_door)) bad(6, "out of order");
            if (s.t - s.last_hold < 0.95) bad(6, "steps too close");
            if (in->eng_state == 1 || (in->eng_state == 2 && s.trun < 10.0 - 0.01)) bad(10, "hold-off in blanking time");
            if (both) bad(13, "hold-off with both signals lost");
            if (perm && s.tperm < 6.0) bad(3, "hold-off before fast idle had time");
            if (s.t - s.off_t[k] < 599.9 && s.steady < s.off_t[k]) {
                /* FR-214-11 orders loads off with the engine stopped, whatever
                 * 08 says. After such a one, FR-214-07 may need the load again
                 * soon after the start. Anything else is a break of 08.      */
                if (in->eng_state == 0) s.off_rehold++;
                else if (s.src[k] == 2) bad(8, "held off twice in 10 min, engine running both times");
                else if (s.v < 12.25 || s.ddown > 3.4) s.low_rehold++;
                else if (s.i_lost) s.est_rehold++;
                else bad(8, "held off twice in 10 min without need");
            }
            if (s.t - s.off_t[k] < 599.9) s.early_rehold++;
            s.nh[k]++; s.src[k] = in->eng_state; s.off_t[k] = s.t; s.last_hold = s.t; s.held[k] = 1;
            if (verbose) printf("      %7.1f  hold  CH%02d  V %.2f  I %+6.1f  rpm %4.0f  out of battery %.2f Ah\n", s.t, S_CH[k], s.v, s.ib, s.rpm, s.ddown);
        } else if (!was && preq && is) {                            /* return   */
            bool door = S_CH[k] == 14 && in->rear_door;
            if (!door && s.held[k] == 1) {
                nback++;
                for (i = k + 1; i < NS; i++) if (s.held[i] == 1) bad(8, "return out of order");
                if (both) bad(13, "return with both signals lost");
                if (in->eng_state != 2 || s.trun < 10.0 - 0.01) bad(10, "return in blanking time or engine off");
            }
            if (!door && s.t - s.off_t[k] < S_MIN[k] - 0.05) bad(9, "back before minimum off time");
            s.held[k] = 0;
            if (verbose) printf("      %7.1f  back  CH%02d  V %.2f  I %+6.1f  rpm %4.0f  out of battery %.2f Ah\n", s.t, S_CH[k], s.v, s.ib, s.rpm, s.ddown);
        } else if (!preq && !is) {                                  /* re-request inside min off */
            s.held[k] = 2;
            if (s.t - s.off_t[k] > S_MIN[k] + 0.05) bad(14, "new request not honoured");
        } else if (!preq && is && s.t - s.off_t[k] < S_MIN[k] - 0.05 && !(S_CH[k] == 14 && in->rear_door))
            bad(9, "new request back before minimum off time");
    }
    if (nhold > 1) bad(6, "two hold-offs in one step");
    if (nback > 1) bad(8, "two returns in one step");
    if (s.out.status == 2 && !(in->req & ~s.out.out_en)) bad(12, "status 2 with nothing off");
    if (s.out.status < 2 && (in->req & ~s.out.out_en)) bad(12, "loads off, status says not");
    if (s.out.status == 3 && !s.out.alarm) bad(12, "critical without buzzer");
    if (s.out.faults != ((in->v_stud_ok ? 0 : 1) | (in->i_batt_ok ? 0 : 2))) bad(13, "fault bits");
    s.preq = in->req; s.pout = s.out.out_en; s.prev_eng = in->eng_state; s.prev_door = in->rear_door;
}

static void go(double sec, double rpm) { long n = (long)(sec / DT + 0.5); while (n-- > 0) step(rpm); }
static void start(double off_s) { s.in.eng_state = 0; go(off_s, 0); s.in.eng_state = 1; go(1.5, 0); s.in.eng_state = 2; }
static void scene(void)  { s.in.in_park = s.in.park_brake = true;  s.in.svc_brake = false; s.in.veh_kph = 0; }
static void drive(double sec, double rpm) { s.in.in_park = s.in.park_brake = s.in.svc_brake = false; s.in.veh_kph = 50; go(sec, rpm); }
static void stop(double sec) { s.in.in_park = s.in.park_brake = false; s.in.svc_brake = true; s.in.veh_kph = 0; go(sec, 650); }
static int nviol(void) { int i, n = 0; for (i = 0; i < 17; i++) n += s.viol[i]; return n; }
static int total_bad = 0;

static void result(const char *id, const char *what, int pass, const char *fmt, double a, double b)
{
    char buf[200];
    snprintf(buf, sizeof buf, fmt, a, b);
    pass = pass && nviol() == 0;
    if (!pass) total_bad++;
    printf("%-4s %-4s %-62s %s\n", pass ? "ok" : "FAIL", id, what, buf);
}

static int held_cnt(void) { int k, n = 0; for (k = 0; k < NS; k++) if ((s.in.req & B(S_CH[k])) && !(s.out.out_en & B(S_CH[k]))) n++; return n; }
/* responding load of the recorded call, CH list at t = 102 s */
#define RESP (ALL_ON & ~(B(5)|B(14)|B(16)|B(17)|B(18)|B(22)))

static void directed(void)
{
    double t0, a, b; int i, f;
    char what[120];

    printf("Directed cases\n");
    begin(0.97, 93); s.in.req = ALL_ON; start(5); go(3600, 650);
    result("D1", "Hot scene, everything on, 1 h: USB and inverter only, once", held_cnt() == 2 && s.holds == 2 && !(s.out.out_en & (B(21)|B(13))),
           "net %+.1f A, out of battery %.2f Ah max", s.ib, s.ddmax);

    begin(0.97, 93); s.in.req = ALL_ON; start(5); go(30, 650); stop(0); s.in.fi_inhibit = true; scene();
    t0 = s.t; for (i = 0; i < 40000 && s.out.status != 3; i++) step(650);
    a = s.t - t0; b = s.ib; go(30, 650);
    result("D2", "Hot, chassis refuses fast idle, everything on: critical, buzzer", s.out.status == 3 && s.out.alarm && held_cnt() == 9,
           "critical after %.0f s, then net %+.1f A", a, b);

    for (f = 0; f < 3; f++) {
        begin(0.97, 93); s.in.req = RESP; s.in.v_stud_ok = f != 1; s.in.i_batt_ok = f != 2;
        start(5); drive(400, 1600); stop(60); drive(60, 1600);
        snprintf(what, sizeof what, "Hot, 60 s stop, responding load, %s", f == 0 ? "both signals" : f == 1 ? "voltage lost" : "current lost");
        result(f == 0 ? "D3" : f == 1 ? "D3v" : "D3i", what, s.holds == 0, "out of battery %.2f Ah, lowest %.2f V", s.ddmax, s.vmin);
    }
    begin(0.97, 93); s.in.req = RESP; start(5); drive(300, 1600); stop(300); a = s.ddmax; drive(900, 1600);
    result("D4", "Hot, 5 min standstill in Drive, responding load", s.holds > 0 && a < 5, "out of battery %.2f Ah, %.0f hold-offs", a, s.holds);

    begin(0.97, 93); s.in.req = RESP; s.in.i_batt_ok = false; start(5); go(1800, 650);
    s.in.req = ALL_ON; go(1800, 650);
    result("D5", "Hot scene, current lost, everything on", s.ddmax < 5 && held_cnt() >= 2, "out of battery %.2f Ah, %.0f held", s.ddmax, held_cnt());
    begin(0.97, 93); s.in.req = ALL_ON; s.in.v_stud_ok = false; start(5); go(3600, 650);
    result("D6", "Hot scene, voltage lost, everything on", s.ddmax < 5 && held_cnt() >= 2, "out of battery %.2f Ah, %.0f held", s.ddmax, held_cnt());

    begin(0.60, 93); s.in.req = ALL_ON; start(1); go(60, 650); drive(60, 1600); s.tlowmax = 0; s.vmin = 99; stop(120);
    result("D7", "Battery at 60 %, hot, red light, everything on: voltage trip", s.tlowmax <= 10.001, "longest below 12.1 V %.1f s, lowest %.2f V", s.tlowmax, s.vmin);
    begin(0.60, 93); s.in.req = ALL_ON; s.in.fi_inhibit = true; start(1); go(120, 650);
    result("D7s", "As D7 at engine start, no fast idle: 10 s blanking governs", s.tlowmax <= 16, "longest below 12.1 V %.1f s, lowest %.2f V", s.tlowmax, s.vmin);

    begin(0.97, 93); s.alt = 0.80; s.in.req = ALL_ON; start(5); go(7200, 650);
    result("D8", "Alternator 20 % weak, hot scene, everything on, 2 h", s.ddmax < 5, "out of battery %.2f Ah, %.0f hold-offs", s.ddmax, s.holds);

    begin(0.97, 25); s.in.req = (ALL_ON & ~(B(20)|B(13)|B(1)|B(11)|B(7))); s.in.eng_state = 0; go(290, 0); a = held_cnt(); go(30, 0); b = held_cnt();
    result("D9", "Engine off 5 min: C then B go off, A stays", a == 0 && b == 7 && !s.out.alarm, "%.0f held at 290 s, %.0f at 320 s", a, b);
    begin(0.72, 25); s.in.req = ALL_ON & ~B(13); s.in.eng_state = 0; i = 0; while (s.v >= 12.0 && i++ < 30000) step(0);
    t0 = s.t; i = 0; while (held_cnt() == 0 && i++ < 30000) step(0);
    a = s.t - t0; t0 = -1; i = 0;
    while (!s.out.alarm && i++ < 200000) step(0);
    b = s.v;
    result("D10", "Engine off, low battery: 12.0 V for 10 s trips, then buzzer", a >= 10 && a < 12 && b > 11.75 && b < 11.80 && s.out.status == 2, "first hold-off at +%.1f s, buzzer at %.2f V", a, b);

    begin(0.97, 93); s.in.req = ALL_ON; start(5); s.in.fi_inhibit = true; i = 0; while ((s.out.out_en & B(14)) && i++ < 9000) step(650);
    a = held_cnt(); s.in.rear_door = true; step(650); b = (s.out.out_en & B(14)) ? 0.1 : 99;
    go(20, 650);
    result("D11", "Rear door opens 0.1 s after CH14 is held off: back at once", b < 1 && (s.out.out_en & B(14)) && !(s.out.out_en & B(19)), "%.0f held, back in %.1f s", a, b);

    begin(0.97, 93); s.in.req = ALL_ON; start(5); i = 0; while ((s.out.out_en & B(13)) && i++ < 9000) step(650);
    t0 = s.t; go(5, 650); s.in.req &= ~B(13); go(1, 650); s.in.req |= B(13);
    i = 0; do step(650); while (!(s.out.out_en & B(13)) && i++ < 9000);
    result("D12", "Crew cycles the inverter switch while it is held off", s.t - t0 >= 29.9 && s.t - t0 < 30.3, "back %.1f s after hold-off", s.t - t0, 0);

    begin(0.97, 93); s.in.req = ALL_ON; start(5); go(300, 650); a = held_cnt();
    s.in.v_stud_ok = s.in.i_batt_ok = false; go(60, 650); stop(60); drive(700, 2000); b = held_cnt(); scene(); go(10, 650);
    result("D13", "Both signals lost: nothing more off, nothing back, fast idle kept", a == b && s.out.fi_req && s.out.faults == 3, "%.0f held before, %.0f after", a, b);

    begin(0.97, 25); s.in.req = ALL_ON & ~(B(21)|B(13)|B(22)|B(18)|B(14)); start(5); go(60, 650);
    a = 0;
    for (i = 0; i < 6; i++) {           /* break each permissive in turn */
        double t1;
        if (i == 0) s.in.in_park = false;
        if (i == 1) s.in.park_brake = false;
        if (i == 2) s.in.svc_brake = true;
        if (i == 3) s.in.veh_kph = 1;
        if (i == 4) s.in.fi_inhibit = true;
        if (i == 5) s.in.eng_state = 0;
        step(650); if (s.out.fi_req) a++;
        scene(); s.in.fi_inhibit = false; s.in.eng_state = 2;
        t1 = s.t; while (!s.out.fi_req && s.t - t1 < 9) step(650);
        if (s.t - t1 < 2.0 || s.t - t1 > 2.2) a++;
    }
    result("D14", "Each fast idle permissive broken in turn: drops, 2 s to return", a == 0, "%.0f misses, 6 tried", a, 0);

    begin(0.97, 93); s.in.req = ALL_ON & ~(B(13)|B(21)); start(310); a = held_cnt(); s.in.eng_state = 2; go(400, 650); b = held_cnt();
    result("D15", "Held off by engine-off rule, then started: all back", a == 7 && b == 0, "%.0f held at start, %.0f at 400 s", a, b);
}

/* Literal FR-214-12 at a red light with nothing in class B or C switched on */
static void a_only_light(void)
{
    double t0;
    begin(0.97, 93); s.in.req = CLASS_A; start(5); drive(300, 1600); t0 = s.t;
    while (s.out.status != 3 && s.t - t0 < 120) stop(0.1);
    result("D16", "Hot red light, class A only: critical and buzzer (as FR-214-12 reads)", s.out.alarm, "%.0f s into the stop, net %+.1f A", s.t - t0, s.ib);
}

/* How long the truck can stand hot at curb idle with fast idle not allowed.
 * No load manager can stop this: what is left is chassis base and class A. */
static void stuck(const char *what, uint32_t req)
{
    double t0;
    begin(0.97, 93); s.in.req = req; start(5); drive(300, 1600); t0 = s.t;
    while (s.ddown < 5 && s.t - t0 < 7200) stop(1);
    printf("info      %-58s net %+.1f A at the end, 5 Ah at %.1f min%s, status %d\n", what, s.ib, (s.t - t0) / 60, s.ddown < 5 ? " (not reached)" : "", s.out.status);
    total_bad += nviol() != 0;
}

/* ---- random hours ------------------------------------------------------ */
static void fuzz(int runs)
{
    int r, i, v[17] = {0}, over_bc = 0, over_a = 0, low_bc = 0, low_a = 0, blind = 0, early = 0, offr = 0, lowr = 0, estr = 0; long holds = 0;
    double dmax = 0; unsigned long steps = 0;
    printf("\nRandom hours\n");
    for (r = 0; r < runs; r++) {
        double hot = 25 + 68 * rnd(), end = 3600; uint32_t pool = ALL_ON;
        int fault = r % 4;                  /* 0 none, 1 V lost, 2 I lost, 3 comes and goes */
        begin((fault == 1 || fault == 3 ? 0.80 : 0.60) + (fault == 1 || fault == 3 ? 0.19 : 0.39) * rnd(), hot);
        s.alt = 0.95 + 0.10 * rnd(); s.scale = 0.96 + 0.06 * rnd();
        s.in.req = (CLASS_A | ((uint32_t)(rnd() * 16777216.0) | (uint32_t)(rnd() * 16777216.0))) & pool;
        start(rnd() < 0.2 ? 330 : 10);
        while (s.t < end) {
            double x = rnd();
            if (fault == 1) s.in.v_stud_ok = s.t < 600;
            if (fault == 2) s.in.i_batt_ok = s.t < 600;
            if (fault == 3) { s.in.v_stud_ok = rnd() > 0.2; s.in.i_batt_ok = rnd() > 0.2; }
            if (rnd() < 0.15) s.in.req ^= B(13 + (int)(rnd() * 10)) & ALL_ON;
            s.in.rear_door = false;
            if (x < 0.25) { scene(); s.in.rear_door = rnd() < 0.4; go(20 + 300 * rnd(), 650); s.in.rear_door = false; }
            else if (x < 0.60) drive(20 + 120 * rnd(), 1300 + 700 * rnd());
            else if (x < 0.97) { drive(15, 1500); stop(5 + 55 * rnd()); }
            else { scene(); s.in.eng_state = 0; go(5 + 400 * rnd(), 0); s.in.eng_state = 1; go(1.5, 0); s.in.eng_state = 2; }
        }
        for (i = 0; i < 17; i++) v[i] += s.viol[i];
        if (s.ddmax_bc > 5) over_bc++; else if (s.ddmax > 5) over_a++;
        if (s.tlow_bc > 10.001) { if (s.v_blind) blind++; else low_bc++; } else if (s.tlowmax > 10.001) low_a++;
        if (s.ddmax > dmax) dmax = s.ddmax;
        holds += s.holds; steps += s.steps; early += s.early_rehold; offr += s.off_rehold; lowr += s.low_rehold; estr += s.est_rehold;
        if (nviol()) { printf("      run %d: air %.0f C, fault mode %d\n", r, hot, fault); total_bad++; }
    }
    printf("%d runs, %lu steps, %ld hold-offs\n", runs, steps, holds);
    printf("rule breaks by FR-214 item:");
    for (i = 2; i < 17; i++) if (i != 7 && i != 16 && i != 11) printf("  %02d:%d", i, v[i]);
    printf("\nsame load held off twice in 10 min, steady crew demand:\n");
    printf("   engine running both times, or no need for it:                 %d\n", v[8]);
    printf("   second one ordered by 11, engine off again:                   %d\n", offr);
    printf("   first by 11, then battery at 3.5 Ah or voltage low after start: %d\n", lowr);
    printf("   the same, current lost at some time, so amp-hours are estimated: %d\n", estr);
    printf("   (crew switched a load or a door moved in between:             %d)\n", early - v[8] - offr - lowr - estr);
    printf("runs over 5 Ah with a class B or C load still on:  %d\n", over_bc);
    printf("runs over 5 Ah on class A alone:                   %d  (worst run %.2f Ah)\n", over_a, dmax);
    printf("runs below 12.1 V for over 10 s, B or C still on:  %d\n", low_bc);
    printf("   the same, voltage signal lost so it was inferred: %d\n", blind);
    printf("runs below 12.1 V for over 10 s on class A alone:  %d\n", low_a);
    if (over_bc || low_bc) total_bad++;
}

int main(int argc, char **argv)
{
    verbose = argc > 1 && !strcmp(argv[1], "-v");
    directed();
    a_only_light();
    printf("\nStanding hot in Drive, 650 rpm, no fast idle\n");
    stuck("Everything on", ALL_ON);
    stuck("Responding load of the recorded call (no suction)", RESP);
    stuck("All class A, no class B or C", CLASS_A);
    stuck("Class A less siren and suction", CLASS_A & ~(B(2)|B(5)));
    fuzz(5000);
    printf("\n%s\n", total_bad ? "CHECKS FAILED" : "ALL CHECKS PASSED");
    return total_bad != 0;
}
