// 3417 siamese body: pattern, core box and core solids.  Native model source, all sizes in inches.
// Build: g++ -O3 -std=c++17 -o model3417 3417_native_source.cpp      Run: model3417 PIECE out.stl     PIECE = MC MD BC BD CORE CAST
// Axes as drawing 3417 rev C: origin where the three axes meet, +Y to inlets, +Z to cope.
// Three sizes of the same shape are used:
//   C = rough casting, cold         P = C x KB (working pattern, core box, core)       M = P x KA (master)
#include <cstdio>
#include <cmath>
#include <vector>
#include <string>
#include <queue>
#include <array>
#include <algorithm>
#include <cstring>
#include <cstdint>
#include <unordered_map>
#include <functional>
using namespace std;
const double PI=acos(-1.0), DEG=PI/180;
// ---------------- allowances ----------------
const double KB=1+(9./64)/12;        // red brass, cored body, from layout LR-26-038
const double KA=1+(5./32)/12;        // aluminum 356, solid pattern halves, PS-12 Table 4
const double SKIM=1./16;             // taken off the joint face of each aluminum half
const double F_SIDE=3./32, F_COPE=1./8, F_BORE=3./32;
const double T1=tan(1*DEG),T2=tan(2*DEG),T3=tan(3*DEG);
// ---------------- prints, P size ----------------
const double CLR=.020, CLE=.060;
const double SE=8.85;                // inlet print end on pattern, along inlet axis, at joint
const double YE=8.25;                // outlet print end on pattern, at joint (-Y)
const double YST=6.75, WFL=1.020;    // flat on drag side of outlet print: starts at y=-YST, depth below joint
// ---------------- casting, C size ----------------
const double RO_HUB=2.75, RO_BAR=2.28, RO_WW=2.00, RO_BORE=2.125-F_BORE;
const double RI_HUB=2.25, RI_BAR=1.81, RI_WW=1.53, RI_BORE=1.705-F_BORE;
const double YF=5.50+F_SIDE, SF=6.75+F_SIDE;        // rough faces at hub crown
const double YB=3.75, SB=5.25;                      // hub backs at hub crown
const double YSH=3.75+F_SIDE, SSH=5.37+F_SIDE;      // bore shoulders (finish left on them)
const double RF=.19, RE=.06, RJ=.30;             // RJ: shallow crease, inlet barrels to spherical center. At .19 it breaks up against the pin boss fillet
// core box block, P size
const double BX=6.75, BY=9.25, BT=2.90, BXO=4.25, BYC=-1.50;
double yCoreEnd(){ return YE-(RO_BORE*KB+CLR)*T3-CLE; }   // flat, struck off; CLE at the crown

struct F{double d,x,y,w;};
static inline F neg(F a){return{-a.d,-a.x,-a.y,-a.w};}
static inline F mn(F a,F b){return a.d<b.d?a:b;}
static inline F mx(F a,F b){return a.d>b.d?a:b;}
// rolling-ball fillet between two solids (concave corner), radius r
static F fil(F a,F b,double r){
  double c=a.x*b.x+a.y*b.y+a.w*b.w, s=1-c*c; if(s<1e-5) return mn(a,b);
  double da=r-a.d, db=r-b.d, al=(da-c*db)/s, be=(db-c*da)/s;
  if(al<=0||be<=0) return mn(a,b);
  double vx=al*a.x+be*b.x, vy=al*a.y+be*b.y, vw=al*a.w+be*b.w, l=sqrt(vx*vx+vy*vy+vw*vw);
  if(l<1e-12) return mn(a,b);
  return {r-l,vx/l,vy/l,vw/l};
}
static double blend(double v,double a,double b){double t=min(1.,max(0.,(v-a)/(b-a)));return t*t*(3-2*t);}
static F rnd(F a,F b,double r){return neg(fil(neg(a),neg(b),r));}   // rounded outside edge
static F cylY(double x,double w,double R){double h=hypot(x,w)+1e-15;return{h-R,x/h,0,w/h};}
// plane with draft: outward normal direction (nx,ny), surface at distance c from origin at w=w0, leaning in with w
static F pl(double nx,double ny,double c,double t,double x,double y,double w,double w0){
  double q=1/sqrt(1+t*t); return{(nx*x+ny*y-c+(w-w0)*t)*q,nx*q,ny*q,t*q};}
static F cone(double x,double y,double w,double x0,double y0,double R,double wt,double t){ // R at w=wt, grows toward joint
  double dx=x-x0,dy=y-y0,h=hypot(dx,dy)+1e-15,q=1/sqrt(1+t*t); return{(h-R+(w-wt)*t)*q,dx/h*q,dy/h*q,t*q};}
static F sc(F a,double k){a.d*=k;return a;}
struct Ax{double ux,uy;};                           // inlet axis direction, lateral = (uy,-ux)
static const Ax IN[2]={{.5,sqrt(3.)/2},{-.5,sqrt(3.)/2}};
static inline void fr(const Ax&a,double x,double y,double&s,double&t){s=a.ux*x+a.uy*y;t=a.uy*x-a.ux*y;}
static inline F un(const Ax&a,F f){                 // local (t,s) gradient stored as x,y -> global
  return{f.d,f.x*a.uy+f.y*a.ux,-f.x*a.ux+f.y*a.uy,f.w};}
// ------------- letters -------------
struct Sg{double x0,y0,x1,y1;}; static vector<Sg> LET; static double LW=.055;
static void poly(vector<pair<double,double>>p,double ox){ double H=.30-LW;
  for(size_t i=1;i<p.size();i++)LET.push_back({ox+p[i-1].first*H,-1.40+(p[i-1].second-.5)*H,ox+p[i].first*H,-1.40+(p[i].second-.5)*H});}
static void arc(vector<pair<double,double>>&p,double cx,double cy,double rx,double ry,double a0,double a1){int n=10;
  for(int i=0;i<=n;i++){double a=(a0+(a1-a0)*i/n)*DEG;p.push_back({cx+rx*cos(a),cy+ry*sin(a)});}}
static void letters(){
  typedef vector<pair<double,double>> P; double g=.125, H=.30-LW; vector<pair<vector<P>,double>> ch;
  {P a={{0,0},{0,1},{.42,.25},{.84,1},{.84,0}};ch.push_back({{a},.84});}
  auto S=[&]{P a;arc(a,.34,.76,.32,.24,25,270);arc(a,.34,.26,.34,.26,90,-155);return a;};
  ch.push_back({{S()},.68});
  {P a={{.35,.53},{0,.53},{0,1},{.35,1}};P b;arc(b,.35,.765,.27,.235,90,-90);P c={{0,.53},{0,0},{.38,0}};P d;arc(d,.38,.265,.31,.265,-90,90);ch.push_back({{a,b,c,d},.69});}
  ch.push_back({{},.22});
  {P a;arc(a,.33,.765,.31,.235,155,-90);P b;arc(b,.33,.265,.34,.265,90,-155);ch.push_back({{a,b},.67});}
  {P a={{.55,0},{.55,1},{0,.30},{.76,.30}};ch.push_back({{a},.76});}
  {P a={{0,.78},{.24,1},{.24,0}};ch.push_back({{a},.24});}
  {P a={{0,1},{.66,1},{.24,0}};ch.push_back({{a},.66});}
  double W=0;for(auto&c:ch)W+=c.second*H+g; W-=g; double x=-W/2;
  for(auto&c:ch){for(auto&p:c.first)poly(p,x);x+=c.second*H+g;}
}
static F letF(double x,double y,double w){
  double best=1e9,bx=0,by=0;
  for(auto&s:LET){double dx=s.x1-s.x0,dy=s.y1-s.y0,t=((x-s.x0)*dx+(y-s.y0)*dy)/(dx*dx+dy*dy);t=min(1.,max(0.,t));
    double ex=x-s.x0-t*dx,ey=y-s.y0-t*dy,q=ex*ex+ey*ey;if(q<best){best=q;bx=ex;by=ey;}}
  double h=sqrt(best)+1e-15,t=tan(10*DEG),q=cos(10*DEG); F a={(h-LW/2+(w-2.46)*t)*q,bx/h*q,by/h*q,t*q};
  return mx(a,F{w-2.46,0,0,1});
}
// ------------- set-screw boss, drag, with the undercut above it filled to draw at 2 deg -------------
static F bossCyl(double x,double y,double w){
  const double r2=sqrt(.5); double a=(x+w)*r2,b=(x-w)*r2,c=y+4.65,h=hypot(b,c)+1e-15;
  double ds=h-.375,de=a-(3.10+F_SIDE),db=1.6-a; F S={ds,b/h*r2,c/h,-b/h*r2},E={de,r2,0,r2},B={db,-r2,0,-r2};
  if(db>de)E=B,de=db;
  if(ds>0&&de>0){double l=hypot(ds,de);return{l,(S.x*ds+E.x*de)/l,(S.y*ds)/l,(S.w*ds+E.w*de)/l};}
  return ds>de?S:E;}
static F bossDraw(double x,double y,double w){
  double q=sin(2*DEG),lo=0,hi=2.2; const double G=.6180339887;
  auto f=[&](double t){return bossCyl(x,y,w+t).d-t*q;};
  double a=hi-G*(hi-lo),b=lo+G*(hi-lo),fa=f(a),fb=f(b);
  for(int i=0;i<38;i++){if(fa<fb){hi=b;b=a;fb=fa;a=hi-G*(hi-lo);fa=f(a);}else{lo=a;a=b;fa=fb;b=lo+G*(hi-lo);fb=f(b);}}
  double t=(lo+hi)/2;if(f(0)<=f(t))t=0; F r=bossCyl(x,y,w+t);r.d-=t*q;return r;}
// ------------- outside of the rough casting, C size, w = height off joint -------------
static F hubO(double x,double y,double w){
  F od=cylY(x,w,RO_HUB),bk=pl(0,1,-YB,T2,x,y,w,RO_HUB),fc=pl(0,-1,YF,T2,x,y,w,RO_HUB);
  return mx(rnd(od,bk,RE),fc);}
static F hubI(int i,double x,double y,double w){double s,t;fr(IN[i],x,y,s,t);
  F od=cylY(t,w,RI_HUB),bk=pl(0,-1,-SB,T2,t,s,w,RI_HUB),fc=pl(0,1,SF,T2,t,s,w,RI_HUB);
  return un(IN[i],mx(rnd(od,bk,RE),fc));}
static F sph(double x,double y,double w,double R){double h=sqrt(x*x+y*y+w*w)+1e-15;return{h-R,x/h,y/h,w/h};}
static F barI(int i,double x,double y,double w,double R,double s1){double s,t;fr(IN[i],x,y,s,t);
  F c=cylY(t,w,R); if(-s>c.d)c=F{-s,0,-1,0}; if(s1>0&&s-s1>c.d)c=F{s-s1,0,1,0}; return un(IN[i],c);}
static F barO(double x,double y,double w,double R,double y1){F c=cylY(x,w,R);
  if(y>0) c=sph(x,y,w,R); if(y1>0&&-y-y1>c.d)c=F{-y-y1,0,-1,0}; return c;}   // barrel running into the spherical center
static F outer(double x,double y,double w,bool cope){
  F b=fil(barI(0,x,y,w,RI_BAR,6.2),barI(1,x,y,w,RI_BAR,6.2),RF);
  b=fil(b,barO(x,y,w,RO_BAR,5.0),RJ);
  b=fil(b,hubO(x,y,w),RF); b=fil(b,hubI(0,x,y,w),RF); b=fil(b,hubI(1,x,y,w),RF);
  double wt=2.00+(cope?F_COPE:F_SIDE);
  F pin=rnd(cone(x,y,w,0,2.10,.625,wt,T2),F{w-wt,0,0,1},0); b=fil(b,pin,RF);
  if(cope){
    F sx=pl(x>0?1:-1,0,1.20,T2,x,y,w,2.40), sy=pl(0,y>-1.40?1:-1,.30+(y>-1.40?-1.40:1.40),T2,x,y,w,2.40);
    F p=rnd(rnd(sx,sy,RE),F{w-2.40,0,0,1},RE); b=fil(b,p,.055+(RF-.055)*blend(fabs(x),.35,1.15));   // pad is only .12 proud at the crown, so the fillet runs out small there
   
    if(w>2.2&&fabs(x)<1.3&&fabs(y+1.4)<.4) b=mn(b,letF(x,y,w));
  }else{
    double wd=2.85+F_SIDE; b=fil(b,rnd(cone(x,y,w,0,-1.40,.75,wd,T2),F{w-wd,0,0,1},0),RF);
    if(x>.5&&x<3.6&&y>-5.9&&y<-3.4) b=fil(b,bossDraw(x,y,w),RF);
  }
  return b;}
// ------------- waterway and cored bores, C size, running on through the prints -------------
static F inner(double x,double y,double w,bool cope){
  F c=fil(barI(0,x,y,w,RI_WW,0),barI(1,x,y,w,RI_WW,0),RE);
  c=fil(c,barO(x,y,w,RO_WW,0),RE);
  c=mn(c,mx(cylY(x,w,RO_BORE),pl(0,1,-YSH,T1,x,y,w,0)));
  for(int i=0;i<2;i++){double s,t;fr(IN[i],x,y,s,t);c=mn(c,un(IN[i],mx(cylY(t,w,RI_BORE),pl(0,-1,-SSH,T1,t,s,w,0))));}
  if(!cope){                                          // clapper pad: brass stands in the waterway, drag side only
    double wp=.75-F_SIDE, t1=T1,q=1/sqrt(1+t1*t1),h=hypot(x,y-2.10)+1e-15;
    F side={(h-.5-(w-wp)*t1)*q,x/h*q,(y-2.10)/h*q,-t1*q}, top={wp-w,0,0,-1}, pad=rnd(side,top,0), wall=neg(c);
    F m=mn(wall,mx(fil(wall,pad,RF-.175*blend(y,2.20,2.50)),top));   /* full R .19 except toward the crotch, where the pad is low */ c=neg(m);
  }
  return c;}
static F scaled(F(*f)(double,double,double,bool),double x,double y,double w,bool cope,double k){return sc(f(x/k,y/k,w/k,cope),k);}
// working pattern, P size
static F pattern(double x,double y,double w,bool cope){
  F b=scaled(outer,x,y,w,cope,KB);
  double Ro=RO_BORE*KB+CLR, Ri=RI_BORE*KB+CLR;
  F po=mx(cylY(x,w,Ro),pl(0,-1,YE,T3,x,y,w,0)); po=mx(po,F{y+5.0,0,1,0});
  if(!cope) po=mx(po,neg(mx(pl(0,1,-YST,-T3,x,y,w,WFL),F{WFL-w,0,0,-1})));
  b=mn(b,po);
  for(int i=0;i<2;i++){double s,t;fr(IN[i],x,y,s,t);F p=mx(mx(cylY(t,w,Ri),pl(0,1,SE,T3,t,s,w,0)),F{6.2-s,0,-1,0});b=mn(b,un(IN[i],p));}
  return b;}
// core, P size. open=true leaves the outlet end running out (cutter for the box)
static F coreF(double x,double y,double w,bool cope,bool open){
  F c=scaled(inner,x,y,w,cope,KB);
  for(int i=0;i<2;i++){double s,t;fr(IN[i],x,y,s,t);F e=pl(0,1,SE-CLE/cos(3*DEG),T3,t,s,w,0);
    if(t*(i?-1:1)>-2.4&&s>5) c=mx(c,un(IN[i],e));}
  if(!cope) c=mx(c,neg(mx(pl(0,1,-(YST-CLE/cos(3*DEG)),-T3,x,y,w,WFL-CLR),F{WFL-CLR-w,0,0,-1})));
  if(!open) c=mx(c,F{-y-yCoreEnd(),0,-1,0});
  return c;}
static F block(double x,double y,double w){
  F b=F{fabs(x)-BX,x>0?1.:-1.,0,0}; b=mx(b,F{y-BY,0,1,0}); b=mx(b,F{-y-yCoreEnd(),0,-1,0}); b=mx(b,F{w-BT,0,0,1}); b=mx(b,F{-w,0,0,-1});
  double r=sqrt(.5); F n1={fabs(x)-BXO,x>0?1.:-1.,0,0}, n2={(fabs(x)-BXO-(y-BYC))*r,x>0?r:-r,-r,0};   // outlet corners cut away
  return mx(b,mn(n1,n2));}
enum Pc{MC,MD,BC,BD,CORE,CAST}; static Pc PIECE;
static F model(double X,double Y,double Z){
  F r; switch(PIECE){
  case MC: case MD:{bool cp=PIECE==MC;double x=X/KA,y=Y/KA,w=(cp?Z:-Z)/KA; r=pattern(x,y,max(w,0.),cp);
    if(w<0){r.d+=w*sin(2*DEG);r.w=sin(2*DEG);} r=mx(r,F{-w-SKIM,0,0,-1}); r.d*=KA; if(!cp)r.w=-r.w; break;}
  case BC: case BD:{bool cp=PIECE==BC;double w=cp?Z:-Z; r=mx(block(X,Y,w),neg(coreF(X,Y,max(w,0.),cp,true))); if(!cp)r.w=-r.w; break;}
  case CORE:{bool cp=Z>=0; r=coreF(X,Y,fabs(Z),cp,false); if(!cp)r.w=-r.w; break;}
  case CAST:{bool cp=Z>=0; r=mx(outer(X,Y,fabs(Z),cp),neg(inner(X,Y,fabs(Z),cp))); if(!cp)r.w=-r.w; break;}
  } return r;}
// ======================= meshing: dual contouring on a graded grid, then checked edge collapse =======================
struct V3{double x,y,z;}; static V3 operator-(V3 a,V3 b){return{a.x-b.x,a.y-b.y,a.z-b.z};}static V3 operator+(V3 a,V3 b){return{a.x+b.x,a.y+b.y,a.z+b.z};}
static V3 operator*(V3 a,double k){return{a.x*k,a.y*k,a.z*k};}
static V3 cr(V3 a,V3 b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}static double dt(V3 a,V3 b){return a.x*b.x+a.y*b.y+a.z*b.z;}static double ln(V3 a){return sqrt(dt(a,a));}
static vector<double> axis(double a,double b,double h,double f0=1,double f1=0,double hf=1){vector<double>v;double x=a;while(x<b+h){v.push_back(x);x+=(x>f0&&x<f1)?hf:h;}return v;}
static void eig3(double A[3][3],double w[3],double U[3][3]){for(int i=0;i<3;i++)for(int j=0;j<3;j++)U[i][j]=i==j;
  for(int it=0;it<30;it++){double o=fabs(A[0][1])+fabs(A[0][2])+fabs(A[1][2]);if(o<1e-14)break;
    for(int p=0;p<2;p++)for(int q=p+1;q<3;q++){if(fabs(A[p][q])<1e-16)continue;double th=(A[q][q]-A[p][p])/(2*A[p][q]),t=(th>=0?1:-1)/(fabs(th)+sqrt(th*th+1)),c=1/sqrt(t*t+1),s=t*c;
      for(int k=0;k<3;k++){double a=A[k][p],b=A[k][q];A[k][p]=c*a-s*b;A[k][q]=s*a+c*b;}
      for(int k=0;k<3;k++){double a=A[p][k],b=A[q][k];A[p][k]=c*a-s*b;A[q][k]=s*a+c*b;}
      for(int k=0;k<3;k++){double a=U[k][p],b=U[k][q];U[k][p]=c*a-s*b;U[k][q]=s*a+c*b;}}}
  for(int i=0;i<3;i++)w[i]=A[i][i];}
struct Q{double a[10];};static void addQ(Q&q,V3 n,double d,double w){double v[4]={n.x,n.y,n.z,d};int k=0;for(int i=0;i<4;i++)for(int j=i;j<4;j++)q.a[k++]+=w*v[i]*v[j];}
static double evQ(const Q&q,V3 p){double v[4]={p.x,p.y,p.z,1};int k=0;double s=0;for(int i=0;i<4;i++)for(int j=i;j<4;j++)s+=(i==j?1:2)*q.a[k++]*v[i]*v[j];return s;}
vector<V3> V; vector<array<int,3>> T;
static void mesh(vector<double>gx,vector<double>gy,vector<double>gz){
  size_t nx=gx.size(),ny=gy.size(),nz=gz.size(); vector<float> D(nx*ny*nz);
  auto id=[&](size_t i,size_t j,size_t k){return (i*ny+j)*nz+k;};
  // skip ahead with a coarse pass: the field changes by no more than the distance moved
  for(size_t i=0;i<nx;i++)for(size_t j=0;j<ny;j++){for(size_t k=0;k<nz;){float d=(float)model(gx[i],gy[j],gz[k]).d;double lim=gz[k]+min(fabs(d)*.8,.12);do D[id(i,j,k++)]=d;while(k<nz&&gz[k]<lim);}}
  fprintf(stderr,"grid %zu x %zu x %zu\n",nx,ny,nz);
  struct C{V3 m;double A[6],b[3];int n;V3 ng;double spread;}; unordered_map<uint64_t,int> ci; vector<C> cs; vector<uint64_t> ck;
  auto cell=[&](size_t i,size_t j,size_t k){uint64_t q=id(i,j,k);auto it=ci.find(q);if(it!=ci.end())return it->second;int n=cs.size();ci[q]=n;C c;memset(&c,0,sizeof c);c.spread=1;cs.push_back(c);ck.push_back(q);return n;};
  vector<array<int,4>> quads;
  auto add=[&](int c,V3 p,V3 n){C&q=cs[c];q.m=q.m+p;q.n++;q.A[0]+=n.x*n.x;q.A[1]+=n.x*n.y;q.A[2]+=n.x*n.z;q.A[3]+=n.y*n.y;q.A[4]+=n.y*n.z;q.A[5]+=n.z*n.z;double d=dt(n,p);q.b[0]+=n.x*d;q.b[1]+=n.y*d;q.b[2]+=n.z*d;if(q.n==1)q.ng=n;q.spread=min(q.spread,dt(q.ng,n));};
  for(size_t i=0;i+1<nx;i++)for(size_t j=0;j+1<ny;j++)for(size_t k=0;k+1<nz;k++){
    float d0=D[id(i,j,k)];
    for(int a=0;a<3;a++){size_t i1=i+(a==0),j1=j+(a==1),k1=k+(a==2);float d1=D[id(i1,j1,k1)];if((d0<0)==(d1<0))continue;
      V3 p={gx[i],gy[j],gz[k]},q={gx[i1],gy[j1],gz[k1]};double lo=0,hi=1;bool s0=d0<0;
      for(int it=0;it<34;it++){double m=(lo+hi)/2;V3 r=p+(q-p)*m;if((model(r.x,r.y,r.z).d<0)==s0)lo=m;else hi=m;}
      V3 r=p+(q-p)*((lo+hi)/2);F g=model(r.x,r.y,r.z);V3 n={g.x,g.y,g.w};n=n*(1/ln(n));
      int c[4];size_t u[4][3];for(int m=0;m<4;m++){u[m][0]=i;u[m][1]=j;u[m][2]=k;}
      int b=(a+1)%3,e=(a+2)%3;u[1][b]--;u[2][b]--;u[2][e]--;u[3][e]--;
      for(int m=0;m<4;m++){c[m]=cell(u[m][0],u[m][1],u[m][2]);add(c[m],r,n);}
      if(s0)quads.push_back({c[0],c[1],c[2],c[3]});else quads.push_back({c[3],c[2],c[1],c[0]});}}
  V.resize(cs.size()); int cl=0;
  for(size_t c=0;c<cs.size();c++){C&q=cs[c];V3 m=q.m*(1./q.n);double A[3][3]={{q.A[0],q.A[1],q.A[2]},{q.A[1],q.A[3],q.A[4]},{q.A[2],q.A[4],q.A[5]}},w[3],U[3][3];
    double r[3]={q.b[0]-(A[0][0]*m.x+A[0][1]*m.y+A[0][2]*m.z),q.b[1]-(A[1][0]*m.x+A[1][1]*m.y+A[1][2]*m.z),q.b[2]-(A[2][0]*m.x+A[2][1]*m.y+A[2][2]*m.z)};
    eig3(A,w,U);double mxw=max(w[0],max(w[1],w[2]));double s[3]={0,0,0};
    for(int e=0;e<3;e++)if(w[e]>.004*mxw){double z=(U[0][e]*r[0]+U[1][e]*r[1]+U[2][e]*r[2])/w[e];for(int i=0;i<3;i++)s[i]+=z*U[i][e];}
    V3 p=m+V3{s[0],s[1],s[2]};size_t i=ck[c]/nz/ny,j=ck[c]/nz%ny,k=ck[c]%nz;
    if(q.spread>.95){p=m;for(int it=0;it<4;it++){F g=model(p.x,p.y,p.z);p=p-V3{g.x,g.y,g.w}*g.d;}}
    V3 o=p;double e=-.1;auto cm=[&](double v,double a,double b){double g=e*(b-a);return min(b-g,max(a+g,v));};p.x=cm(p.x,gx[i],gx[i+1]);p.y=cm(p.y,gy[j],gy[j+1]);p.z=cm(p.z,gz[k],gz[k+1]);if(ln(o-p)>1e-4)cl++;
    V[c]=p;}
  fprintf(stderr,"cells %zu clamped %d\n",cs.size(),cl);
  for(auto&q:quads){auto nm=[&](int a,int b,int c){V3 n=cr(V[b]-V[a],V[c]-V[a]);double l=ln(n);return l>1e-14?n*(1/l):V3{0,0,0};};
    auto sc2=[&](int a,int b,int c){V3 n=nm(a,b,c),m=(V[a]+V[b]+V[c])*(1./3);F g=model(m.x,m.y,m.z);return dt(n,V3{g.x,g.y,g.w})-20*fabs(g.d);};
    double A=min(sc2(q[0],q[1],q[2]),sc2(q[0],q[2],q[3])),B=min(sc2(q[1],q[2],q[3]),sc2(q[1],q[3],q[0]));
    if(A>=B){T.push_back({q[0],q[1],q[2]});T.push_back({q[0],q[2],q[3]});}else{T.push_back({q[1],q[2],q[3]});T.push_back({q[1],q[3],q[0]});}}
}
// >0 when a facet would hang up in the sand (or on the core) as the half is drawn
static bool hangs(V3 N,double l,V3 c){ if(PIECE==CAST||l<1e-12)return false; double s=PIECE==MC?1:PIECE==MD?-1:PIECE==BC?-1:PIECE==BD?1:(c.z>=0?1:-1),z=N.z*s/l;
  if(PIECE==CORE&&fabs(c.z)<.004)return false; return z<-.004&&z>-.9999;}
static void decimate(double tol){
  int n=V.size();vector<vector<int>> vt(n);vector<char> dead(T.size(),0);vector<int> ver(n,0);vector<char> gone(n,0);vector<Q> q(n);for(auto&x:q)memset(&x,0,sizeof x);
  auto nrm=[&](V3 a,V3 b,V3 c){return cr(b-a,c-a);};
  for(size_t t=0;t<T.size();t++){V3 N=nrm(V[T[t][0]],V[T[t][1]],V[T[t][2]]);double l=ln(N);for(int i=0;i<3;i++){vt[T[t][i]].push_back(t);}if(l<1e-14)continue;N=N*(1/l);double d=-dt(N,V[T[t][0]]);for(int i=0;i<3;i++)addQ(q[T[t][i]],N,d,l*.5+1e-9);}
  struct E{double c;int a,b,va,vb;V3 p;bool operator<(const E&o)const{return c>o.c;}};priority_queue<E> pq;
  auto best=[&](int a,int b){Q s;for(int i=0;i<10;i++)s.a[i]=q[a].a[i]+q[b].a[i];E e;e.a=a;e.b=b;e.va=ver[a];e.vb=ver[b];
    V3 m=(V[a]+V[b])*.5;V3 c[3]={V[a],V[b],m};e.c=1e30;
    double A[3][3]={{s.a[0],s.a[1],s.a[2]},{s.a[1],s.a[4],s.a[5]},{s.a[2],s.a[5],s.a[7]}},r[3]={-s.a[3]-(A[0][0]*m.x+A[0][1]*m.y+A[0][2]*m.z),-s.a[6]-(A[1][0]*m.x+A[1][1]*m.y+A[1][2]*m.z),-s.a[8]-(A[2][0]*m.x+A[2][1]*m.y+A[2][2]*m.z)},w[3],U[3][3];
    eig3(A,w,U);double mw=max(w[0],max(w[1],w[2])),z[3]={0,0,0};for(int k=0;k<3;k++)if(w[k]>.001*mw&&mw>0){double y=(U[0][k]*r[0]+U[1][k]*r[1]+U[2][k]*r[2])/w[k];for(int i=0;i<3;i++)z[i]+=y*U[i][k];}
    V3 o=m+V3{z[0],z[1],z[2]};if(ln(o-m)<1.0*ln(V[a]-V[b])){e.p=o;e.c=evQ(s,o);}
    for(int i=0;i<3;i++){double x=evQ(s,c[i]);if(x<e.c-1e-12){e.c=x;e.p=c[i];}}
    e.c=max(e.c,0.)+1e-9*dt(V[a]-V[b],V[a]-V[b]);return e;};
  for(size_t t=0;t<T.size();t++)for(int i=0;i<3;i++){int a=T[t][i],b=T[t][(i+1)%3];if(a<b)pq.push(best(a,b));}
  long done=0;
  while(!pq.empty()){E e=pq.top();pq.pop();if(gone[e.a]||gone[e.b]||ver[e.a]!=e.va||ver[e.b]!=e.vb)continue;
    if(fabs(model(e.p.x,e.p.y,e.p.z).d)>tol*.5)continue;
    auto nb=[&](int a){vector<int>r;for(int t:vt[a])if(!dead[t])for(int i=0;i<3;i++)if(T[t][i]!=a)r.push_back(T[t][i]);sort(r.begin(),r.end());r.erase(unique(r.begin(),r.end()),r.end());return r;};
    auto na=nb(e.a),nbb=nb(e.b);vector<int>cm;set_intersection(na.begin(),na.end(),nbb.begin(),nbb.end(),back_inserter(cm));if(cm.size()!=2)continue;
    bool ok=true;
    for(int s=0;s<2&&ok;s++){int v=s?e.b:e.a,o=s?e.a:e.b;for(int t:vt[v]){if(dead[t])continue;auto&tr=T[t];if(tr[0]==o||tr[1]==o||tr[2]==o)continue;
        V3 p[3],old[3];for(int i=0;i<3;i++){old[i]=V[tr[i]];p[i]=tr[i]==v?e.p:old[i];}
        V3 N=nrm(p[0],p[1],p[2]),M=nrm(old[0],old[1],old[2]);double l=ln(N),lm=ln(M);double L=max(ln(p[0]-p[1]),max(ln(p[1]-p[2]),ln(p[2]-p[0])));
        if(l<1e-9||l/L<.0012){ok=false;break;} if(lm>1e-12&&dt(N,M)<.6*l*lm){ok=false;break;}
        if(L>3.0){ok=false;break;} if(hangs(N,l,(p[0]+p[1]+p[2])*(1./3))&&!hangs(M,lm,(old[0]+old[1]+old[2])*(1./3))){ok=false;break;}
        V3 cc=(p[0]+p[1]+p[2])*(1./3);F g=model(cc.x,cc.y,cc.z);if(fabs(g.d)>tol||dt(N,V3{g.x,g.y,g.w})<.5*l){ok=false;break;}
        int ns=max(1,min(3,(int)(L/.25)));
        for(int i=0;i<3&&ok;i++){for(int k=1;k<=ns;k++){V3 m=p[i]+(p[(i+1)%3]-p[i])*((double)k/(ns+1));if(fabs(model(m.x,m.y,m.z).d)>tol){ok=false;break;}}
          if(ok&&L>.3){V3 m=p[i]*.6+p[(i+1)%3]*.2+p[(i+2)%3]*.2;if(fabs(model(m.x,m.y,m.z).d)>tol)ok=false;}}
        if(!ok)break;}}
    if(!ok)continue;
    V[e.a]=e.p;for(int i=0;i<10;i++)q[e.a].a[i]+=q[e.b].a[i];gone[e.b]=1;ver[e.a]++;
    for(int t:vt[e.b]){if(dead[t])continue;auto&tr=T[t];if(tr[0]==e.a||tr[1]==e.a||tr[2]==e.a){dead[t]=1;continue;}for(int i=0;i<3;i++)if(tr[i]==e.b)tr[i]=e.a;vt[e.a].push_back(t);}
    vector<int>k;for(int t:vt[e.a])if(!dead[t])k.push_back(t);vt[e.a]=k;vt[e.b].clear();done++;
    for(int b:nb(e.a))pq.push(best(min(e.a,b),max(e.a,b)));}
  // clear any sliver facets left leaning the wrong way along sharp edges
  for(int pass=0;pass<6;pass++){int left=0,fixed=0;for(size_t t=0;t<T.size();t++){if(dead[t])continue;V3 N=nrm(V[T[t][0]],V[T[t][1]],V[T[t][2]]);if(!hangs(N,ln(N),(V[T[t][0]]+V[T[t][1]]+V[T[t][2]])*(1./3)))continue;left++;
    bool did=false;for(int i=0;i<3&&!did;i++)for(int m=0;m<3&&!did;m++){int a=T[t][i],b=T[t][(i+1)%3];V3 P=m==0?V[a]:m==1?V[b]:(V[a]+V[b])*.5;
      auto nb=[&](int a){vector<int>r;for(int t:vt[a])if(!dead[t])for(int i=0;i<3;i++)if(T[t][i]!=a)r.push_back(T[t][i]);sort(r.begin(),r.end());r.erase(unique(r.begin(),r.end()),r.end());return r;};
      auto na=nb(a),nbb=nb(b);vector<int>cm;set_intersection(na.begin(),na.end(),nbb.begin(),nbb.end(),back_inserter(cm));if(cm.size()!=2)continue;bool ok=true;
      for(int s=0;s<2&&ok;s++){int v=s?b:a,o=s?a:b;for(int u:vt[v]){if(dead[u])continue;auto&tr=T[u];if(tr[0]==o||tr[1]==o||tr[2]==o)continue;V3 p[3],old[3];for(int k=0;k<3;k++){old[k]=V[tr[k]];p[k]=tr[k]==v?P:old[k];}
        V3 N2=nrm(p[0],p[1],p[2]),M=nrm(old[0],old[1],old[2]);double l=ln(N2),lm=ln(M);if(l<1e-10||hangs(N2,l,(p[0]+p[1]+p[2])*(1./3))||(!hangs(M,lm,(old[0]+old[1]+old[2])*(1./3))&&dt(N2,M)<.3*l*lm)){ok=false;break;}
        for(int k=0;k<3&&ok;k++)for(int g=1;g<=3;g++){V3 q=p[k]+(p[(k+1)%3]-p[k])*(g/4.);if(fabs(model(q.x,q.y,q.z).d)>.0035){ok=false;break;}}
        V3 q=(p[0]+p[1]+p[2])*(1./3);if(fabs(model(q.x,q.y,q.z).d)>.0035)ok=false;if(!ok)break;}}
      if(!ok)continue;V[a]=P;gone[b]=1;for(int u:vt[b]){if(dead[u])continue;auto&tr=T[u];if(tr[0]==a||tr[1]==a||tr[2]==a){dead[u]=1;continue;}for(int k=0;k<3;k++)if(tr[k]==b)tr[k]=a;vt[a].push_back(u);}
      vector<int>k;for(int u:vt[a])if(!dead[u])k.push_back(u);vt[a]=k;vt[b].clear();did=true;fixed++;}}
    fprintf(stderr,"leaning slivers %d, cleared %d\n",left,fixed);if(!fixed)break;}
  vector<array<int,3>> R;for(size_t t=0;t<T.size();t++)if(!dead[t])R.push_back(T[t]);T=R;fprintf(stderr,"collapsed %ld, triangles %zu\n",done,T.size());
}
#ifndef NOMAIN
int main(int c,char**v){
  string s=v[1];PIECE=s=="MC"?MC:s=="MD"?MD:s=="BC"?BC:s=="BD"?BD:s=="CORE"?CORE:CAST;letters();
  double h=c>3?atof(v[3]):PIECE==CAST?.0203:PIECE==MC?.0213:.0197,tol=c>4?atof(v[4]):.0012,e=1.234e-3;vector<double>x,y,z;
  if(PIECE==MC||PIECE==MD){x=axis(-6.2+e,6.2,h,PIECE==MC?-1.3:1,PIECE==MC?1.3:0,.011);y=axis(-8.6+e,8.9,h,PIECE==MC?-1.85:1,PIECE==MC?-1.02:0,.011);
    if(PIECE==MC){z=axis(-.13+e,2.36,h);double a=2.40*KB*KA-.0022-8*.011;while(z.back()>a-.004)z.pop_back();auto q=axis(a,2.95,.011,a+.19,9,h);z.insert(z.end(),q.begin(),q.end());}else z=axis(-3.2+e,.12,h);}
  else if(PIECE==BC||PIECE==BD){x=axis(-6.85+e,6.85,h,-.17,.17,.0091);y=axis(-8.2+e,9.35,h,2.5,2.8,.0091);z=PIECE==BC?axis(-.1+e,3.0,h):axis(-3.0+e,.1,h);}
  else if(PIECE==CORE){x=axis(-6+e,6,h,-.17,.17,.0091);y=axis(-8.2+e,8.6,h,2.5,2.8,.0091);z=axis(-2.2+e,2.2,h);}
  else{x=axis(-5.6+e,5.6,h);y=axis(-5.9+e,7.3,h);z=axis(-3.15+e,3.15,h);}
  mesh(x,y,z);decimate(tol);
  FILE*f=fopen(v[2],"wb");char hd[80];memset(hd,32,80);string t="3417-"+s+" inches"; memcpy(hd,t.c_str(),t.size());fwrite(hd,1,80,f);uint32_t n=T.size();fwrite(&n,4,1,f);
  for(auto&t:T){V3 a=V[t[0]],b=V[t[1]],d=V[t[2]],N=cr(b-a,d-a);double l=ln(N);N=N*(1/(l>0?l:1));float q[12]={(float)N.x,(float)N.y,(float)N.z,(float)a.x,(float)a.y,(float)a.z,(float)b.x,(float)b.y,(float)b.z,(float)d.x,(float)d.y,(float)d.z};fwrite(q,4,12,f);uint16_t o=0;fwrite(&o,2,1,f);}
  fclose(f);
}
#endif
