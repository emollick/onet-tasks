// Night Shift at Silo 9: wave and credit simulator behind the v1.0 numbers.
// Implements combat rules r7, sections 1 to 7, at 60 frames a second. Called from model.py, which compiles it.
// p = chance a trigger pull is on target. a = average acquire time in frames (r7 section 8).
// Switches for things r7 does not spell out (see the Fit sheet for how each was settled against the logs):
//   gapvar 1  after a kill the acquire time overlaps both the firing gap and the reload
//   gapvar 3  it overlaps the firing gap, but after a reload it starts once the reload is done  <- used
//   target 0  oldest bug in the lane first  <- used      target 1  the bug that will strike soonest first
//   acqdist 0 acquire time is even between two-thirds and four-thirds of its average  <- used   1 normal   2 lognormal
#include <math.h>
#include <string.h>
#include <stdint.h>
static uint64_t s0=88172645463325252ULL,s1=362436069ULL;
void seed(uint64_t x){s0=x*0x9E3779B97F4A7C15ULL+1;s1=x^0xD1B54A32D192ED03ULL;if(!s1)s1=1;for(int i=0;i<20;i++){uint64_t a=s0,b=s1;s0=b;a^=a<<23;s1=a^b^(a>>17)^(b>>26);}}
static inline double U(void){uint64_t a=s0,b=s1;s0=b;a^=a<<23;s1=a^b^(a>>17)^(b>>26);return ((s1+b)>>11)*(1.0/9007199254740992.0);}
static double N(void){double u=U(),v=U();if(u<1e-300)u=1e-300;return sqrt(-2*log(u))*cos(6.283185307179586*v);}
typedef struct { // one build
 int dmg[4],pel[4],itv[4],mag[4],rel[4];
 int hp[5],arm[5],win[5];            // win already multiplied by operator setting
 int nb[20][3]; signed char lane[20][3][96]; // bug lists: [w][0]=solo, [1]=left,[2]=right
 int spc[20]; double trav[20];
 int starth,maxh; double thr; int ssh,ssmax,crateh,cratew,mercy; double hpsc; int trans;
 int acqdist, gapvar, target; double acqsd;
} Cfg;
typedef struct {double p,a;int g;int h;int ss;int alive; int shots,hits,lost,gain; double t; int ws,wh,wl,wg; double wsecs; double lastloss;} Pl;
static inline double acq(const Cfg*c,double m){double x; if(c->acqdist==0) return m*(1-c->acqsd+2*c->acqsd*U()); if(c->acqdist==2) return m*exp(c->acqsd*N()-0.5*c->acqsd*c->acqsd); x=m*(1+c->acqsd*N()); return x<3?3:x;}
// one lane; returns clear time (frames) or death time, sets *dead
static double lane(const Cfg*c,int w,int li,int np,Pl*q,int*dead){
 int n=c->nb[w][li]; const signed char*L=c->lane[w][li]; int g=q->g;
 double hp[96],sp[96],nx[96]; char al[96];
 for(int i=0;i<n;i++){int e=L[i]; double h=c->hp[e]; if(np==2){h=floor(h*c->hpsc+1e-9); if(e==4)h/=2;} hp[i]=h; sp[i]=(double)i*c->spc[w]; nx[i]=sp[i]+c->win[e]; al[i]=1;}
 int mag=c->mag[g],left=n; double t=0,ready=0; double last=q->lastloss; *dead=0; q->ws=q->wh=q->wl=0;
 int cur=-1; double shot=0;
 #define STRIKES(T) for(;;){int b=-1;double m=T; for(int i=0;i<n;i++) if(al[i]&&nx[i]<=m){ if(b<0||nx[i]<nx[b]){b=i;m=nx[i];} } if(b<0)break; double ts=nx[b]; nx[b]+=2*c->win[(int)L[b]]; if(ts-last>=c->mercy-1e-9){last=ts;q->h--;q->wl++; if(q->h<=0){*dead=1;q->lastloss=last;return ts;}}}
 while(left){
   if(cur<0){ // choose target
     double best=1e18; int b=-1;
     int any=0; for(int i=0;i<n;i++) if(al[i]&&sp[i]<=t){any=1; double key=c->target==0?sp[i]:nx[i]; if(key<best){best=key;b=i;}}
     if(!any){for(int i=0;i<n;i++) if(al[i]){b=i;break;} }
     cur=b; double st=sp[b]>t?sp[b]:t; shot=st+acq(c,q->a); if(shot<ready)shot=ready;
     if(c->target==1 && !any) STRIKES(st);
   }
   STRIKES(shot);
   t=shot; mag--; q->ws++;
   double gap=c->itv[g]; int rl=0; if(mag<=0){gap=c->rel[g];mag=c->mag[g];rl=1;}
   if(U()<q->p){q->wh++; int e=L[cur]; int d=c->dmg[g]-c->arm[e]; if(d<1)d=1; hp[cur]-=d*c->pel[g];
     if(hp[cur]<=1e-9){al[cur]=0;left--;cur=-1; ready=(rl||c->gapvar)?t+gap:t; if(c->gapvar==2||(c->gapvar==3&&rl))t=ready; continue;}}
   shot=t+gap;
 }
 q->lastloss=last; return t;
}
// play wave; np live players. updates hearts and gains. secs per player
static void wave(const Cfg*c,int w,Pl*P,int*idx,int np){
 double end=c->trav[w]*60; int dead[2]; double tt[2];
 for(int k=0;k<np;k++){Pl*q=&P[idx[k]]; q->lastloss=-1e9; int li=np==1?0:(idx[k]==0?1:2); tt[k]=lane(c,w,li,np,q,&dead[k]);}
 for(int k=0;k<np;k++) if(!dead[k]&&tt[k]>end) end=tt[k];
 for(int k=0;k<np;k++){Pl*q=&P[idx[k]]; q->shots+=q->ws;q->hits+=q->wh;q->lost+=q->wl; q->wg=0;
   if(dead[k]){q->alive=0;q->wsecs=tt[k]/60;q->t+=q->wsecs;continue;}
   q->wsecs=end/60+c->trans; q->t+=q->wsecs; int h=q->h;
   if(q->ss<c->ssmax && q->wh*100.0>=c->thr*q->ws-1e-9){q->ss++; h+=c->ssh;}
   if(h>c->maxh)h=c->maxh;
   if(w%5+1==c->cratew){h+=c->crateh;} if(h>c->maxh)h=c->maxh;
   q->wg=h-q->h; q->gain+=q->wg; q->h=h;}
}
// single wave from a given state (validation)
void onewave(const Cfg*c,int n,const int*w,const int*np,const int*seat,const int*h,const int*g,const double*p,const double*a,int reps,double*lost,double*died,double*tclear){
 for(int i=0;i<n;i++){double L=0,D=0,T=0;for(int r=0;r<reps;r++){Pl q;memset(&q,0,sizeof q);q.p=p[i];q.a=a[i];q.g=g[i];q.h=h[i];q.lastloss=-1e9;int d;double t=lane(c,w[i],np[i]==1?0:1+seat[i],np[i],&q,&d);L+=q.wl;D+=d;T+=t/60;}lost[i]=L/reps;died[i]=D/reps;tclear[i]=T/reps;}
}
// whole credits. Pairs: rows (2*i,2*i+1); a2<=0 means solo. start wave sw. out per player: t,lastwave,shots,hits,lost,gain
void credits(const Cfg*c,int n,const int*sw,const int*g,const double*p,const double*a,double*out){
 for(int i=0;i<n;i++){Pl P[2];memset(P,0,sizeof P);
  for(int k=0;k<2;k++){Pl*q=&P[k];q->p=p[2*i+k];q->a=a[2*i+k];q->g=g[2*i+k];q->h=c->starth;q->alive=q->a>0;}
  int lw[2]={sw[i],sw[i]};
  for(int w=sw[i];w<20;w++){ if(w%5==0)P[0].ss=P[1].ss=0; int idx[2],np=0; for(int k=0;k<2;k++)if(P[k].alive){idx[np++]=k;lw[k]=w;} if(!np)break; wave(c,w,P,idx,np);}
  for(int k=0;k<2;k++){double*o=out+6*(2*i+k);o[0]=P[k].t;o[1]=P[k].alive?20:lw[k];o[2]=P[k].shots;o[3]=P[k].hits;o[4]=P[k].lost;o[5]=P[k].gain;}
 }
}
// Sessions with continues. cp[2*n][4]: chance of continuing after a credit of <60, 60-120, 120-180, 180+ s.
// out rows: session, seat, seq, players_at_start, start_wave, length, last_wave, shots, hits, lost, gain. returns row count
int sessions(const Cfg*c,int n,const int*g,const double*p,const double*a,const double*p2,const double*a2,const double*cp,double*out,int maxrow){
 int R=0;
 for(int i=0;i<n;i++){Pl P[2];memset(P,0,sizeof P);int sq[2]={0,0},sw[2]={0,0},pl[2]={0,0},in[2];
  for(int k=0;k<2;k++){Pl*q=&P[k];q->p=p[2*i+k];q->a=a[2*i+k];q->g=g[2*i+k];in[k]=q->a>0;q->h=c->starth;q->alive=0;}
  for(int w=0;w<20;w++){
   int idx[2],np=0;
   for(int k=0;k<2;k++){ if(w%5==0)P[k].ss=0; if(in[k]){idx[np++]=k;}}
   if(!np)break;
   for(int j=0;j<np;j++){int k=idx[j]; if(!P[k].alive){Pl*q=&P[k];q->alive=1;q->h=c->starth;q->t=0;q->shots=q->hits=q->lost=q->gain=0;q->ss=0;sw[k]=w;pl[k]=np;if(sq[k]){q->p=p2[2*i+k];q->a=a2[2*i+k];}}}
   wave(c,w,P,idx,np);
   for(int j=0;j<np;j++){int k=idx[j];Pl*q=&P[k]; int end=!q->alive||w==19;
     if(end&&R<maxrow){double*o=out+11*R++;o[0]=i;o[1]=k;o[2]=sq[k];o[3]=pl[k];o[4]=sw[k];o[5]=q->t;o[6]=q->alive?20:w;o[7]=q->shots;o[8]=q->hits;o[9]=q->lost;o[10]=q->gain;
       int b=q->t<60?0:q->t<120?1:q->t<180?2:3; sq[k]++; if(U()>=cp[4*(2*i+k)+b]){in[k]=0;} q->alive=0;}
   }}
 }
 return R;
}
