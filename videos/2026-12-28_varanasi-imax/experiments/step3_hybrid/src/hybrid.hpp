// Step 3 hybrid scene: Gemini plate B is the locked background (composited in post wherever primary rays find no
// 3D geometry). Real 3D here: the king (king3), a shadow catcher on the plate's rock top under his feet, a holdout card
// that stands in for the plate's rock (so soldiers behind it are hidden along its edge), the slope the friendly army
// stands on, the soldiers with their weapons and shields, and the gold standards.
// One master camera (same as Step 2B). B1 = the 2.39 band of the same frame.
#pragma once
#include "army3.hpp"
namespace hy{
const float HFOV=57.f,PITCH=-2.03f*PI/180;const V CAM(0,.84f,0);
const V KING(1.516f,-.07f,5.58f);                       // feet at 66.7% of frame height, height 42.5%, 75% across
const float BAND_BOT_FRAC=.5f+.5f*(1.43f/2.39f),MARGIN_FRAC=.02f,ROCK_EDGE=.728f;   // plate's rock left edge (fraction of width)
inline V sunDir(){return unit(V(-.465f,.115f,.877f));}
inline void aim(Renderer&R){R.aim(CAM,CAM+V(0,tan(PITCH),1)*100.f,HFOV);}
inline float yAtRow(const Renderer&R,float x,float z,float row){float k=(R.Hh*.5f+R.cyOff-row)*2*R.tanH/R.W;V d0=V(x,0,z)-R.cp;
 float a=R.cv.y-k*R.cn.y,b=(d0.x*R.cv.x+d0.z*R.cv.z)-k*(d0.x*R.cn.x+d0.z*R.cn.z);return R.cp.y-b/a;}
inline float armyLimit(const Renderer&R,float x,float z){return yAtRow(R,x,z,R.Hh*(BAND_BOT_FRAC+MARGIN_FRAC));}
inline float xAtScreen(const Renderer&R,float fx,float z){return (fx-.5f)*2*R.tanH*z;}   // world x at depth z for a screen fraction (no roll)
// the slope below the band, ending at an irregular lip above the plate's canyon
inline float lipZ(float x){return 50.f+5.f*noise(x*.06f,4.2f)+2.f*noise(x*.25f,1.7f);}
inline float fslope(float x,float z){float y=-2.3f-.292f*z+.95f*ss(13.f,6.f,z)-.4f*ss(.35f,.75f,noise(x*.07f+3,z*.1f))-.22f*abs(noise(x*.35f,z*.35f));float e=z-lipZ(x);return e>0?y-6.f*e:y;}
// lighting for the 3D elements (sky only lights and reflects; the visible background is the plate)
inline V skyF(V d){V sun=sunDir();float y=d.y,s=sat(dot(d,sun)),a=max(y,0.f);
 V zen=col(0x3c4462)*.62f,mid=col(0x7c7a96)*.55f,hz=mix(col(0xc09a8c)*.66f,col(0xffc27c)*1.3f,pow(s,5.f));
 V c=y<0?mix(col(0x8a6a50)*.35f,col(0x3a2c22)*.4f,ss(0.f,-.3f,y)):mix(hz,mix(mid,zen,ss(.12f,.6f,a)),ss(.0f,.12f,a));
 return c+col(0xffc27a)*(.35f*pow(s,10.f)+1.5f*pow(s,90.f));}
struct Mats{KingMats3 km;FMat fk[3];unsigned pole,sgold,scloth,semb,grd,card,catcher,scrub,stone;};
inline Mats mats(Mesh&m){Mats M;M.km=kingMats(m);
 FMat a{m.mat(col(0x7a4a2e),SKIN),m.mat(col(0xbc8a4c),METAL),m.mat(col(0xd4a447),METAL),m.mat(col(0x986634),LAMEL),m.mat(col(0x7a2a1c),CLOTH),m.mat(col(0xb08850),CLOTH),
   m.mat(col(0x3a2416)),m.mat(col(0x4a3020)),m.mat(col(0x8a8478),STEEL),m.mat(col(0xd8c49a),CLOTH),m.mat(col(0x4a4846),METAL),m.mat(col(0x9c6a34),METAL)};
 FMat b=a;b.turban=m.mat(col(0xc8742a),CLOTH);b.tunic=m.mat(col(0x8a5a2a),CLOTH);FMat c=a;c.turban=m.mat(col(0x8a2a22),CLOTH);c.tunic2=m.mat(col(0x5a3a22),CLOTH);
 M.fk[0]=a;M.fk[1]=b;M.fk[2]=c;M.pole=m.mat(col(0x3a2816));M.sgold=m.mat(col(0xd6a645),METAL);M.scloth=m.mat(col(0xc8962e),CLOTH);M.semb=m.mat(col(0x7a3a14));
 M.grd=m.mat(col(0x8e6a4a),GROUND);M.card=m.mat(col(0x8a6a4e),HOLD);M.catcher=m.mat(col(0x9a7454),CATCH);M.scrub=m.mat(col(0x4e4a2c),CLOTH);M.stone=m.mat(col(0x9a7a5e),ROCK);return M;}
inline void setup(Renderer&R){R.E.sky=true;R.E.skyF=skyF;R.E.sun=sunDir();R.E.sunC=col(0xffb46e)*4.2f;R.E.sunR=.016f;R.E.skyK=.62f;R.E.hazeK=0;R.E.dustK=0;R.E.amb=V(.012f,.011f,.013f);
 // soft warm-neutral fill from behind the camera so armour and cape detail stay readable on the shaded side
 R.rl.push_back(rectL(V(6,5,-7),V(-6,5,-7),V(6,-3,-7),-1,col(0xffe4c8),.13f));}
struct Mark{size_t p,t;};inline Mark mark(const Mesh&m){return {m.p.size(),m.t.size()};}
inline void rollback(Mesh&m,Mark k){m.p.resize(k.p);m.n.resize(k.p);m.q.resize(k.p);m.t.resize(k.t);}
inline bool hidden(const Mesh&m,Mark k,const Renderer&R){for(size_t i=k.p;i<m.p.size();i++){const V&p=m.p[i];if(p.y>armyLimit(R,p.x,p.z))return false;}return true;}
inline void append(Mesh&f,const Mesh&a){unsigned o=f.p.size();f.p.insert(f.p.end(),a.p.begin(),a.p.end());f.n.insert(f.n.end(),a.n.begin(),a.n.end());f.q.insert(f.q.end(),a.q.begin(),a.q.end());
 for(auto t:a.t){t.a+=o;t.b+=o;t.c+=o;f.t.push_back(t);}}
// static: the army's slope with scrub and stones, the holdout card for the plate's rock, the shadow catcher under the king
inline void buildStatic(Mesh&m,const Renderer&R,const Mats&M){
 unsigned st=m.p.size();int nx=360,nz=240;float z0=2,z1=64;
 for(int j=0;j<=nz;j++)for(int i=0;i<=nx;i++){float tz=j/float(nz),z=z0+(z1-z0)*tz*tz,xr=xAtScreen(R,ROCK_EDGE,z)+3,xl=-(.66f*z+14),x=mix(xl,xr,i/float(nx));float e=.05f+.01f*z;
  V nn(fslope(x-e,z)-fslope(x+e,z),2*e,fslope(x,z-e)-fslope(x,z+e));m.v(V(x,fslope(x,z),z),nn);}
 for(int j=0;j<nz;j++)for(int i=0;i<nx;i++){unsigned a=st+j*(nx+1)+i;m.tri(a,a+1,a+nx+2,M.grd);m.tri(a,a+nx+2,a+nx+1,M.grd);}
 for(int i=0;i<240;i++){float z=mix(8.f,48.f,H(i+3000)),x=mix(-(.6f*z+10),xAtScreen(R,ROCK_EDGE,z),H(i+3001));float y=fslope(x,z),r=mix(.15f,.5f,H(i+3002));
  if(H(i+3003)<.6f)m.blob(V(x,y+r*.4f,z),V(r*1.3f,r*.7f,r*1.2f),M.scrub,i,.35f,8,5);else m.rock(V(x,y+r*.1f,z),V(r*1.2f,r*.5f,r),M.stone,i+40,12,8,.35f);}
 // holdout card standing in for the plate's rock: everything behind it, right of the rock edge, is hidden; it shows the plate
 {float zc=6.2f,xl=xAtScreen(R,ROCK_EDGE,zc);m.quad(V(xl,-40,zc),V(40,-40,zc),V(40,KING.y-.02f,zc),V(xl,KING.y-.02f,zc),M.card);}
 // shadow catcher: the rock top under the king (receives his contact shadow and occlusion; shows the plate)
 {unsigned c=m.v(KING+V(0,.0f,0),V(0,1,0));int n=48;for(int i=0;i<n;i++){float a=TAU*i/n;m.v(KING+V(cos(a)*1.25f,0,sin(a)*1.05f),V(0,1,0));}for(int i=0;i<n;i++)m.tri(c,c+1+i,c+1+(i+1)%n,M.catcher);}}
// the friendly army. ta = seconds since the reveal finished (< 0: still hidden, B1 pose). Every vertex is tested in the B1 pose.
struct Stats{int friendly=0,skipped=0,swapped=0,standards=0;};
inline float raiseOf(int n,float x,float z,float ta){float delay=.5f*sat(abs(x-KING.x)/26.f)+.12f*sat((z-10)/40.f)+.18f*H(n+21);float r=ss(0.f,1.f,(ta-delay)/.45f);return r*(.55f+.45f*H(n+18));}
inline Stats buildArmy(Mesh&m,const Renderer&R,const Mats&M,float ta){Stats st;unsigned g0=m.grp;m.grp=2;int n=0;
 for(float z=5.f;z<52;z+=.95f)for(float x=-(.66f*z+8);x<xAtScreen(R,ROCK_EDGE,z)+.6f;x+=.74f,n++){
  float jx=x+(H(n*3+1)-.5f)*.45f,jz=z+(H(n*3+2)-.5f)*.45f;if(H(n+7)<.05f||jz>lipZ(jx)-1.2f)continue;if(fmod(abs(jx+40.f),17.f)<.9f)continue;
  float y=fslope(jx,jz);SP P;P.K=mix(.95f,1.06f,H(n+9));P.det=jz<15?2:jz<32?1:0;float hr=H(n+10);P.helm=hr<.55f?0:hr<.9f?1:2;
  float sr=H(n+11);P.shieldPos=sr<.68f?0:sr<.9f?1:2;P.weapon=H(n+12)<.3f?1:2;P.tilt=(H(n+13)-.5f)*.3f;P.t=0;P.raise=ta>0?raiseOf(n,jx,jz,ta):0;
  if(y+1.84f*P.K>armyLimit(R,jx,jz)){st.skipped++;continue;}
  {float hx,hy;R.project(V(jx,y+1.84f*P.K,jz),hx,hy);if(hy>R.Hh*1.02f){P.weapon=2;P.shieldPos=H(n+19)<.5f?0:2;}}
  float yaw=-PI/2+(H(n+15)-.5f)*.42f;const FMat&fk=M.fk[H(n+16)<.4f?0:H(n+16)<.7f?1:2];
  Mark mk=mark(m);SP Q=P;Q.raise=0;bool ok=false;for(int tr=0;tr<3&&!ok;tr++){if(tr==1)Q.weapon=2;if(tr==2)Q.shieldPos=2;soldier3(m,V(jx,y,jz),yaw,fk,Q,n);ok=hidden(m,mk,R);if(!ok)rollback(m,mk);}
  if(!ok){st.skipped++;continue;}if(Q.weapon!=P.weapon)st.swapped++;P.weapon=Q.weapon;P.shieldPos=Q.shieldPos;
  if(P.raise>0){rollback(m,mk);soldier3(m,V(jx,y,jz),yaw,fk,P,n);}st.friendly++;}
 m.grp=g0;return st;}
// gold standards (cloth moves every frame; tops tested in the B1 pose)
inline int buildStandards(Mesh&m,const Renderer&R,const Mats&M,float ta,float t){unsigned g0=m.grp;m.grp=2;int k=0,n=0;
 for(float z=5.f;z<52;z+=.95f)for(float x=-(.66f*z+8);x<xAtScreen(R,ROCK_EDGE,z)+.6f;x+=.74f,n++){
  float jx=x+(H(n*3+1)-.5f)*.45f,jz=z+(H(n*3+2)-.5f)*.45f;if(jz<12.f||H(n*7+3)>=(jz<24?.035f:.06f)||jz>lipZ(jx)-2)continue;
  float sx=jx+.5f,sz=jz+.25f;if(sx>xAtScreen(R,ROCK_EDGE,sz)-.8f)continue;float sy=fslope(sx,sz),sl=armyLimit(R,sx,sz);float Hp=min(5.2f,sl-sy-.52f)-mix(0.f,1.7f,H(n+17));if(Hp<2.9f)continue;
  Mark mk=mark(m);standard3(m,V(sx,sy,sz),Hp,t,n,M.pole,M.scloth,M.sgold,M.semb);if(!hidden(m,mk,R)){rollback(m,mk);continue;}
  if(ta>0){rollback(m,mk);standard3(m,V(sx,sy,sz),Hp+.8f*ss(0.f,1.f,(ta-.15f*H(n+22))/.7f),t,n,M.pole,M.scloth,M.sgold,M.semb);}k++;}
 m.grp=g0;return k;}
}
