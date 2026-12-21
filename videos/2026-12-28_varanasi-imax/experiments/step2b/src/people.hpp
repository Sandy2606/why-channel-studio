// People for the Varanasi IMAX stills: soldiers, the king, seated and standing audiences, crew.
// Local frame: x forward, y up, z = the figure's left. K = scale (1 = about 1.8 m).
#pragma once
#include "cine.hpp"
struct Kit{unsigned cloth,armor,skin,helm,metal,shaft,flag;bool helmet=true;};
struct Pose{float up=0,upL=-1,lean=0;int weapon=0;bool shield=false,flag=false,seated=false,cape=false;int det=0;float wind=1,fs=1,fh=3.9f;};
inline void figure(Mesh&m,V at,float yaw,float K,const Kit&k,const Pose&P,int seed){
 Xf T0=m.T;m.T=Xf(at,yaw,0,0,K);int s=P.det>1?10:P.det?7:4,bn=P.det>1?10:P.det?7:4,bv=P.det>1?7:P.det?5:3;float yb=P.seated?.45f:.93f;
 for(int sd:{-1,1}){
  if(P.seated){m.tube(V(0,yb,sd*.11f),V(.46f,yb+.03f,sd*.13f),.085f,.07f,k.cloth,s);m.tube(V(.46f,yb+.03f,sd*.13f),V(.5f,.04f,sd*.13f),.06f,.05f,k.cloth,s);}
  else{V hip(0,yb,sd*.1f),kn(.03f+.02f*H(seed+sd),.5f,sd*.115f),an(-.02f,.07f,sd*.12f);m.tube(hip,kn,.088f,.066f,k.cloth,s);m.tube(kn,an,.062f,.046f,k.cloth,s);if(P.det)m.box(an+V(.06f,-.035f,0),V(.12f,.035f,.055f),k.cloth);}}
 V top(P.lean*.32f,yb+.52f,0);
 if(P.det&&!P.seated){m.tube(V(0,yb+.05f,0),V(-.01f,yb-.32f,0),.19f,.26f,k.armor,s,false);for(int sd:{-1,1})m.tube(V(-.01f,.05f,sd*.12f),V(-.02f,.38f,sd*.12f),.075f,.07f,k.helm,s,false);}
 m.tube(V(0,yb-.05f,0),top,.17f,.2f,k.armor,s);
 m.blob(top+V(0,-.02f,0),V(.13f,.09f,.235f),k.armor,seed,0,bn,bv);
 V hd=top+V(P.lean*.08f+.01f,.2f,0);
 m.blob(hd,V(.095f,.115f,.09f),k.skin,seed,0,bn,bv);
 if(k.helmet){m.blob(hd+V(-.01f,.045f,0),V(.112f,.088f,.107f),k.helm,seed,0,bn,bv);if(P.det)m.tube(hd+V(-.01f,.12f,0),hd+V(-.01f,.27f,0),.022f,0,k.metal,4,false);}
 else{m.blob(hd+V(-.028f,.032f,0),V(.104f,.102f,.099f),k.helm,seed,0,bn,bv);if(H(seed+77)<.4f)m.blob(hd+V(-.075f,-.09f,0),V(.06f,.15f,.105f),k.helm,seed,0,bn,bv);}
 V hR(0),hL(0),SR(0);
 for(int sd:{-1,1}){float a=sd<0?P.up:(P.upL>=0?P.upL:(P.shield?.3f:P.up*.85f));V S=top+V(-.01f,-.03f,sd*.215f);float ph=mix(.14f,2.8f,a);
  V hand=S+V(sin(ph)*.6f,-cos(ph)*.6f,sd*(.05f+.06f*a));V el=(S+hand)*.5f+V(-.08f*(1-a)+.05f*a,0,sd*.08f);
  m.tube(S,el,.062f,.052f,k.cloth,s);m.tube(el,hand,.05f,.04f,k.skin,s);if(sd<0){hR=hand;SR=S;}else hL=hand;}
 if(P.weapon==1&&!P.flag){V d=P.up>.5f?unit(unit(hR-SR)+V(0,.5f,0)):unit(V(.06f,1,0));V a=hR-d*(P.up>.5f?.5f:1.0f),b=hR+d*(P.up>.5f?2.1f:1.95f);
  m.tube(a,b,.024f,.022f,k.shaft,s>4?6:4,false);m.tube(b,b+d*.32f,.045f,0,k.metal,4,false);}
 if(P.weapon==2){V d=P.up>.5f?unit(unit(hR-SR)*.6f+V(0,1,0)):unit(V(.25f,-1,0));m.box(hR+d*.06f,V(.03f,.03f,.11f),k.metal);m.tube(hR+d*.08f,hR+d*1.05f,.03f,.012f,k.metal,6);}
 if(P.shield)m.blob(hL+V(.1f,-.05f,.02f),V(.045f,.36f,.36f),k.helm,seed+3,0,P.det?12:6,P.det?6:3);
 if(P.flag){V p0(.12f,0,-.3f),p1(.12f,P.fh,-.3f);m.tube(p0,p1,.03f*P.fs,.025f*P.fs,k.shaft,4,false);int nx=P.det?7:5,ny=P.det?5:3;float wl=1.45f*P.fs,hh=.95f*P.fs;
  auto fp=[&](int i,int j){float u=i/float(nx),v=j/float(ny);return V(.12f-.18f*u+.06f*sin(u*5+seed),P.fh-.05f-hh*v-.08f*u*u*P.fs,-.3f-wl*u*P.wind)+V(.16f*P.fs*sin(u*6.f+seed*1.3f+v),0,0);};
  for(int j=0;j<ny;j++)for(int i=0;i<nx;i++)m.quad(fp(i,j),fp(i+1,j),fp(i+1,j+1),fp(i,j+1),k.flag);}
 if(P.cape){int nx=8,ny=11;auto cp=[&](int i,int j){float u=i/float(nx)-.5f,v=j/float(ny);float w=P.wind;
   return V(-.13f-.30f*v-.25f*v*v+.05f*sin(v*7+u*3),top.y-.02f-1.30f*v+.18f*v*v*w,u*(.46f+.25f*v)-w*(.55f*v*v+.10f*v)+.07f*sin(v*5.f+u*4.f));};
  for(int j=0;j<ny;j++)for(int i=0;i<nx;i++)m.quad(cp(i,j),cp(i+1,j),cp(i+1,j+1),cp(i,j+1),k.flag);}
 m.T=T0;}
