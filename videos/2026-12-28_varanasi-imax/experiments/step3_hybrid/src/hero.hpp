// Detailed figures for the battlefield (our own designs): the king, troopers at three levels of detail,
// golden standards for the king's army and dark-crimson pennants for the enemy. Local frame: x forward, y up, z left.
#pragma once
#include "people.hpp"
struct KingMats{unsigned bronze,gold,leather,dark,cloth,lining,trim,steel,skin,crest;};
inline void king(Mesh&m,V at,float yaw,float up,float t,const KingMats&k){
 Xf T0=m.T;m.T=Xf(at,yaw,0,0,1.f);const int S=16;float u=ss(0.f,1.f,up);
 V fL(.17f,0,.16f),fR(-.13f,0,-.18f),hipL(0,.97f,.105f),hipR(-.01f,.97f,-.105f),kL(.15f,.53f,.15f),kR(-.06f,.53f,-.16f);
 for(int s=0;s<2;s++){V hp=s?hipR:hipL,kn=s?kR:kL,ft=s?fR:fL,an=ft+V(0,.1f,0);
  m.tube(hp,kn,.115f,.082f,k.leather,S);m.blob(kn+V(.035f,.01f,0),V(.058f,.07f,.062f),k.bronze,s+11,0,12,8);
  m.tube(kn+V(.01f,-.02f,0),an+V(0,.05f,0),.084f,.062f,k.bronze,S,false);m.tube(kn+V(.012f,-.06f,0),kn+V(.012f,-.08f,0),.087f,.087f,k.gold,S,false);
  m.tube(an+V(0,.09f,0),ft+V(0,.02f,0),.07f,.075f,k.leather,S,false);m.blob(ft+V(.07f,.05f,0),V(.16f,.058f,.075f),k.leather,s+13,0,14,7);}
 m.blob(V(0,1.f,0),V(.15f,.13f,.195f),k.leather,15,0,14,8);
 m.tube(V(0,1.02f,0),V(0,1.1f,0),.214f,.21f,k.dark,S,false);m.tube(V(0,1.048f,0),V(0,1.068f,0),.218f,.218f,k.gold,S,false);
 for(int i=0;i<16;i++){float a=TAU*(i+.5f)/16;V d(cos(a),0,sin(a)),tg(-sin(a),0,cos(a));V top=V(0,1.03f,0)+d*.212f,bot=V(0,.74f,0)+d*.258f;
  m.quad(top-tg*.041f,top+tg*.041f,bot+tg*.047f,bot-tg*.047f,i%2?k.leather:k.bronze);m.blob(bot+V(0,.03f,0)+d*.004f,V(.012f),k.gold,40+i,0,5,3);}
 m.tube(V(0,1.07f,0),V(.015f,1.3f,0),.196f,.222f,k.bronze,S);m.blob(V(.02f,1.37f,0),V(.17f,.15f,.242f),k.bronze,16,0,20,12);
 m.tube(V(-.155f,1.1f,0),V(-.172f,1.42f,0),.018f,.018f,k.gold,8);   // spine ridge on the backplate
 m.tube(V(0,1.47f,0),V(0,1.5f,0),.1f,.09f,k.gold,S,false);m.tube(V(0,1.47f,0),V(.01f,1.56f,0),.068f,.062f,k.skin,12,false);
 V hd(.015f,1.665f,0);m.blob(hd,V(.105f,.125f,.095f),k.skin,17,0,14,10);m.blob(hd+V(-.012f,.042f,0),V(.122f,.108f,.113f),k.bronze,18,0,18,12);
 m.tube(hd+V(-.012f,-.016f,0),hd+V(-.012f,.012f,0),.125f,.125f,k.gold,S,false);for(int s:{-1,1})m.blob(hd+V(.045f,-.055f,s*.089f),V(.05f,.075f,.02f),k.bronze,19+s,0,10,6);
 m.blob(hd+V(-.09f,-.075f,0),V(.045f,.075f,.105f),k.bronze,22,0,10,6);
 for(int i=0;i<18;i++){float a=i/17.f,th=mix(-.5f,2.45f,a)+.04f*sin(t*3+i);V c=hd+V(-.012f-sin(th)*.155f,.06f+cos(th)*.155f,.008f*sin(t*2+i));m.blob(c,V(.03f+.014f*sin(a*PI),.06f,.022f),k.crest,23+i,0,8,5);}
 for(int s:{-1,1}){V Sh(-.005f,1.455f,s*.25f);for(int i=0;i<3;i++)m.blob(Sh+V(0,-.038f*i,s*.032f*i),V(.138f-.012f*i,.056f,.122f-.01f*i),k.bronze,24+i+s*3,0,14,7);
  m.tube(Sh+V(-.12f,-.105f,s*.085f),Sh+V(.12f,-.105f,s*.085f),.011f,.011f,k.gold,6);m.blob(V(-.07f,1.465f,s*.215f),V(.036f),k.gold,33+s,0,10,6);}   // pauldrons, trim, brooches
 {V S0(-.01f,1.42f,.255f),E(-.05f,1.16f,.31f),Hn(.06f,.93f,.3f);m.tube(S0,E,.072f,.062f,k.leather,12);m.tube(E,Hn,.064f,.052f,k.bronze,12);m.tube(E+V(.005f,-.03f,0),E+V(.01f,-.06f,0),.06f,.06f,k.gold,12,false);m.blob(Hn+V(.012f,-.04f,0),V(.056f,.062f,.05f),k.leather,30,0,10,7);}
 V S0(-.01f,1.42f,-.255f);float a1=mix(.28f,2.72f,u),a2=mix(.62f,3.05f,u);V d1=unit(V(sin(a1),-cos(a1),-.22f*(1-u)-.07f)),E=S0+d1*.3f,d2=unit(V(sin(a2),-cos(a2),-.05f)),Hn=E+d2*.285f;
 m.tube(S0,E,.072f,.062f,k.leather,12);m.tube(E,Hn,.064f,.052f,k.bronze,12);m.tube(E+d2*.03f,E+d2*.055f,.06f,.06f,k.gold,12,false);
 V sd=unit(mix(V(.5f,-1,.06f),V(.1f,1,-.05f),u)+V(0,0,0));m.blob(Hn,V(.058f,.056f,.052f),k.leather,31,0,10,7);
 V g=unit(cross(sd,abs(sd.y)<.9f?Y:X));m.tube(Hn-sd*.075f,Hn+sd*.1f,.019f,.019f,k.dark,8);m.tube(Hn+sd*.11f-g*.12f,Hn+sd*.11f+g*.12f,.017f,.017f,k.gold,8);
 for(int s:{-1,1})m.blob(Hn+sd*.11f+g*(.125f*s),V(.022f),k.gold,34,0,8,5);m.blob(Hn-sd*.1f,V(.031f),k.gold,35,0,10,6);m.blade(Hn+sd*.125f,sd,g,.96f,.033f,.008f,k.steel,10);
 auto CP=[&](float uu,float vv,float off)->V{float wz=mix(.22f,-.22f,uu);V top(-.115f-.05f*sin(PI*uu),1.47f-.02f*sq(2*uu-1),wz);
  float fold=(.045f+.11f*vv)*sin(uu*TAU*3.2f+1.3f+t*1.1f*vv)+.022f*vv*sin(uu*TAU*7.f+t*2.3f);
  return top+V(-.2f*vv-.2f*vv*vv+fold+.045f*vv*sin(t*2.7f+uu*6+vv*3)+off,-1.27f*vv+.1f*vv*vv+.045f*vv*vv*sin(t*2.1f+uu*4),wz*.3f*vv-(.26f*vv*vv+.05f*vv)+.05f*vv*sin(t*1.7f+vv*5+uu*2));};
 auto region=[&](float u0,float u1,float v0,float v1,float off,unsigned mt,int nu,int nv){m.sheet(nu,nv,[&](float a,float b){return CP(mix(u0,u1,a),mix(v0,v1,b),off);},mt);};
 region(.045f,.955f,0,.93f,-.006f,k.cloth,30,36);region(0,.045f,0,1,-.007f,k.trim,2,36);region(.955f,1,0,1,-.007f,k.trim,2,36);region(.045f,.955f,.93f,1,-.007f,k.trim,30,3);region(0,1,0,1,.006f,k.lining,24,30);
 {V c=CP(.5f,.34f,-.02f),tu=unit(CP(.53f,.34f,-.02f)-CP(.47f,.34f,-.02f)),tv=unit(CP(.5f,.37f,-.02f)-CP(.5f,.31f,-.02f)),nn=unit(cross(tu,tv));int n=24;unsigned st=m.p.size();
  for(int i=0;i<n;i++){float a=TAU*i/n;m.v(c+(tu*cos(a)+tv*sin(a))*.085f-nn*.004f);}unsigned cc=m.v(c-nn*.006f);for(int i=0;i<n;i++)m.tri(cc,st+i,st+(i+1)%n,k.trim);
  for(int i=0;i<12;i++){float a=TAU*i/12;V dd=tu*cos(a)+tv*sin(a);m.tube(c+dd*.1f-nn*.004f,c+dd*.16f-nn*.004f,.013f,0,k.trim,4,false);}}
 m.T=T0;}
struct FK{unsigned armor,trim,cloth,leather,skin,steel,shaft,crest,shield,rim,boss,cloak;};
struct TP{float raise=0,tilt=0,t=0;int weapon=1,det=1;bool shield=true,cloak=false,crest=true;};
inline void trooper(Mesh&m,V at,float yaw,float K,const FK&k,const TP&P,int seed){
 Xf T0=m.T;m.T=Xf(at,yaw,0,0,K);int S=P.det>=2?12:P.det?7:4,bn=P.det>=2?12:P.det?7:5,bv=P.det>=2?8:P.det?5:3;float r=P.raise,sp=.13f+.05f*H(seed);
 V fL(.09f*H(seed+1),0,sp),fR(-.07f*H(seed+2),0,-sp),hL(0,.95f,.1f),hR(0,.95f,-.1f);
 for(int s=0;s<2;s++){V hp=s?hR:hL,ft=s?fR:fL,kn=mix(hp,ft,.52f)+V(.05f,0,0);m.tube(hp,kn,.09f,.068f,k.cloth,S);m.tube(kn,ft+V(0,.08f,0),.066f,.05f,P.det?k.armor:k.leather,S,false);
  if(P.det)m.blob(ft+V(.05f,.04f,0),V(.12f,.045f,.055f),k.leather,seed+s,0,S,4);}
 if(P.det>=1){int ns=P.det>=2?12:8;for(int i=0;i<ns;i++){float a=TAU*(i+.5f)/ns;V d(cos(a),0,sin(a)),tg(-sin(a),0,cos(a));V top=V(0,1.02f,0)+d*.2f,bot=V(0,.72f,0)+d*.245f;m.quad(top-tg*.052f,top+tg*.052f,bot+tg*.058f,bot-tg*.058f,i%2?k.cloth:k.leather);}}
 else m.tube(V(0,1.02f,0),V(0,.74f,0),.2f,.24f,k.cloth,S,false);
 m.tube(V(0,.98f,0),V(.01f,1.3f,0),.185f,.205f,k.armor,S);if(P.det)m.blob(V(.015f,1.36f,0),V(.16f,.14f,.226f),k.armor,seed+3,0,bn,bv);if(P.det)m.tube(V(0,1.03f,0),V(0,1.065f,0),.207f,.207f,k.trim,S,false);
 V hd(.01f,1.63f,0);m.blob(hd,V(.095f,.115f,.088f),k.skin,seed+4,0,bn,bv);m.blob(hd+V(-.01f,.04f,0),V(.116f,.1f,.108f),k.armor,seed+5,0,bn,bv);
 if(P.det)for(int s:{-1,1})m.blob(hd+V(.04f,-.05f,s*.083f),V(.045f,.065f,.018f),k.armor,seed+6,0,8,5);
 if(P.crest){if(P.det){int nc=P.det>=2?10:5;for(int i=0;i<nc;i++){float a=i/(nc-1.f),th=mix(-.4f,2.2f,a);m.blob(hd+V(-.01f-sin(th)*.14f,.05f+cos(th)*.14f,0),V(.027f,.046f,.019f),k.crest,seed+i,0,6,4);}}
  else m.tube(hd+V(-.01f,.12f,0),hd+V(-.06f,.21f,0),.035f,.012f,k.crest,4,false);}
 for(int s:{-1,1})m.blob(V(0,1.425f,s*.235f),V(.125f,.062f,.112f),k.armor,seed+7+s,0,bn,bv);
 float a1=mix(.2f,2.6f,r)+.2f*(H(seed+9)-.5f)*r,a2=mix(.5f,2.95f,r);V SR(0,1.41f,-.235f),d1=unit(V(sin(a1),-cos(a1),-.16f*(1-r)-.05f)),eR=SR+d1*.3f,d2=unit(V(sin(a2),-cos(a2),-.04f)),hRt=eR+d2*.28f;
 m.tube(SR,eR,.058f,.05f,k.cloth,S);m.tube(eR,hRt,.05f,.042f,P.det?k.armor:k.skin,S);m.blob(hRt,V(.045f),k.leather,seed+10,0,bn,bv);
 V SL(0,1.41f,.235f),hLt=P.shield?V(.27f,1.12f+.25f*r,.24f):V(.05f,.9f,.28f),eL=(SL+hLt)*.5f+V(-.06f,-.08f,.07f);m.tube(SL,eL,.058f,.05f,k.cloth,S);m.tube(eL,hLt,.05f,.042f,P.det?k.armor:k.skin,S);
 if(P.shield){V c=hLt+V(.07f,0,.01f);int ns=P.det>=2?20:P.det?12:8;m.blob(c,V(.035f,.37f,.37f),k.shield,seed+11,0,ns,P.det>=2?8:4);
  if(P.det){unsigned st=m.p.size();for(int i=0;i<ns;i++){float a=TAU*i/ns;m.tube(c+V(0,cos(a)*.37f,sin(a)*.37f),c+V(0,cos(a+TAU/ns)*.37f,sin(a+TAU/ns)*.37f),.022f,.022f,k.rim,5,false);}(void)st;m.blob(c+V(.04f,0,0),V(.04f,.07f,.07f),k.boss,seed+12,0,10,6);}}
 if(P.weapon==1){V sdr=unit(V(.05f+P.tilt,1,0)),sdu=unit(V(.15f+.6f*H(seed+31),1,-.15f+.3f*H(seed+32)));V sd=unit(mix(sdr,sdu,r));V a=hRt-sd*(1.f-.4f*r),b=hRt+sd*(1.95f+.1f*r);
  m.tube(a,b,.022f,.02f,k.shaft,P.det>=2?6:4,false);if(P.det)m.blade(b,sd,V(0,0,1),.34f,.042f,.011f,k.steel,6);else m.tube(b,b+sd*.3f,.04f,0,k.steel,4,false);}
 if(P.weapon==2){V sd=unit(mix(V(.45f,-1,.05f),V(.15f,1,-.05f),r));m.tube(hRt-sd*.08f,hRt+sd*.1f,.017f,.017f,k.leather,6);V g=unit(cross(sd,abs(sd.y)<.9f?Y:X));m.tube(hRt+sd*.1f-g*.09f,hRt+sd*.1f+g*.09f,.014f,.014f,k.trim,6);
  if(P.det)m.blade(hRt+sd*.11f,sd,g,.78f,.028f,.007f,k.steel,8);else m.tube(hRt+sd*.11f,hRt+sd*.85f,.02f,.008f,k.steel,4);}
 if(P.cloak&&P.det){auto f=[&](float a,float b){float wz=mix(.2f,-.2f,a);return V(-.12f-.05f*sin(PI*a)-.12f*b-.06f*b*b+.03f*sin(a*14+P.t*2+seed),1.44f-.62f*b,wz*(1+.3f*b)-.18f*b*b+.03f*b*sin(P.t*1.7f+seed));};m.sheet(6,5,f,k.cloak);}
 m.T=T0;}
// king's army: a vexillum standard with a golden sun on top (seen from behind)
inline void standard(Mesh&m,V b,float Hp,float t,int seed,unsigned pole,unsigned cloth,unsigned gold,unsigned emblem){
 m.tube(b,b+V(0,Hp,0),.035f,.03f,pole,6,false);V top=b+V(0,Hp,0);m.tube(top+V(.84f,-.32f,0),top+V(-.84f,-.32f,0),.024f,.024f,gold,6);
 {V c=top+V(0,.16f,0);m.blob(c,V(.16f,.16f,.02f),gold,seed,0,16,6);for(int i=0;i<12;i++){float a=TAU*i/12;m.tube(c+V(cos(a),sin(a),0)*.17f,c+V(cos(a),sin(a),0)*.28f,.018f,0,gold,4,false);}}
 auto f=[&](float a,float bb){float w=.35f*bb*sin(t*1.9f+seed+a*2);return top+V(mix(.82f,-.82f,a)-.12f*bb*bb*sin(seed)+.05f*sin(t*1.5f+bb*4),-.34f-2.0f*bb,.08f*sin(a*7+t*2.3f+seed)*bb+w*.4f);};
 m.sheet(10,12,f,cloth);V c=f(.5f,.45f);m.blob(c+V(0,0,-.014f),V(.3f,.3f,.01f),emblem,seed+1,0,14,6);m.blob(c+V(0,0,.014f),V(.3f,.3f,.01f),emblem,seed+2,0,14,6);
 m.sheet(10,1,[&](float a,float bb){return f(a,.94f+.06f*bb);},gold);}
// enemy: a long swallow-tailed dark-crimson pennant flying to image right (+x)
inline void pennant(Mesh&m,V b,float Hp,float len,float t,int seed,unsigned pole,unsigned cloth,unsigned edge){
 m.tube(b,b+V(0,Hp,0),.035f,.028f,pole,6,false);m.tube(b+V(0,Hp,0),b+V(0,Hp+.35f,0),.04f,0,edge,4,false);
 auto f=[&](float a,float bb){float hgt=mix(1.35f,.0f,a*a*.4f);float tail=a>.78f?(bb<.5f?(a-.78f)*1.6f*(.5f-bb):(a-.78f)*1.6f*(bb-.5f)):0;
  return b+V(len*a,Hp-.05f-hgt*bb-.25f*a*a+.12f*a*sin(a*5.f-t*2.5f+seed)+(bb-.5f)*tail*-.6f,.18f*a*sin(a*6.f-t*3.1f+seed));};
 m.sheet(14,4,f,cloth);m.sheet(14,1,[&](float a,float bb){return f(a,.9f+.1f*bb);},edge);}
