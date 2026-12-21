// Step 2B battlefield (our own illustration): the king on a rock ledge, a deep gorge, the enemy on the far plateau,
// layered mountains and a sunset low on screen-left. One master camera; B1 is the 2.39 crop of the same 1.43 frame.
// The king's army stands on a slope that falls away below the 2.39 band: every soldier, spear tip, shield and standard
// is tested against the band's lower edge (plus a 2% margin) through the real camera before it is placed.
#pragma once
#include "army3.hpp"
namespace gz{
const float HFOV=57.f,PITCH=-2.03f*PI/180;const V CAM(0,.84f,0);
const float BAND_BOT_FRAC=.5f+.5f*(1.43f/2.39f),MARGIN_FRAC=.02f;   // band edge as a fraction of frame height, and the 2% margin
inline V sunDir(){return unit(V(-.465f,.115f,.877f));}
inline void aim(Renderer&R){R.aim(CAM,CAM+V(0,tan(PITCH),1)*100.f,HFOV);}
// world height at which a point at (x,z) projects exactly to image row `row` (camera has no roll, so x does not matter)
inline float yAtRow(const Renderer&R,float x,float z,float row){float k=(R.Hh*.5f+R.cyOff-row)*2*R.tanH/R.W;V d0=V(x,0,z)-R.cp;
 float a=R.cv.y-k*R.cn.y,b=(d0.x*R.cv.x+d0.z*R.cv.z)-k*(d0.x*R.cn.x+d0.z*R.cn.z);return R.cp.y-b/a;}
inline float armyLimit(const Renderer&R,float x,float z){return yAtRow(R,x,z,R.Hh*(BAND_BOT_FRAC+MARGIN_FRAC));}

// ---- terrain ----
inline float fslope(float x,float z){return max(-2.3f-.292f*z+.95f*ss(13.f,6.f,z)-.4f*ss(.35f,.75f,noise(x*.07f+3,z*.1f))-.22f*abs(noise(x*.35f,z*.35f)),-60.f);}
struct GD{float d,side,s;};
inline GD gdist(float x,float z){static const float P[][2]={{-340,10},{-220,30},{-120,48},{-50,62},{20,82},{100,116},{200,170},{330,250},{520,380},{780,580}};
 GD best{1e9f,0,0};float acc=0;for(int i=0;i<9;i++){float ax=P[i][0],az=P[i][1],bx=P[i+1][0],bz=P[i+1][1],dx=bx-ax,dz=bz-az,l2=dx*dx+dz*dz,l=sqrt(l2);
  float t=clip(((x-ax)*dx+(z-az)*dz)/l2,0,1),px=ax+dx*t-x,pz=az+dz*t-z,d=sqrt(px*px+pz*pz);if(d<best.d){best.d=d;best.s=acc+t*l;best.side=dx*(z-az)-dz*(x-ax);}acc+=l;}return best;}
inline float plateau(float x,float z){return -13.f+2.f*fbm(x*.008f,z*.008f,4)+.8f*noise(x*.04f,z*.04f)+6.f*ss(600,2500,z)*fbm(x*.002f+5,z*.002f,3)+4.f*ss(900,2600,z);}
inline float terrace(float y,float st){float q=y/st,f=q-floor(q);return (floor(q)+ss(.5f,.92f,f))*st;}
inline float farT(float x,float z){
 float b=plateau(x,z);
 // right-hand mesa with layered cliffs
 float mx=(x-1050)/430,mz=(z-2350)/360,rm=sqrt(mx*mx+mz*mz)+.22f*fbm(x*.003f,z*.003f,3);float me=165*ss(1.06f,.88f,rm)+20*ss(1.5f,1.0f,rm);me=terrace(me,22)+4*noise(x*.02f,z*.02f);
 float mx2=(x-1700)/500,mz2=(z-3400)/600,rm2=sqrt(mx2*mx2+mz2*mz2)+.25f*fbm(x*.003f+3,z*.003f,3);me=max(me,terrace(240*ss(1.05f,.8f,rm2),30));
 // left ranges: ridged noise
 auto ridge=[](float x,float z,int o){float a=0,am=.5f,f=1;for(int i=0;i<o;i++){a+=am*(1-abs(noise(x*f,z*f)));am*=.5f;f*=2.03f;}return a;};
 float lm=ss(-120.f,-900.f,x+.12f*z)*ss(1600,3200,z)*(ridge(x*.0011f,z*.0011f,6)*620-120);
 float mid=ss(5500,9000,z)*(ridge(x*.0006f+7,z*.0006f,6)*900-200);
 float far=ss(9000,13000,z)*(ridge(x*.0004f+2,z*.0004f,5)*1300-250);
 float rr=ss(300.f,1400.f,x-.1f*z)*ss(2500,5000,z)*(ridge(x*.0009f+4,z*.0009f,6)*520-100);
 float lh=ss(-80.f,-500.f,x+.1f*z)*ss(500,1300,z)*(ridge(x*.0025f+9,z*.0025f,5)*190-30);
 return b+max(max(max(me,max(lm,0.f)),max(lh,0.f)),max(max(mid,0.f),max(far,max(rr,0.f))));}
inline float terr(float x,float z){
 GD g=gdist(x,z);float w=21+7*noise(g.s*.02f,1.3f)+.035f*g.s;
 float top=g.side<0?fslope(x,z):(z>480?mix(plateau(x,z),farT(x,z),ss(480,1600,z)):plateau(x,z));
 float q=sat((w-g.d)/(w*.62f));if(q<=0)return top;
 float fl=-58+3*noise(g.s*.05f,2.f);float y=mix(top,fl,pow(q,.55f));y=terrace(y+2.2f*noise(x*.06f,z*.06f),4.6f)+.7f*noise(x*.3f,z*.3f)+.3f*noise(x*1.2f,z*1.2f);return min(y,top);}
// the king's rock: a blocky ledge, flat where he stands, a stratified face toward the camera
const V KING(1.44f,0,5.3f);
inline float cragTop(float x,float z){
 auto ell=[&](float cx,float cz,float rx,float rz,float nk){float dx=(x-cx)/rx,dz=(z-cz)/rz;float e=sqrt(dx*dx+dz*dz)+nk*(noise(x*.9f+cx,z*.9f)*.6f+noise(x*2.6f,z*2.6f+cz)*.25f);return (e-1)*min(rx,rz);};
 auto jag=[&](float d){return 1.15f*floor(d*2.8f+.8f*noise(x*1.9f,z*1.9f)+.5f)+1.6f*d+.25f*noise(x*5.f,z*5.f);};
 float dk=length(V(x-KING.x,0,z-KING.z));
 float blocks=-.28f*floor(sat(noise(x*.8f+2,z*.8f)*.5f+.5f)*3)/3.f*ss(.9f,2.f,dk)-.1f*fbm(x*1.1f,z*1.1f,3)*ss(.5f,1.4f,dk)+.03f*noise(x*6,z*6);
 float d1=ell(2.25f,7.0f,2.1f,2.7f,.22f),d2=ell(7.2f,9.f,3.4f,3.8f,.25f),d3=ell(-1.2f,10.5f,1.6f,2.2f,.3f);
 float y1=d1<0?blocks:blocks-jag(d1);
 float y2=-1.05f-.2f*fbm(x*.9f+4,z*.9f,3)-(d2<0?0:jag(d2));
 float y3=-2.6f-.2f*fbm(x*.9f+8,z*.9f,3)-(d3<0?0:jag(d3));
 return max(y1,max(y2,y3));}
// rounded-box rock blocks with a flat cap (the ledge the king stands on) and fractured, stratified faces
struct Blk{V c,r;float top;int seed;};
inline const vector<Blk>& blocks(){static vector<Blk> B={{V(2.15f,-3.2f,7.0f),V(2.2f,3.2f,2.8f),0.f,1},{V(6.4f,-3.9f,8.6f),V(2.7f,2.9f,3.2f),-1.05f,2},{V(10.4f,-4.8f,9.4f),V(3.f,3.2f,3.6f),-2.f,3},
  {V(2.6f,-4.2f,11.2f),V(2.6f,3.4f,2.4f),-.75f,5},{V(4.6f,-4.4f,4.9f),V(1.5f,2.6f,1.3f),-1.6f,6}};return B;}
inline void slab(Mesh&m,const Blk&k,unsigned mt,int nu=150,int nv=90,float amp=.11f){vector<V> P;int st=m.p.size();
 for(int j=0;j<=nv;j++)for(int i=0;i<nu;i++){float a=TAU*i/nu,b=PI*j/nv;V d(cos(a)*sin(b),cos(b),sin(a)*sin(b));
  float n4=pow(pow(abs(d.x),4.f)+pow(abs(d.y),4.f)+pow(abs(d.z),4.f),.25f);V e=d/max(n4,1e-4f);V o(k.seed*3.1f,k.seed*1.7f,k.seed*.7f);
  float f=1+.065f*fbm3(d*2.f+o,4)+.045f*(1-abs(noise3(d*6.f+o)))+.02f*fbm3(d*14.f+o,3);V p=k.c+V(e.x*k.r.x,e.y*k.r.y,e.z*k.r.z)*f;if(p.y>k.top)p.y=k.top+.018f*noise(p.x*5,p.z*5);P.push_back(p);}
 vector<V> N(P.size(),V(0));auto F=[&](int a,int b,int c2){V n=cross(P[b]-P[a],P[c2]-P[a]);N[a]+=n;N[b]+=n;N[c2]+=n;};
 for(int j=0;j<nv;j++)for(int i=0;i<nu;i++){int a=j*nu+i,b=j*nu+(i+1)%nu,c2=a+nu,d2=b+nu;F(a,d2,b);F(a,c2,d2);}
 for(size_t i=0;i<P.size();i++)m.v(P[i],-N[i]);
 for(int j=0;j<nv;j++)for(int i=0;i<nu;i++){unsigned a=st+j*nu+i,b=st+j*nu+(i+1)%nu,c2=a+nu,d2=b+nu;m.tri(a,b,d2,mt);m.tri(a,d2,c2,mt);}}
inline float cragTopAt(float x,float z){float y=-1e9f;for(auto&k:blocks()){float dx=(x-k.c.x)/k.r.x,dz=(z-k.c.z)/k.r.z;if(max(abs(dx),abs(dz))<.85f)y=max(y,k.top);}return y;}
inline bool inCrag(float x,float z,float m){for(auto&k:blocks()){float dx=(x-k.c.x)/(k.r.x*1.05f+m),dz=(z-k.c.z)/(k.r.z*1.05f+m);if(pow(dx,4.f)+pow(dz,4.f)<1)return true;}return false;}
// ---- sky ----
inline V skyF(V d){V sun=sunDir();float y=d.y,s=sat(dot(d,sun)),a=max(y,0.f);
 V zen=col(0x3c4462)*.62f,mid=col(0x7c7a96)*.55f,hz=mix(col(0xc09a8c)*.66f,col(0xffc27c)*1.3f,pow(s,5.f));
 V c=y<0?mix(hz*.5f,col(0x2a201c)*.6f,ss(0.f,-.15f,y)):mix(hz,mix(mid,zen,ss(.12f,.6f,a)),ss(.0f,.12f,a)+.0f);
 c=mix(c,col(0xffc890)*1.2f,.6f*pow(s,8.f)*(1-ss(.0f,.35f,a)));
 if(y>-.02f){float k=1.f/(a+.2f);float u=d.x*k,w=d.z*k;V ts=unit(V(sun.x,0,sun.z));
  auto B=[&](float uu,float ww){float wp=fbm(uu*.5f+3,ww*.5f,3);return fbm(uu*1.1f+1.1f*wp,ww*1.1f+.6f*wp,6)+.35f*fbm(uu*3.4f+5,ww*3.4f,4);};
  float b0=B(u*.7f,w*.7f),b1=B(u*.7f+ts.x*.08f,w*.7f+ts.z*.08f);float cov=ss(-.32f,.18f,b0+.35f*a-.12f*ss(.9f,.997f,s))*ss(-.01f,.04f,y);
  float lit=sat((b0-b1)*2.6f+.5f),dens=sat((b0+.2f)*1.1f);
  V shade=mix(col(0x705a66)*.42f,col(0x3c3244)*.38f,dens),litc=mix(col(0xa88690)*.5f,col(0xffb26e)*(1.05f+2.2f*pow(s,6.f)),sat(pow(s,2.5f)*1.4f));
  V cc=mix(shade,litc,lit*(1-.25f*dens)*.85f);cc+=col(0xffd59a)*(1.2f*pow(s,12.f))*(1-dens)*.8f;cc*=1-.28f*ss(.25f,.75f,a);c=mix(c,cc,cov*.95f);}
 c+=col(0xffc27a)*(.35f*pow(s,10.f)+1.5f*pow(s,90.f));if(s>.99975f)c+=V(48,38,24);return c;}
inline V hazeF(V d){float s=sat(dot(d,sunDir()));return mix(col(0x9a8484)*.42f,col(0xffc08a)*1.35f,pow(s,7.f));}
inline void setup(Renderer&R){R.E.sky=true;R.E.skyF=skyF;R.E.sun=sunDir();R.E.sunC=col(0xffb46e)*4.2f;R.E.sunR=.016f;R.E.skyK=.58f;
 R.E.hazeK=1.f/2600;R.E.hazeY0=0;R.E.hazeHs=900;R.E.hazeF=hazeF;R.E.dustK=.0011f;R.E.dustHs=9;R.E.dustY0=-22;R.E.dustC=col(0xb8926e)*.62f;R.E.amb=V(.012f,.011f,.013f);}

struct Anim{float up=0,army=0,t=0;bool armyOn=true;};
struct Mark{size_t p,t;};inline Mark mark(const Mesh&m){return {m.p.size(),m.t.size()};}
inline void rollback(Mesh&m,Mark k){m.p.resize(k.p);m.n.resize(k.p);m.q.resize(k.p);m.t.resize(k.t);}
inline bool hidden(const Mesh&m,Mark k,const Renderer&R){for(size_t i=k.p;i<m.p.size();i++){const V&p=m.p[i];if(p.y>armyLimit(R,p.x,p.z))return false;}return true;}
struct Stats{int friendly=0,standards=0,skipped=0,tilted=0,enemy=0,riders=0,flags=0;};

// a frustum-shaped grid: x = s * (kx*z + x0), z from z0 to z1 with quadratic spacing (finer near)
template<class F>void fgrid(Mesh&m,int nx,int nz,float z0,float z1,float kx,float x0,F f,unsigned mt){unsigned st=m.p.size();
 for(int j=0;j<=nz;j++)for(int i=0;i<=nx;i++){float tz=j/float(nz),z=z0+(z1-z0)*tz*tz,x=(i/float(nx)*2-1)*(kx*z+x0);float e=max(.05f,.6f*(kx*z+x0)*2/nx);
  V nn(f(x-e,z)-f(x+e,z),2*e,f(x,z-e)-f(x,z+e));m.v(V(x,f(x,z),z),nn);}
 for(int j=0;j<nz;j++)for(int i=0;i<nx;i++){unsigned a=st+j*(nx+1)+i;m.tri(a,a+1,a+nx+2,mt);m.tri(a,a+nx+2,a+nx+1,mt);}}

inline Stats build(Mesh&m,const Renderer&R,const Anim&an,int q=1){Stats st;float t=an.t;
 unsigned grd=m.mat(col(0x7a6248),GROUND),grd2=m.mat(col(0x6e5a44),GROUND),rk=m.mat(col(0x8e7864),ROCK),rk2=m.mat(col(0x8a6a52),ROCK),far=m.mat(col(0x7c6a5c),ROCK);
 // terrain: near slope, gorge and plateau, far mesas and ranges, the crag
 auto T=[](float x,float z){return terr(x,z);};
 fgrid(m,420*q,260*q,-2,60,.72f,14,T,grd2);
 fgrid(m,1100*q,1000*q,58,1600,.75f,40,[](float x,float z){float y=terr(x,z);return y;},grd);
 fgrid(m,560*q,420*q,1600,22000,.8f,300,[](float x,float z){return farT(x,z);},far);
 for(auto&k:blocks())slab(m,k,rk,84*q,52*q);
 // boulders on the ledge and along the far rim
 for(int i=0;i<16;i++){float x=mix(3.6f,9.5f,H(i+900)),z=mix(5.5f,12.f,H(i+901));if(length(V(x-KING.x,0,z-KING.z))<2.2f)continue;float r=mix(.25f,.9f,H(i+902));
  float ty=cragTopAt(x,z);if(ty<-50)continue;m.rock(V(x,ty+r*.12f,z),V(r*1.3f,r*.6f,r),rk2,i+40,48,28,.3f);}
 for(int i=0;i<140;i++){float x=mix(-220.f,260.f,H(i+950)),z=mix(90.f,420.f,H(i+951));GD g=gdist(x,z);if(g.side<0)continue;float w=21+7*noise(g.s*.02f,1.3f)+.035f*g.s;if(g.d<w+1||g.d>w+18)continue;
  float r=mix(.6f,2.4f,H(i+952));m.rock(V(x,terr(x,z)+r*.15f,z),V(r*1.4f,r*.6f,r),rk,i+80,16,9,.4f);}
 for(int i=0;i<70;i++){const Blk&k=blocks()[i%3];float a=TAU*H(i+1300),b=mix(.35f,1.3f,H(i+1301));V d(cos(a)*sin(b),cos(b),sin(a)*sin(b));float n4=pow(pow(abs(d.x),4.f)+pow(abs(d.y),4.f)+pow(abs(d.z),4.f),.25f);
  V p=k.c+V(d.x*k.r.x,d.y*k.r.y,d.z*k.r.z)/n4;p.y=min(p.y,k.top);if(length(V(p.x-KING.x,0,p.z-KING.z))<1.1f)continue;float r=mix(.18f,.75f,H(i+1302)*H(i+1303));
  m.rock(p+V(0,-r*.25f,0),V(r*1.3f,r*.75f,r),rk2,i+300,40,24,.3f);}
 // ---- the king ----
 KingMats3 km=kingMats(m);king3(m,KING,-PI/2+.06f,an.up,t,km);
 // ---- the enemy on the far plateau ----
 {Kit ek[3];unsigned iron=m.mat(col(0x22221f),METAL),blk=m.mat(col(0x1a1614)),crim=m.mat(col(0x6a1a14),CLOTH),crim2=m.mat(col(0x4a1814),CLOTH),shaft=m.mat(col(0x2a1c12)),skin=m.mat(col(0x5a3a26),SKIN),flagc=m.mat(col(0x8a1c16),CLOTH),pe=m.mat(col(0x14100e));
  ek[0]={blk,iron,skin,iron,iron,shaft,flagc};ek[1]={crim2,iron,skin,iron,iron,shaft,flagc};ek[2]={crim,blk,skin,crim,iron,shaft,flagc};ek[2].helmet=false;
  unsigned horse=m.mat(col(0x3a2a20)),horse2=m.mat(col(0x1c1612));
  struct Fm{float x,z,w,d;int kind;};Fm fm[]={{-125,98,46,16,0},{-75,104,34,12,0},{-35,106,28,9,1},{-160,135,44,18,0},{0,150,48,20,0},{-95,170,56,22,0},{55,205,40,16,1},
   {-30,250,64,24,0},{130,280,66,24,0},{-170,270,60,26,0},{40,330,80,26,0},{200,350,70,26,0},{-110,360,84,30,0},{-260,380,80,26,0},{120,430,90,30,0},{280,460,90,30,0},
   {-40,470,110,34,0},{-220,520,100,32,0},{60,580,130,40,0},{240,620,120,36,0},{-140,650,140,40,0},{0,760,180,50,0},{-300,780,140,40,0},{300,800,160,40,0}};
  int n=0,nf=0;for(auto&f:fm){for(float z=f.z-f.d/2;z<f.z+f.d/2;z+=f.kind?3.2f:1.35f)for(float x=f.x-f.w/2;x<f.x+f.w/2;x+=f.kind?2.2f:1.1f,n++){
    float uu=(x-f.x)/(f.w/2),ww=(z-f.z)/(f.d/2);if(uu*uu*.6f+ww*ww*.8f+.55f*noise(x*.05f+f.x,z*.05f)+.25f*noise(x*.2f,z*.2f)>.95f)continue;if(noise(x*.09f+3,z*.09f)>.45f)continue;
    float jx=x+(H(n+60000)-.5f)*.6f,jz=z+(H(n+61000)-.5f)*.6f;GD g=gdist(jx,jz);float w=21+7*noise(g.s*.02f,1.3f)+.035f*g.s;if(g.side<0||g.d<w+3)continue;
    float y=terr(jx,jz),yaw=-PI/2-.35f+(H(n+62000)-.5f)*.25f;   // facing the camera side, toward the king's ridge
    if(f.kind==1){rider(m,V(jx,y,jz),yaw+PI,H(n)<.5f?horse:horse2,blk,iron,crim,shaft,n,t);st.riders++;continue;}
    Pose P;P.det=jz<230?1:0;P.weapon=H(n+63000)<.8f?1:2;P.shield=H(n+64000)<.6f;P.up=.04f*sin(t*1.2f+n);figure(m,V(jx,y,jz),yaw+PI,mix(.96f,1.05f,H(n+65000)),ek[int(H(n+66000)*3)%3],P,n+70000);st.enemy++;}
   // crimson banners along each front and a big one in the middle
   for(float x=f.x-f.w/2+3;x<f.x+f.w/2-2;x+=mix(5.f,9.f,H(nf+67000)),nf++){float z=f.z-f.d/2+1+.5f*noise(x,f.z);GD g=gdist(x,z);float w=21+7*noise(g.s*.02f,1.3f)+.035f*g.s;if(g.side<0||g.d<w+3)continue;
    pennant(m,V(x,terr(x,z),z),mix(5.5f,7.5f,H(nf+68000)),mix(2.6f,3.8f,H(nf+68100)),t,nf,shaft,flagc,pe);st.flags++;}
   pennant(m,V(f.x,terr(f.x,f.z),f.z),9,4.5f,t,nf+5000,shaft,flagc,pe);st.flags++;}}
 // ---- the king's army on the slope below the band ----
 if(an.armyOn){unsigned g0=m.grp;m.grp=2;
  FMat fk{m.mat(col(0x7a4a2e),SKIN),m.mat(col(0xa8743a),METAL),m.mat(col(0xd4a447),METAL),m.mat(col(0x986634),LAMEL),m.mat(col(0x7a2a1c),CLOTH),m.mat(col(0xb08850),CLOTH),
   m.mat(col(0x3a2416)),m.mat(col(0x4a3020)),m.mat(col(0x8a8478),STEEL),m.mat(col(0xd8c49a),CLOTH),m.mat(col(0x4a4846),METAL),m.mat(col(0x9c6a34),METAL)};
  FMat fk2=fk;fk2.turban=m.mat(col(0xc8742a),CLOTH);fk2.tunic=m.mat(col(0x8a5a2a),CLOTH);FMat fk3=fk;fk3.turban=m.mat(col(0x8a2a22),CLOTH);fk3.tunic2=m.mat(col(0x5a3a22),CLOTH);
  unsigned pole=m.mat(col(0x3a2816)),sgold=m.mat(col(0xd6a645),METAL),scloth=m.mat(col(0xe2aa34),CLOTH),semb=m.mat(col(0x7a3a14));
  int n=0;for(float z=5.f;z<62;z+=.95f)for(float x=-(.66f*z+8);x<6+.2f*z;x+=.74f,n++){
   float jx=x+(H(n*3+1)-.5f)*.45f,jz=z+(H(n*3+2)-.5f)*.45f;if(H(n+7)<.06f||inCrag(jx,jz,.7f))continue;if(fmod(abs(jx+40.f),17.f)<.9f)continue;
   float y=terr(jx,jz),lim=armyLimit(R,jx,jz);if(y<fslope(jx,jz)-.8f)continue;SP P;P.K=mix(.95f,1.06f,H(n+9));P.det=jz<15?2:jz<34?1:0;float hr=H(n+10);P.helm=hr<.55f?0:hr<.9f?1:2;
   float sr=H(n+11);P.shieldPos=sr<.68f?0:sr<.9f?1:2;P.weapon=H(n+12)<.42f?1:2;P.tilt=(H(n+13)-.5f)*.3f;P.t=t;P.raise=ss(0.f,1.f,sat((an.army-.25f*H(n+14)-jz/300)/.6f))*(.55f+.45f*H(n+18));
   float head=y+1.84f*P.K;if(head>lim){st.skipped++;continue;}
   {float hx,hy;R.project(V(jx,head,jz),hx,hy);if(hy>R.Hh*1.02f){P.weapon=2;P.shieldPos=H(n+19)<.5f?0:2;}}
   {Mark mk=mark(m);SP Q=P;Q.raise=0;bool ok=false;for(int tr=0;tr<3&&!ok;tr++){if(tr==1){Q.weapon=2;}if(tr==2){Q.shieldPos=2;}
     soldier3(m,V(jx,y,jz),-PI/2+(H(n+15)-.5f)*.42f,H(n+16)<.4f?fk:H(n+16)<.7f?fk2:fk3,Q,n);ok=hidden(m,mk,R);if(!ok)rollback(m,mk);}
    if(!ok){st.skipped++;continue;}if(Q.weapon!=P.weapon)st.tilted++;P.weapon=Q.weapon;P.shieldPos=Q.shieldPos;
    if(P.raise>0){rollback(m,mk);soldier3(m,V(jx,y,jz),-PI/2+(H(n+15)-.5f)*.42f,H(n+16)<.4f?fk:H(n+16)<.7f?fk2:fk3,P,n);}}
   st.friendly++;
   if(jz>13.f&&H(n*7+3)<(jz<24?.035f:.06f)){float sx=jx+.5f,sz=jz+.25f,sy=terr(sx,sz),sl=armyLimit(R,sx,sz);float Hp=min(5.2f,sl-sy-.42f)-mix(0.f,.9f,H(n+17));
    if(Hp>2.9f){Mark mk=mark(m);standard3(m,V(sx,sy,sz),Hp,t,n,pole,scloth,sgold,semb);if(!hidden(m,mk,R)){rollback(m,mk);continue;}
     if(an.army>0){rollback(m,mk);standard3(m,V(sx,sy,sz),Hp+.8f*ss(0.f,1.f,sat((an.army-.1f)/.7f)),t,n,pole,scloth,sgold,semb);}st.standards++;}}}
  m.grp=g0;}
 return st;}
}
