// Step 2B armies (our own designs).
// Friendly soldier v3: lamellar or quilted torso, bare or sleeved arms, domed spiked helmet with a mail drape or a turban,
// round bronze shield with four bosses (on the left arm or slung on the back), spear or sword. Detail: 2 near, 1 mid, 0 far.
// Enemy soldier: blackened iron, crimson crest or turban, dark shield, spear. Rider on a horse for the cavalry.
#pragma once
#include "king3.hpp"
struct FMat{unsigned skin,bronze,gold,lamel,tunic,tunic2,leather,shaft,steel,turban,mail,shield;};
struct SP{int helm=0,weapon=1,det=1,shieldPos=0;float raise=0,tilt=0,t=0,K=1;};   // helm 0 domed, 1 turban, 2 conical; shieldPos 0 arm, 1 back, 2 none
inline void soldier3(Mesh&m,V at,float yaw,const FMat&k,const SP&P,int seed){
 Xf T0=m.T;m.T=Xf(at,yaw,0,0,P.K);const V F(1,0,0),U(0,1,0),L(0,0,1);int S=P.det>1?14:P.det?8:5;float r=ss(0.f,1.f,P.raise);
 unsigned tun=H(seed+1)<.5f?k.tunic:k.tunic2;
 // legs
 if(P.det>0)for(int s=0;s<2;s++){float sd=s?-1.f:1.f;V hp(0,.9f,sd*.09f),ft(.05f*sd+.06f*H(seed+3+s),0,sd*.13f);V kn=mix(hp,ft,.5f)+V(.04f,0,0);
  m.tube(hp,kn,.085f,.065f,tun,S,false);m.tube(kn,ft+V(0,.08f,0),.062f,.05f,k.leather,S);}
 else m.tube(V(0,.05f,0),V(0,.95f,0),.13f,.16f,tun,S,false);
 // torso
 bool lam=H(seed+5)<.6f;
 if(P.det>1){float ys[]={.86f,.95f,1.06f,1.17f,1.28f,1.38f,1.45f},dp[]={.12f,.12f,.11f,.118f,.128f,.12f,.085f},wd[]={.16f,.162f,.152f,.168f,.185f,.18f,.12f};
  vector<V> C;vector<float> ra,rb;for(int i=0;i<7;i++){C.push_back(V(-.01f,ys[i],0));ra.push_back(dp[i]);rb.push_back(wd[i]);}loft(m,C,ra,rb,F,lam?k.lamel:tun,S);
  if(!lam)m.tube(V(-.01f,.97f,0),V(-.01f,1.02f,0),.122f,.122f,k.leather,S,false);
  m.tube(V(-.01f,.86f,0),V(-.01f,.6f,0),.16f,.2f,tun,S,false);}   // tunic skirt
 else{m.tube(V(0,.7f,0),V(-.01f,1.42f,0),.17f,.15f,lam?k.lamel:tun,S,false);m.blob(V(-.01f,1.38f,0),V(.12f,.08f,.2f),lam?k.lamel:tun,seed,0,S,4);}
 // head and headgear
 V hd(.01f,1.6f,0);m.blob(hd,V(.09f,.11f,.085f),k.skin,seed,0,S,S/2+1);
 if(P.helm==1){m.blob(hd+V(-.01f,.045f,0),V(.112f,.082f,.108f),k.turban,seed+7,.05f,S,S/2+1);if(P.det>1)for(int i=0;i<3;i++)m.tube(hd+V(-.01f,.0f+.03f*i,0),hd+V(-.01f,.012f+.03f*i,0),.106f-.01f*i,.104f-.01f*i,k.turban,S,false);
  if(P.det>0&&H(seed+8)<.5f)m.blob(hd+V(-.1f,-.02f,0),V(.04f,.05f,.04f),k.turban,seed+9,0,8,5);}
 else{float hh=P.helm==2?.15f:.1f;m.blob(hd+V(-.008f,.04f,0),V(.105f,hh,.1f),k.bronze,seed+7,0,S,S/2+1);m.tube(hd+V(-.008f,.0f,0),hd+V(-.008f,.015f,0),.108f,.108f,k.gold,S,false);
  if(P.det>0)m.tube(hd+V(-.008f,.04f+hh*.9f,0),hd+V(-.008f,.11f+hh*.9f+.05f*(P.helm==2),0),.016f,0,k.gold,6,false);
  if(P.det>1&&P.helm==0)m.tube(hd+V(-.01f,.0f,0),hd+V(-.03f,-.12f,0),.104f,.13f,k.mail,S,false);}
 // shoulders and arms
 V sR(-.01f,1.38f,-.19f),sL(-.01f,1.38f,.19f);
 V eR=sR+unit(mix(V(.12f,-1,-.12f),V(.25f,.5f,-.35f),r))*.3f,hR=eR+unit(mix(V(.45f,-.35f,0),V(.1f,1,.0f),r))*.27f;
 V eL=sL+V(.1f,-.25f,.08f),hL=eL+V(.2f,-.02f,-.03f);
 m.tube(sR,eR,.058f,.05f,P.det>1?k.skin:tun,S);m.tube(eR,hR,.048f,.04f,k.skin,S);m.tube(sL,eL,.058f,.05f,P.det>1?k.skin:tun,S);m.tube(eL,hL,.048f,.04f,k.skin,S);
 if(P.det>1){for(V s:{sR,sL})m.blob(s+V(0,.02f,0),V(.08f,.06f,.08f),lam?k.bronze:tun,seed+11,0,S,5);m.tube(mix(eR,hR,.2f),mix(eR,hR,.75f),.054f,.046f,k.bronze,S,false);}
 // weapon
 if(P.weapon==1){float rs=0;V sd=unit(mix(V(.25f+P.tilt,1,0),V(.1f+.6f*P.tilt,1,-.1f),rs));float len=P.det?2.3f:2.2f;V a=hR-sd*(.55f+.35f*rs)+V(0,.28f*r,0),b=a+sd*len;
  m.tube(a,b,.013f,.012f,k.shaft,P.det>1?6:4,false);if(P.det)m.blade(b,sd,L,.2f,.028f,.007f,k.steel,5);else m.tube(b,b+sd*.22f,.03f,0,k.steel,3,false);}
 else{V sd=unit(mix(V(.6f,-.8f,-.1f),V(.1f,1,.2f),r));m.tube(hR-sd*.05f,hR+sd*.08f,.016f,.016f,k.leather,6);if(P.det)m.blade(hR+sd*.09f,sd,L,.72f,.026f,.006f,k.steel,6);else m.tube(hR,hR+sd*.75f,.02f,0,k.steel,3,false);}
 // shield: on the left arm, or on the back
 if(P.shieldPos<2){V c=P.shieldPos==0?hL+V(-.02f,-.05f,.06f):V(-.2f,1.18f,0);V n=P.shieldPos==0?unit(V(.2f,0,1)):V(-1,0,0);V e1=unit(cross(n,U)),e2=cross(n,e1);float R=.34f;
  m.sheet(S+4,4,[&](float uu,float vv){float a=TAU*uu,rr=R*vv;return c+(e1*cos(a)+e2*sin(a))*rr+n*(.07f*(1-vv*vv));},k.shield);
  if(P.det>0){m.tube(c-n*.01f,c-n*.005f,R*1.01f,R*1.01f,k.gold,S+4,false);for(int i=0;i<4;i++){float a=TAU*(i+.5f)/4;m.blob(c+(e1*cos(a)+e2*sin(a))*.11f+n*.055f,V(.025f),k.gold,seed+20+i,0,6,4);}
   m.blob(c+n*.07f,V(.04f),k.gold,seed+30,0,8,5);}}
 m.T=T0;}

// gold standard of the king's army (same sun emblem as the king's cape), cloth facing the camera
inline void standard3(Mesh&m,V b,float Hp,float t,int seed,unsigned pole,unsigned cloth,unsigned gold,unsigned emblem){
 m.tube(b,b+V(0,Hp,0),.035f,.03f,pole,6,false);V top=b+V(0,Hp,0);m.tube(top+V(.55f,-.25f,0),top+V(-.55f,-.25f,0),.022f,.022f,gold,6);
 {V c=top+V(0,.14f,0);m.blob(c,V(.14f,.14f,.02f),gold,seed,0,16,6);for(int i=0;i<12;i++){float a=TAU*i/12;m.tube(c+V(cos(a),sin(a),0)*.15f,c+V(cos(a),sin(a),0)*.25f,.016f,0,gold,4,false);}}
 auto f=[&](float a,float bb){float w=.3f*bb*sin(t*1.9f+seed+a*2);return top+V(mix(.52f,-.52f,a)+.04f*sin(t*1.5f+bb*4),-.27f-1.2f*bb,.07f*sin(a*7+t*2.3f+seed)*bb+w*.35f);};
 m.sheet(10,10,f,cloth);V c=f(.5f,.45f);m.blob(c+V(0,0,-.014f),V(.19f,.19f,.01f),emblem,seed+1,0,14,6);m.blob(c+V(0,0,.014f),V(.19f,.19f,.01f),emblem,seed+2,0,14,6);
 for(int i=0;i<10;i++){float a=TAU*i/10;V d(cos(a),sin(a),0);m.tube(c+d*.2f+V(0,0,-.016f),c+d*.27f+V(0,0,-.016f),.018f,0,emblem,4,false);}
 m.sheet(10,1,[&](float a,float bb){return f(a,.94f+.06f*bb);},gold);}

// a horse and rider (enemy cavalry), facing yaw; local x forward
inline void rider(Mesh&m,V at,float yaw,unsigned horse,unsigned dark,unsigned iron,unsigned crimson,unsigned shaft,int seed,float t){
 Xf T0=m.T;m.T=Xf(at,yaw,0,0,1);int S=6;
 m.blob(V(0,1.25f,0),V(.75f,.32f,.27f),horse,seed,0,S+2,5);m.tube(V(.6f,1.35f,0),V(.95f,1.75f,0),.17f,.12f,horse,S);m.blob(V(1.08f,1.72f,0),V(.24f,.11f,.1f),horse,seed+1,0,S,4);
 for(int i=0;i<4;i++){float fx=i<2?.48f:-.5f,fz=i&1?.16f:-.16f,ph=sin(t*2+i+seed)*.05f;m.tube(V(fx,1.1f,fz),V(fx+ph,.05f,fz),.07f,.045f,dark,4);}
 m.tube(V(-.72f,1.35f,0),V(-.95f,.8f,0),.06f,.03f,dark,4);
 m.tube(V(-.05f,1.5f,0),V(-.02f,2.15f,0),.16f,.14f,iron,S);m.blob(V(0,2.28f,0),V(.1f,.12f,.1f),iron,seed+2,0,S,4);m.tube(V(0,2.36f,0),V(0,2.5f,0),.03f,0,crimson,4,false);
 for(int s=-1;s<=1;s+=2)m.tube(V(0,1.55f,s*.17f),V(.15f,1.2f,s*.24f),.05f,.04f,dark,4);
 m.tube(V(.1f,1.4f,-.25f),V(.5f,3.6f,-.3f),.02f,.018f,shaft,4,false);m.tube(V(.5f,3.6f,-.3f),V(.54f,3.85f,-.31f),.035f,0,iron,3,false);
 m.T=T0;}
