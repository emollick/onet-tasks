# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FR-214\_RevC\_Load\_Manager\_S153.docx

[Open the file](inputs/FR-214_RevC_Load_Manager_S153.docx) · Word document, 39 KB

| **Rev** | **Date**   | **By**        | **Change**                                                                                                   |
|---------|------------|---------------|--------------------------------------------------------------------------------------------------------------|
| A       | 2026-04-21 | A. Washington | First issue for S153, carried over from S149 FR-151                                                          |
| B       | 2026-05-29 | A. Washington | Classes A/B/C replace single shed list; engine-off behavior added                                            |
| C       | 2026-07-02 | A. Washington | Field items from S149 (08, 09, 15). Fast idle ceiling 1250 rpm per customer. Approved O. Mitchell 2026-07-06 |

#### 1 Scope

Control of fast idle and of the switched module loads on the S153 Type I ambulance so that patient care loads stay powered and the truck always restarts. The logic runs in the BCM-24 body controller. It sits between what the crew has switched on and the high-side drivers. Amps, classes and shed order are in the S153 load list, Rev F. Alternator and battery data are in TR-0418.

#### 2 Load classes

| **Class**    | **Meaning**                                                                          |
|--------------|--------------------------------------------------------------------------------------|
| A            | Patient care, communication and primary warning. Never held off by the load manager. |
| B            | Wanted on scene. Held off only after every available class C load is already off.    |
| C            | Convenience. Held off first.                                                         |
| Chassis base | Not switched by the BCM. Always present with the engine running.                     |

#### 3 Requirements

| **FR-214-** | **Requirement**                                                                                                                                                                                                                                                                     |
|-------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 01          | Interface per load_mgr.h rev 3.0. lm_step runs every 100 ms.                                                                                                                                                                                                                        |
| 02          | Class A outputs follow the crew request in every mode, including with failed signals.                                                                                                                                                                                               |
| 03          | Where fast idle is permitted, it is tried first and given time to work before any load is held off.                                                                                                                                                                                 |
| 04          | Fast idle is requested only with the engine running, in Park, park brake set, service brake released, vehicle stopped and no chassis inhibit. The request drops within 200 ms of losing any one of these. It is not made again until all have been present for 2 s without a break. |
| 05          | One fixed fast idle set point. Use the lowest 50 rpm step at which hot (93 °C) alternator output carries chassis base, all class A and all class B loads together, plus 20 A for recharging. Not above 1250 rpm (customer noise limit).                                             |
| 06          | Loads are held off one at a time in load list order. The effect of one step is seen before the next is taken.                                                                                                                                                                       |
| 07          | With the engine running and at least one of the two battery signals good: stud voltage is not below 12.1 V for longer than 10 s, and net battery discharge does not exceed 5 Ah in any period between engine start and engine stop.                                                 |
| 08          | Loads come back one at a time in reverse order, and only when there is room for that load. A load coming back must not be what causes the next hold-off. With steady crew demand no output is held off more than once in 10 min.                                                    |
| 09          | Each output stays off at least the minimum off time in the load list once the load manager has held it off.                                                                                                                                                                         |
| 10          | No hold-off during cranking or in the first 10 s after the engine starts. Loads already held off stay off.                                                                                                                                                                          |
| 11          | Engine off, key on: class C and then class B go off in load list order once the engine has been off 5 min, or once stud voltage has been below 12.0 V for 10 s, whichever is first. Class A stays on. Buzzer below 11.8 V for 10 s.                                                 |
| 12          | Status byte per load_mgr.h. Critical means every class B and C load that can be held off is off, and the battery is still discharging by more than 5 A after 30 s. Buzzer on in critical. No buzzer for ordinary shedding.                                                          |
| 13          | Battery current lost: carry on with voltage. Stud voltage lost: carry on with current. Both lost: take no new hold-off, bring nothing back except under 14 and 15, still request fast idle when permitted. Set the fault bits in each case.                                         |
| 14          | A load the crew switches off while it is held off is released from the shed list. If switched on again it is treated as a new request, subject to 09.                                                                                                                               |
| 15          | Rear load lights (CH14) are not held off while a rear door is open. If they are already off when a door opens they come back on at once, regardless of 09. The next load in the list is used instead.                                                                               |
| 16          | An ordinary traffic stop does not cause a hold-off. Design for a single stop of 60 s with the responding load of the recorded call (call_S153-0001_20260630).                                                                                                                       |

#### 4 Software rules

- C99. Fixed-size static data only, no heap, no recursion. Single precision float is fine.

- Every number that could change between builds lives in load_mgr_cal.h with its unit. No bare thresholds in the .c file.

- No hardware access and no library calls beyond stdint and stdbool. math.h is allowed if needed.

- Builds clean with -Wall -Wextra.

## LL-S153\_RevF\_Load\_List.xlsx

[Open the file](inputs/LL-S153_RevF_Load_List.xlsx) · Excel workbook, 11 KB

**Sheet: Load list**

| S153 Type I - switched module loads |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Doc LL-S153  Rev F  2026-07-01  M. Gordon      Measured on S153-0001 at 13.8 V at the stud, warm, J. Berry 2026-06-26. Use measured amps for design. |   |   |   |   |   |   |   |
| CH | Output | Class | Shed order | Nameplate A | Measured A | Min off s | Note |
| CH01 | Emergency warning lights, primary | A |   | 36 | 31.5 |   | Light bar, grille, rear upper |
| CH02 | Siren amp and PA | A |   | 17 | 8.5 |   | Measured on wail, average |
| CH03 | Radios, MDT, modem | A |   | 20 | 12 |   | One radio transmitting |
| CH04 | Dome lights, low | A |   | 5 | 4.2 |   |   |
| CH05 | Suction aspirator | A |   | 12 | 8.8 |   |   |
| CH06 | Oxygen solenoid and alarm | A |   | 2 | 1.4 |   |   |
| CH07 | Medical 12 V outlets | A |   | 30 | 17.5 |   | Monitor, ventilator, IV pump charging |
| CH08 | Cot loader charger | A |   | 15 | 11 |   |   |
| CH09 | Module markers and tail | A |   | 8 | 5.6 |   | LED |
| CH10 | Drug cabinet, temperature controlled | A |   | 7 | 5.5 |   |   |
| CH11 | Patient HVAC blower | A |   | 28 | 23 |   | High speed |
| CH12 | Module exhaust fan | A |   | 8 | 6 |   |   |
| CH13 | Inverter, 1 kW (120 V outlets) | C | 2 | 95 | 46 | 30 | Measured with blanket warmer and laptop chargers on. 30 s for inverter restart |
| CH14 | Rear load lights | C | 5 | 10 | 8 | 10 | See FR-214-15, rear door |
| CH15 | Spare | - |   |   |   |   | Was halogen scene lights, deleted Rev D |
| CH16 | Scene lights, left | B | 8 | 14 | 11.5 | 10 | LED |
| CH17 | Scene lights, right | B | 7 | 14 | 11.5 | 10 | LED. Right goes first, left is the traffic side |
| CH18 | Dome lights, high | C | 4 | 8 | 6.5 | 10 |   |
| CH19 | Warning lights, secondary | B | 6 | 11 | 9 | 10 | Intersection and lower body |
| CH20 | Patient A/C clutch and condenser fans | B | 9 | 42 | 34 | 180 | 180 s head pressure equalize, per compressor supplier |
| CH21 | Convenience outlets, USB | C | 1 | 15 | 7.5 | 10 |   |
| CH22 | Step and ground lights | C | 3 | 4 | 3 | 10 |   |
| CH23 | Spare | - |   |   |   |   |   |
| CH24 | Spare | - |   |   |   |   |   |
|   | Total, all channels |   |   | 401 | 272 |   |   |

**Sheet: Chassis base**

| Chassis base load, not switched by BCM |   |   |   |
|---|---|---|---|
| Measured S153-0001, J. Berry 2026-06-26 |   |   |   |
| Item | Engine running A | Engine off, key on A | Note |
| Engine, transmission and emissions controls, fuel pump | 24 | 6.5 | Fuel pump off with engine off |
| Headlamps, DRL, chassis markers | 12 | 0 | Off in accessory |
| Cab HVAC blower | 15.5 | 4.5 | Drops to low with engine off |
| BCM-24, displays, logger | 3 | 3 |   |
| Cab A/C clutch | 2.5 | 0 | Chassis condenser fan is belt driven |
| Total | 57 | 14 |   |

**Sheet: Revisions**

| Rev | Date | By | Change |
|---|---|---|---|
| A | 2026-03-11 | M. Gordon | First issue, nameplate amps |
| B | 2026-04-02 | M. Gordon | Cot loader charger added CH08 |
| C | 2026-04-28 | C. Johnston | Right and left scene lights split to two channels |
| D | 2026-05-12 | M. Gordon | Halogen scene lights deleted, CH15 spare |
| E | 2026-05-29 | A. Washington | Class column added for FR-214 Rev B |
| F | 2026-07-01 | M. Gordon | Measured amps from S153-0001, minimum off times |

## S149-0562\_field\_report.eml

[Open the file](inputs/S149-0562_field_report.eml) · email, 2 KB

```
From: Otis Padilla <opadilla@brightmoorrescue.com>
To: Cheyenne Sorensen <csorensen@brightmoorrescue.com>
Cc: Christian Johnston <cjohnston@brightmoorrescue.com>
Date: Wed, 24 Jun 2026 16:47:00 -0400
Subject: S149-0562 load manager cycling, Wexmere County EMS (SR 26-0388)

Cheyenne,

Spent the day with Wexmere on 0562. Third visit for the same thing.
Nothing is broken. Batteries, alternator and grounds all test good.

What the crew sees on a long scene with everything on:

 - Inverter drops out and comes back over and over. I counted 11 times
   in 20 minutes. The blanket warmer resets every time so it never
   gets warm. Inverter relay was replaced in February and in May.
 - Voltmeter sits at 12.7, inverter drops, meter jumps to 14.0, about
   5 seconds later it comes back on and we are at 12.7 again.
 - Secondary warning lights and the A/C go off at long red lights, then
   come back on as soon as they pull away. A/C clutch is noisy now.
 - Rear load lights went dark once with the cot halfway in. The medic
   was not happy and I don't blame her.

Crew chief's words: "I don't mind losing the outlets, just make up your
mind." They would sooner have something stay off than keep blinking.

Idle on the 149 only goes to 900 on scene. At 900 with the A/C running
it can't keep up, so it is always living right on the edge.

I left the settings alone. 41 more S149s out there with the same software.

Otis Padilla
Field Service, Brightmoor Rescue Body Co.
313-555-0146
```

## TR-0418\_S153\_Charging\_System.pdf

[Open the file](inputs/TR-0418_S153_Charging_System.pdf) · PDF, 57 KB

```
--- page 1 of 2 ---
TR-0418   Brightmoor Rescue Body Co., Electrical Lab
Page 1
Test Report TR-0418: S153 charging system
Unit
Dates
Tested by
Reviewed by
S153-0001
2026-06-15 to 2026-06-19
J. Berry
C. Johnston
1. Alternator output
Alternator 360 A, serial HX360-11873. Crank pulley 8.10 in, alternator pulley 2.70 in, ratio 3.00:1. Output read at
the module power stud at 13.5 V after 20 min soak at each temperature, so harness loss is already in the
numbers. 93 °C is the air inlet temperature seen on the hot idle test with hood closed. Speeds are alternator
shaft speeds.
Shaft rpm
1500
1800
2000
2500
3000
3500
4000
5000
6000
7000
25 °C, A
112
174
206
262
294
314
334
350
360
363
93 °C, A
88
148
178
226
255
277
299
317
327
330
Output below 1500 shaft rpm was not mapped. The regulator holds 14.0 V at the stud whenever the alternator
can carry the load. Curb idle on this chassis is 650 rpm.
2. Batteries
Two group 31 AGM in parallel, 100 Ah each, 200 Ah for the pair. Open circuit voltage after 4 h rest, stud, 25 °C:
State of charge, %
100
90
80
70
60
50
Open circuit, V
12.85
12.75
12.64
12.54
12.43
12.33
Step discharge from 97 % charge, engine off, at the stud:
Discharge
At rest, V
At 1 s, V
At 60 s, V
At 180 s, V
50 A
12.82
12.69
12.63
12.60
100 A
12.82
12.56
12.45
12.38
150 A
12.82
12.42
12.26
12.16

--- page 2 of 2 ---
TR-0418   Brightmoor Rescue Body Co., Electrical Lab
Page 2
Steady charge current accepted at 14.0 V:
State of charge, %
97
95
90
85 and below
Accepted, A
16
24
45
60 (limited by regulator)
3. Fast idle response
Chassis accepts requests from 900 to 1400 rpm in 50 rpm steps. From 650 rpm the engine climbs at about 250
rpm per second. It returns to curb idle at about 400 rpm per second once the request drops, or at once on the
chassis side if Park, park brake or service brake changes.
4. Sensor noise
At the BCM inputs, steady load: stud voltage ±0.04 V, battery current ±2 A. Sign is positive into the battery.
```

## bench\_sim.c

[Open the file](inputs/bench_sim.c) · C file, 9 KB

```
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
```

## call\_S153-0001\_20260630.csv

[Open the file](inputs/call_S153-0001_20260630.csv) · CSV table, 226 KB

| Unit S153-0001 demo | Logger BCM-24 sn 00417 | 2026-06-30 20:52 local | 30C ambient | fast idle disabled | CHnn = switch request |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| t\_s | eng | rpm | park | pbrk | svc\_brk | kph | rear\_door | CH01 | CH02 | CH03 | CH04 | CH05 | CH06 | CH07 | CH08 |
| 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 2 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 3 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 4 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 5 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 6 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 7 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 8 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 9 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 10 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 11 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 12 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 13 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 14 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 15 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 16 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 17 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 18 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 19 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 20 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 21 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 22 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 23 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 24 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 25 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 26 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 27 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 28 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 29 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 30 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 31 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 32 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 33 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 34 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 35 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 36 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 37 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 38 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 39 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 40 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 41 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 42 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 43 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 44 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 45 | 1 | 180 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 46 | 1 | 180 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 |
| 47 | 2 | 686 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| 48 | 2 | 678 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| 49 | 2 | 676 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| 50 | 2 | 682 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| 51 | 2 | 680 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| 52 | 2 | 680 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| 53 | 2 | 678 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| 54 | 2 | 684 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| 55 | 2 | 684 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| 56 | 2 | 676 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |
| 57 | 2 | 680 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 |

… (3,433 more rows and more columns in the original file)

## load\_mgr.h

[Open the file](inputs/load_mgr.h) · H file, 3 KB

```
/* ------------------------------------------------------------------------
 * load_mgr.h    Electrical load manager - interface
 * Brightmoor Rescue Body Co.   Electrical & Controls
 * Platform: BCM-24 body controller (Cortex-M4F, single precision FPU)
 *
 * Rev 3.0  2026-07-06  T. Garrett   struct passing, rear door input, valid
 *                                   flags for V and I. INTERFACE IS FROZEN
 *                                   for S153 - the BCM build already uses it.
 * Rev 2.1  2023-02-14  T. Garrett   status byte for crew display
 * Rev 2.0  2021-09-30  T. Garrett   first multiplexed version (S149)
 * ------------------------------------------------------------------------ */
#ifndef LOAD_MGR_H
#define LOAD_MGR_H

#include <stdint.h>
#include <stdbool.h>

/* Output channel n (CH01..CH24) is bit n-1 in every request / enable word. */
#define LM_CH(n)      ((uint32_t)1u << ((n) - 1u))
#define LM_NUM_CH     24u

/* eng_state */
#define LM_ENG_OFF    0u      /* key on, engine not turning            */
#define LM_ENG_CRANK  1u
#define LM_ENG_RUN    2u      /* chassis reports run, idle or above     */

/* status byte to crew display */
#define LM_ST_NORMAL      0u
#define LM_ST_FAST_IDLE   1u  /* fast idle requested, nothing shed      */
#define LM_ST_SHEDDING    2u  /* one or more requested loads held off   */
#define LM_ST_CRITICAL    3u  /* see FR-214-12                          */

/* fault bits */
#define LM_FLT_VSTUD      0x01u
#define LM_FLT_IBATT      0x02u

typedef struct {
    float    v_stud;        /* V, module power stud, 10 Hz raw             */
    float    i_batt;        /* A, + = charging, - = discharging, 10 Hz raw */
    bool     v_stud_ok;     /* false = open, short or out of range         */
    bool     i_batt_ok;     /* false = sensor lost on LIN                  */
    uint16_t eng_rpm;       /* crankshaft rpm                              */
    uint8_t  eng_state;     /* LM_ENG_xxx                                  */
    float    veh_kph;
    bool     in_park;
    bool     park_brake;    /* true = set                                  */
    bool     svc_brake;     /* true = pedal pressed                        */
    bool     fi_inhibit;    /* true = chassis will not accept fast idle    */
    bool     rear_door;     /* true = either rear door open                */
    uint32_t req;           /* what the crew has switched on               */
} lm_in_t;

typedef struct {
    uint32_t out_en;        /* to high-side drivers                        */
    bool     fi_req;        /* fast idle request to chassis                */
    uint16_t fi_rpm;        /* set point, 50 rpm steps, 900-1400           */
    uint8_t  status;        /* LM_ST_xxx                                   */
    bool     alarm;         /* crew buzzer                                 */
    uint8_t  faults;        /* LM_FLT_xxx                                  */
} lm_out_t;

void lm_init(void);                                 /* once, at key-on      */
void lm_step(const lm_in_t *in, lm_out_t *out);     /* every 100 ms         */

#endif
```

## load\_mgr\_v2.c

[Open the file](inputs/load_mgr_v2.c) · C file, 2 KB

```
/* ------------------------------------------------------------------------
 * load_mgr_v2.c   Electrical load manager, S149 production logic (v2.1)
 * Brightmoor Rescue Body Co.   Electrical & Controls
 *
 * 2026-07-08  T. Garrett   moved onto the rev 3.0 interface and the S153
 *                          channel map so it builds on the bench. Logic and
 *                          numbers are as shipped on S149. For comparison
 *                          only, not for S153.
 * 2023-02-14  T. Garrett   v2.1 status byte
 * 2022-05-03  C. Johnston  shed level 12.6 -> 12.8 (SB-22-07)
 * 2021-09-30  T. Garrett   v2.0
 * ------------------------------------------------------------------------ */
#include "load_mgr.h"

#define V_SHED          12.8f
#define V_RESTORE       13.2f
#define T_SHED          30u     /* 3 s  */
#define T_RESTORE       50u     /* 5 s  */
#define FI_RPM          900u

static const uint8_t shed_list[] = { 21u, 13u, 22u, 18u, 14u, 19u, 17u, 16u, 20u };
#define N_SHED ((uint8_t)(sizeof shed_list / sizeof shed_list[0]))

static uint8_t  level;          /* how far down shed_list we are */
static uint16_t lo_cnt;
static uint16_t hi_cnt;

void lm_init(void)
{
    level  = 0u;
    lo_cnt = 0u;
    hi_cnt = 0u;
}

void lm_step(const lm_in_t *in, lm_out_t *out)
{
    uint32_t off = 0u;
    uint8_t  i;

    if (in->v_stud < V_SHED) { lo_cnt++; } else { lo_cnt = 0u; }
    if (in->v_stud > V_RESTORE) { hi_cnt++; } else { hi_cnt = 0u; }

    if ((lo_cnt >= T_SHED) && (level < N_SHED)) {
        level++;
        lo_cnt = 0u;
    }
    if ((hi_cnt >= T_RESTORE) && (level > 0u)) {
        level--;
        hi_cnt = 0u;
    }

    for (i = 0u; i < level; i++) {
        off |= LM_CH(shed_list[i]);
    }

    out->out_en = in->req & ~off;
    out->fi_req = in->in_park && in->park_brake && !in->svc_brake
                  && (in->eng_state == LM_ENG_RUN);
    out->fi_rpm = FI_RPM;
    out->status = (level > 0u) ? LM_ST_SHEDDING
                               : (out->fi_req ? LM_ST_FAST_IDLE : LM_ST_NORMAL);
    out->alarm  = false;
    out->faults = 0u;
}
```
