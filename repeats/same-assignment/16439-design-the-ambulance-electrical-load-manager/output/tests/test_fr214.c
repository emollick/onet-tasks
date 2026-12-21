/* ------------------------------------------------------------------------
 * test_fr214.c   Desktop checks of load_mgr against FR-214 Rev C
 *
 * Covers what the recorded call does not reach. Same electrical model as
 * bench_sim.c, but alternator fixed at any temperature (93 C worst case),
 * load amps and battery charge set per test, and every step checked by rules
 * written from FR-214, not from load_mgr.c.
 *
 *   gcc -std=c99 -O2 -Wall -Wextra -I.. -o test_fr214 test_fr214.c ../load_mgr.c -lm
 *   (load_mgr.h must be on the include path)         ./test_fr214
 * ------------------------------------------------------------------------ */
#include <stdio.h>
#include <string.h>
#include <math.h>
#include "load_mgr.h"

/* ---- electrical model: TR-0418, LL-S153 Rev F ------------------------- */
static const float rpmx[10] = {1500,1800,2000,2500,3000,3500,4000,5000,6000,7000};
static const float a25[10]  = { 112, 174, 206, 262, 294, 314, 334, 350, 360, 363};
static const float a93[10]  = {  88, 148, 178, 226, 255, 277, 299, 317, 327, 330};
static const float amp[24]  = {31.5f,8.5f,12,4.2f,8.8f,1.4f,17.5f,11,5.6f,5.5f,23,6,
                               46,8,0,11.5f,11.5f,6.5f,9,34,7.5f,3,0,0};
static const int order[9]   = {21,13,22,18,14,19,17,16,20};
static const int minoff[25] = {0,0,0,0,0,0,0,0,0,0,0,0,0,30,10,0,10,10,10,10,180,10,10,0,0};
#define CL_A   0x000FFFu
#define CL_B   (LM_CH(16)|LM_CH(17)|LM_CH(19)|LM_CH(20))
#define CL_C   (LM_CH(13)|LM_CH(14)|LM_CH(18)|LM_CH(21)|LM_CH(22))
#define ALL_ON (CL_A|CL_B|CL_C)
#define RESP   ((CL_A & ~LM_CH(5)) | LM_CH(13) | LM_CH(19) | LM_CH(20) | LM_CH(21)) /* log, t = 102 s */

static float tab(const float *y, float x)
{
    int i = 0;
    if (x < 1500) return 0;
    if (x >= 7000) return y[9];
    while (x > rpmx[i+1]) i++;
    return y[i] + (y[i+1]-y[i])*(x-rpmx[i])/(rpmx[i+1]-rpmx[i]);
}

static lm_in_t in; static lm_out_t out, po; static lm_in_t pi;
static float soc, vp, rpm, v, ib, t, ah, ahmin, vmin, tlow, tlowmax, talt, scale, drive_rpm;
static float t_off[25], first_below5; static int held[25], nheld[25], win_bad;
static float tperm, trun; static int bad[17]; static int steady;
static int nfail;
static unsigned rs = 12345u;
static float rnd(void) { rs = rs*1103515245u + 12345u; return (float)((rs>>16)&0x7FFF)/32767.0f; }

static void start(float soc0, float alt_c, float sc)
{
    memset(&in,0,sizeof in); memset(&out,0,sizeof out); memset(&po,0,sizeof po); memset(&pi,0,sizeof pi);
    soc=soc0; vp=0; rpm=0; v=12.8f; ib=0; t=0; ah=ahmin=0; vmin=99; tlow=tlowmax=0; talt=alt_c; scale=sc;
    memset(held,0,sizeof held); memset(nheld,0,sizeof nheld); win_bad=0; memset(bad,0,sizeof bad);
    for (int c=0;c<25;c++) t_off[c]=-1e6f;
    tperm=0; trun=0; steady=1; drive_rpm=1500; first_below5=-1; 
    in.v_stud_ok=in.i_batt_ok=true; in.in_park=in.park_brake=true;
    lm_init();
}

static int permit(const lm_in_t *x)
{ return x->eng_state==LM_ENG_RUN && x->in_park && x->park_brake && !x->svc_brake && !x->fi_inhibit && x->veh_kph<0.5f; }

/* one 100 ms step: model, controller, rule check */
static void step(void)
{
    float tgt = in.eng_state==LM_ENG_RUN ? (in.veh_kph>0.5f ? drive_rpm : 650) : in.eng_state==LM_ENG_CRANK ? 180 : 0;
    float cap=0, load, net, oc=11.80f+1.05f*soc;
    if (permit(&in) && out.fi_req && out.fi_rpm>tgt) tgt=out.fi_rpm;
    if (in.eng_state!=LM_ENG_RUN) rpm=tgt;
    else rpm = rpm<tgt ? fminf(tgt,rpm+25) : fmaxf(tgt,rpm-40);
    if (in.eng_state==LM_ENG_RUN) { float w=(talt-25)/68; cap=tab(a25,rpm*3)*(1-w)+tab(a93,rpm*3)*w; }
    load = in.eng_state==LM_ENG_RUN ? 57 : 14;
    for (int c=0;c<24;c++) if (out.out_en>>c & 1) load+=amp[c]*scale;
    if (in.eng_state==LM_ENG_CRANK) load+=420;
    net=cap-load;
    if (net>=0 && in.eng_state==LM_ENG_RUN) {
        float acc=fminf(60,3+420*(1-soc)); ib=fminf(acc,net);
        v=oc+0.25f+(14-oc-0.25f)*ib/acc; vp-=0.1f*vp/60;
    } else { ib=net; vp+=0.1f*(-ib*0.0016f-vp)/60; v=oc+ib*0.0026f-vp; }
    soc=fminf(1,soc+ib*0.1f/3600/200);
    if (in.eng_state==LM_ENG_RUN) {
        if (pi.eng_state!=LM_ENG_RUN) ah=0;
        ah=fminf(0,ah+ib*0.1f/3600); ahmin=fminf(ahmin,ah); vmin=fminf(vmin,v);
        if (ah<-5 && first_below5<0) first_below5=t;
        tlow = v<12.1f ? tlow+0.1f : 0; tlowmax=fmaxf(tlowmax,tlow);
    }
    in.eng_rpm=(uint16_t)rpm;
    in.v_stud=in.v_stud_ok ? v+0.04f*(2*rnd()-1) : 0;
    in.i_batt=in.i_batt_ok ? ib+2*(2*rnd()-1) : 0;
    lm_step(&in,&out);

    /* ---- rules, each tagged with its FR-214 number ---- */
    int p=permit(&in), changes=0;
    trun = in.eng_state==LM_ENG_RUN ? trun+0.1f : 0;
    tperm = p ? tperm+0.1f : 0;
    if ((in.req&CL_A)!=(out.out_en&CL_A)) bad[2]++;
    if (out.fi_req && !p) bad[4]++;
    if (out.fi_req && !po.fi_req && tperm<2.05f) bad[4]++;
    if (p && tperm>2.25f && !out.fi_req) bad[4]++;
    if (out.fi_rpm!=1200) bad[5]++;
    if (out.out_en & ~in.req) bad[1]++;
    for (int k=0;k<9;k++) {
        int c=order[k]; uint32_t b=LM_CH(c);
        int was=(pi.req&b)&&(po.out_en&b), now=(in.req&b)&&(out.out_en&b);
        int door=(c==14&&in.rear_door);
        if (door && (in.req&b) && !now) bad[15]++;
        if (was && (in.req&b) && !now) {                              /* hold-off */
            changes++;
            if (t-t_off[c]<600 && steady && c!=14) win_bad++;
            t_off[c]=t; nheld[c]++; held[c]=1;
            for (int j=0;j<k;j++) {                                   /* order, class */
                uint32_t e=LM_CH(order[j]);
                if ((in.req&e)&&(out.out_en&e)&&!(order[j]==14&&in.rear_door)) bad[6]++;
            }
            if (in.eng_state==LM_ENG_CRANK || (in.eng_state==LM_ENG_RUN && trun<10.0f)) bad[10]++;
            if (!in.v_stud_ok && !in.i_batt_ok) bad[13]++;
            if (tperm>0.05f && tperm<6.5f) bad[3]++;
        }
        if (held[c] && now) {                                          /* back on */
            if (!door && t-t_off[c]<minoff[c]-0.06f) bad[9]++;
            if ((pi.req&b) && !door) {                                 /* by the manager */
                changes++;
                if (held[c]==1) for (int j=k+1;j<9;j++) if ((in.req&LM_CH(order[j])) && !(out.out_en&LM_CH(order[j])) && held[order[j]]==1) bad[8]++;
                if (held[c]==1 && !in.v_stud_ok && !in.i_batt_ok) bad[13]++;
                if (held[c]==1 && in.eng_state!=LM_ENG_RUN) bad[10]++;
            }
            held[c]=0;
        }
        if (held[c] && !(in.req&b)) held[c]=2;                         /* crew released */
    }
    if (changes>1 && steady) bad[6]++;
    if (out.faults != ((in.v_stud_ok?0:1)|(in.i_batt_ok?0:2))) bad[13]++;
    if (out.status==LM_ST_CRITICAL && !out.alarm) bad[12]++;
    if (in.eng_state==LM_ENG_RUN && out.alarm && out.status!=LM_ST_CRITICAL) bad[12]++;
    pi=in; po=out; t+=0.1f;
}
static void run(float s) { int n=(int)(s*10+0.5f); while(n-->0) step(); }
static void engine_on(float hold) { in.eng_state=LM_ENG_CRANK; run(2); in.eng_state=LM_ENG_RUN; run(hold); }
static void drive(float s) { in.in_park=in.park_brake=false; in.svc_brake=false; in.veh_kph=50; run(s); }
static void stop_light(float s) { in.in_park=in.park_brake=false; in.veh_kph=0; in.svc_brake=true; run(s); }
static void scene(float s) { in.veh_kph=0; in.in_park=in.park_brake=true; in.svc_brake=false; run(s); }
static int nbad(void) { int s=0; for (int i=0;i<17;i++) s+=bad[i]; return s; }
static int nh(void) { int s=0; for (int i=0;i<25;i++) s+=nheld[i]; return s; }
static int on(int c) { return (out.out_en & LM_CH(c))!=0; }
/* a case where FR-214-07 runs out of loads to hold off: reported, not passed */
static void limit(const char *id, const char *what) { printf("%-4s %-6s %s\n","LIM",id,what); if (nbad()) nfail++; }
static void verdict(const char *id, const char *what, int ok)
{
    int b=nbad(); if (!ok||b) nfail++;
    printf("%-4s %-6s %s", (ok&&!b)?"ok":"FAIL", id, what);
    if (b) { printf("   [rule hits:"); for (int i=0;i<17;i++) if (bad[i]) printf(" %02d:%d",i,bad[i]); printf("]"); }
    printf("\n");
}

int main(void)
{
    char m[300]; int i,ok;

    /* 04 each permissive */
    start(0.97f,93,1); in.req=CL_A; engine_on(0);
    run(1.9f); ok=!out.fi_req; run(0.3f); ok&=out.fi_req;
    for (i=0;i<6;i++) {
        for (int q=0;q<2;q++) {
            switch (i) {
            case 0:  in.in_park=q;                            break;
            case 1:  in.park_brake=q;                         break;
            case 2:  in.svc_brake=!q;                         break;
            case 3:  in.fi_inhibit=!q;                        break;
            case 4:  in.veh_kph=q?0:2.0f;                     break;
            default: in.eng_state=q?LM_ENG_RUN:LM_ENG_OFF;    break;
            }
            if(!q){ step(); ok&=!out.fi_req; run(1); } else { run(1.9f); ok&=!out.fi_req; run(0.3f); ok&=out.fi_req; }
        }
    }
    in.svc_brake=true; step(); in.svc_brake=false; run(1.5f); in.svc_brake=true; step(); in.svc_brake=false;
    run(1.9f); ok&=!out.fi_req; run(0.3f); ok&=out.fi_req;
    verdict("04","each of six permissives incl. chassis inhibit: drop in one 100 ms step, back after 2 s unbroken",ok);

    /* 05/07/08 hot night */
    start(0.97f,93,1); in.req=ALL_ON; engine_on(0); scene(7200);
    sprintf(m,"93 C, everything on, on scene 2 h: off=%s%s only, each once; battery %+.1f A; worst %.2f Ah; low V %.2f",
            on(21)?"":"USB ",on(13)?"":"inverter",ib,-ahmin,vmin);
    verdict("05-08",m,!on(21)&&!on(13)&&nh()==2&&!win_bad&&ahmin>-5&&tlowmax<10&&ib>=-1);

    /* tolerance spread, each signal loss */
    for (int f=0;f<3;f++) {
        float w=0,tl=0; int most=0,wb=0,rb=0;
        for (int s0=0;s0<3;s0++) for (int a=0;a<3;a++) for (int sc=0;sc<5;sc++) {
            start(0.60f+0.185f*(float)s0,25+34*(float)a,0.9f+0.05f*(float)sc); in.req=ALL_ON; engine_on(0); scene(60);
            if (f==1) in.i_batt_ok=false;
            if (f==2) in.v_stud_ok=false;
            scene(7200);
            w=fminf(w,ahmin); tl=fmaxf(tl,tlowmax); if(nh()>most)most=nh(); for(i=0;i<25;i++) if(nheld[i]>wb) wb=nheld[i]; rb+=nbad();
        }
        memset(bad,0,sizeof bad);
        sprintf(m,"on scene 2 h, everything on, 45 cases (60/78/97%% charge, 25/59/93 C, amps -10..+10%%), %s: worst %.2f Ah, %.1f s < 12.1 V, most loads held off %d, most times any one %d",
                f==0?"both signals":f==1?"current lost":"voltage lost",-w,tl,most,wb);
        verdict("07/08",m,w>-5&&tl<=10.05f&&wb<=1&&!rb);
    }

    /* 16 60 s stop, hot, responding load */
    for (int f=0;f<3;f++) {
        start(0.97f,93,1); in.req=RESP; engine_on(0); drive(120);
        if (f==1) in.i_batt_ok=false;
        if (f==2) in.v_stud_ok=false;
        drive(30); float a0=ah; stop_light(60); float used=a0-ah; float vm=v; drive(60);
        sprintf(m,"60 s stop, 93 C, responding load %.1f A, %s: used %.2f Ah, %.2f V at the end, hold-offs %d",
                279.7f,f==0?"both signals":f==1?"current lost":"voltage lost",used,vm,nh());
        verdict("16",m,nh()==0);
    }
    float lo=0; for (float s=0.97f;s>0.5f;s-=0.01f) { start(s,93,1); in.req=RESP; engine_on(0); drive(120); stop_light(60); if (nh()) break; lo=s; }
    sprintf(m,"same stop, lowest battery charge that still rides it out: %.0f %%",lo*100); verdict("16",m,lo<=0.80f);

    /* stop-and-go, 93 C */
    for (int f=0;f<3;f++) {
        start(0.97f,93,1); in.req=RESP; engine_on(0); float tfirst=-1;
        if (f==1) in.i_batt_ok=false;
        if (f==2) in.v_stud_ok=false;
        for (i=0;i<60;i++) { drive(60); stop_light(60); if (nh()&&tfirst<0) tfirst=t; }
        sprintf(m,"stop-and-go 2 h, 60 s stop / 60 s moving, 93 C, %s: first hold-off %.0f min, %d in 2 h, repeats in 10 min %d, worst %.2f Ah",
                f==0?"both signals":f==1?"current lost":"voltage lost",tfirst/60,nh(),win_bad,-ahmin);
        verdict("07/08",m,!win_bad&&ahmin>-5);
    }

    /* long curb idle: foot on brake / chassis inhibit */
    for (int k=0;k<6;k++) {
        uint32_t rq[3]={ALL_ON,RESP,CL_A}; const char *nm[3]={"everything","responding load","class A only"};
        start(0.97f,k<3?93:25,1); in.req=rq[k%3]; in.fi_inhibit=true; engine_on(0); scene(1); float tc=-1,ta=-1;
        for (i=0;i<36000;i++) { step(); if (tc<0&&out.status==LM_ST_CRITICAL) tc=t; if(ta<0&&!(out.out_en&(CL_B|CL_C))&&(in.req&(CL_B|CL_C))) ta=t; }
        sprintf(m,"curb idle 1 h, no fast idle, %d C, %s: B and C all off %.0f s, critical %.0f s, 5 Ah passed at %.0f s, steady %.1f A (-1 = never)",
                k<3?93:25,nm[k%3],ta,tc,first_below5,ib);
        if (first_below5>0) limit("07/12",m); else verdict("07/12",m,1);
    }
    for (int f=1;f<3;f++) {
        start(0.97f,93,1); in.req=ALL_ON; in.fi_inhibit=true; engine_on(0); if(f==1)in.i_batt_ok=false; else in.v_stud_ok=false;
        for (i=0;i<36000&&out.status!=LM_ST_CRITICAL;i++) step();
        sprintf(m,"same, everything on, %s: critical at %.0f s with %.2f Ah used",f==1?"current lost":"voltage lost",t,-ah);
        verdict("07/12",m,out.status==LM_ST_CRITICAL&&ah>-5);
    }

    /* weak battery at curb idle: 12.1 V for 10 s */
    for (int f=0;f<3;f++) { float smin=1;
        for (float s=0.97f;s>0.40f;s-=0.01f) { start(s,93,1); in.req=CL_A; in.fi_inhibit=true; engine_on(30);
            if(f==1)in.i_batt_ok=false;
            if(f==2)in.v_stud_ok=false;
            tlowmax=0; ah=0; steady=0; in.req=ALL_ON; step(); steady=1; run(240); if (tlowmax>10) break; smin=s; }
        sprintf(m,"everything switched on at curb idle, 93 C, %s: 12.1 V / 10 s held down to %.0f %% charge",f==0?"both signals":f==1?"current lost":"voltage lost",smin*100);
        verdict("07",m,smin<0.85f);
    }

    /* 09/14 crew toggles the A/C and the inverter while held off */
    start(0.97f,93,1); in.req=ALL_ON; in.fi_inhibit=true; engine_on(0); while(on(20)) step();
    float th=t-0.1f; run(5); steady=0; in.req&=~LM_CH(20); run(1); in.req|=LM_CH(20); step(); steady=1; in.fi_inhibit=false; while(!on(20)&&t<th+400) step();
    sprintf(m,"A/C held off, crew switches off and on 5 s later: back %.1f s after hold-off",t-0.1f-th);
    verdict("09/14",m,fabsf(t-0.1f-th-180)<0.35f);

    /* 10 low voltage through crank and 10 s */
    start(0.55f,93,1); in.req=ALL_ON; in.fi_inhibit=true; run(5); in.eng_state=LM_ENG_CRANK; run(12); in.eng_state=LM_ENG_RUN; run(9.9f);
    ok=nh()==0; run(6); sprintf(m,"12 s crank, 55%% battery, everything on: none held off until 10 s after start, then %d in 6 s",nh());
    verdict("10",m,ok&&nh()>0);

    /* 11 */
    start(0.97f,30,1); in.req=LM_CH(3)|LM_CH(7)|LM_CH(8)|LM_CH(10)|CL_C|CL_B; in.req&=~LM_CH(20); run(299.8f); ok=nh()==0; run(40);
    sprintf(m,"engine off, normal bay load: none before 5 min, C then B all off by %.0f s, class A on",t_off[16]); verdict("11",m,ok&&nh()==8&&!(out.out_en&(CL_B|CL_C)));
    start(0.40f,30,1); in.req=ALL_ON; while(nh()==0&&t<400) step();
    sprintf(m,"engine off, 40%% battery: first hold-off at %.1f s on voltage",t); run(60);
    verdict("11",m,t<90+60);
    start(0.25f,30,1); in.req=CL_A; run(9.5f); ok=!out.alarm; run(1.5f); ok&=out.alarm; 
    start(0.25f,30,1); in.req=CL_A; run(9.5f); ok&=!out.alarm; while(!out.alarm&&t<3600) step();
    sprintf(m,"engine off, buzzer %.1f s in, stud %.2f V",t,v); verdict("11",m,out.alarm&&v<11.85f);
    start(0.97f,30,1); in.req=ALL_ON; in.rear_door=true; run(400); ok=on(14)&&nh()==8; in.rear_door=false; run(10); ok&=!on(14);
    verdict("11/15","engine off 5 min, rear door open: CH14 stays on, goes off after the door shuts",ok);

    /* 12 clears */
    start(0.97f,93,1); in.req=ALL_ON; in.fi_inhibit=true; engine_on(0); while(out.status!=3&&t<900) step();
    float tb=fmaxf(t_off[20],0); sprintf(m,"critical %.1f s after last hold-off, buzzer on",t-tb); ok=out.alarm; in.fi_inhibit=false; scene(8); ok&=!out.alarm&&out.status==2;
    verdict("12",m,ok);

    /* 13 both lost */
    start(0.97f,93,1); in.req=ALL_ON; engine_on(0); scene(60); ok=nh()==2; in.v_stud_ok=in.i_batt_ok=false; stop_light(600); scene(900);
    ok&=nh()==2&&out.fi_req&&!on(13); steady=0; in.req&=~LM_CH(13); step(); in.req|=LM_CH(13); step(); ok&=on(13); steady=1;
    verdict("13","both signals lost 25 min incl. 10 min at curb idle: no change, fast idle still asked for, crew re-request honoured",ok);

    /* 15 */
    start(0.97f,93,1); in.req=ALL_ON; in.fi_inhibit=true; engine_on(0); while(on(14)&&t<900) step(); run(1); in.rear_door=true; step(); ok=on(14); int n0=nheld[14];
    run(120); ok&=on(14)&&!on(19)&&nheld[14]==n0; verdict("15","CH14 held off, door opens 1 s later: on in the same step, next hold-off is CH19",ok);

    /* random: everything moves */
    int tot[17]={0}; long hrs=0; int nho=0;
    for (int r=0;r<400;r++) {
        start(0.5f+0.5f*rnd(),25+68*rnd(),0.9f+0.2f*rnd()); steady=0; in.req=ALL_ON; engine_on(0);
        for (i=0;i<18000;i++) {
            float x=rnd()*rnd(), y=rnd(); uint32_t b=LM_CH(1+(int)(rnd()*23.9f));
            if (x<0.00006f) in.req^=b;
            if (y<0.0008f) in.svc_brake=!in.svc_brake; else if (y<0.0012f) in.in_park=!in.in_park;
            else if (y<0.0016f) in.park_brake=!in.park_brake; else if (y<0.0018f) in.fi_inhibit=!in.fi_inhibit;
            else if (y<0.0026f) in.veh_kph=in.veh_kph>0?0:40; else if (y<0.0030f) in.rear_door=!in.rear_door;
            else if (y<0.0031f) in.v_stud_ok=!in.v_stud_ok; else if (y<0.0032f) in.i_batt_ok=!in.i_batt_ok;
            else if (y<0.0033f) in.eng_state=(uint8_t)(rnd()*2.99f); else if (y<0.0045f) in.eng_state=LM_ENG_RUN;
            step();
        }
        hrs++; nho+=nh(); for (int q=0;q<17;q++) tot[q]+=bad[q];
    }
    memcpy(bad,tot,sizeof tot);
    sprintf(m,"random switching, gear, brake, door, engine and signal faults, %ld runs of 30 min, %d hold-offs: every rule above checked every 100 ms",hrs,nho);
    verdict("all",m,1);

    printf("\n%s  (LIM = 5 Ah passed with nothing left to hold off, see design sheet 1.3)\n", nfail?"FAILURES":"no failures");
    return nfail!=0;
}
