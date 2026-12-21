// Step 2B: the king, version 3 (our own original design). Built from smooth lofted body parts instead of tubes:
// tapered limbs with knees and elbows, a shaped torso under a lamellar cuirass, layered pauldrons, bare upper arms with
// armbands, vambraces, baggy draped trousers in boots, a sash, armour flaps, long hair, a curved sword in its scabbard,
// a straight sword in the right hand and a heavy embroidered cape pinned at both shoulders.
// Local frame: x forward, y up, z = his left. Feet on y = 0. up: 0 = sword lowered (B1), 1 = sword raised (B2). t = time (s).
#pragma once
#include "hero.hpp"
#include <functional>

// smooth loft along a path: centres C, half-sizes ra (along ref) and rb (across), ns segments; rf = radial modulation
inline void loft(Mesh&m,const vector<V>&C,const vector<float>&ra,const vector<float>&rb,V ref,unsigned mt,int ns,
                 std::function<float(float,float)> rf=nullptr,bool capA=true,bool capB=true){
 int n=C.size();vector<V> P;P.reserve(n*ns);
 for(int i=0;i<n;i++){V t=unit(C[min(i+1,n-1)]-C[max(i-1,0)]);V a=unit(ref-t*dot(ref,t)),b=cross(t,a);
  for(int k=0;k<ns;k++){float an=TAU*k/ns,r=rf?rf(i/float(n-1),an):1.f;P.push_back(C[i]+a*(cos(an)*ra[i]*r)+b*(sin(an)*rb[i]*r));}}
 vector<V> N(P.size(),V(0));
 for(int i=0;i<n-1;i++)for(int k=0;k<ns;k++){int a0=i*ns+k,a1=i*ns+(k+1)%ns,b0=a0+ns,b1=a1+ns;V f1=cross(P[a1]-P[a0],P[b1]-P[a0]),f2=cross(P[b1]-P[a0],P[b0]-P[a0]);
  N[a0]+=f1+f2;N[a1]+=f1;N[b1]+=f1+f2;N[b0]+=f2;}
 unsigned st=m.p.size();for(size_t i=0;i<P.size();i++)m.v(P[i],N[i]);
 for(int i=0;i<n-1;i++)for(int k=0;k<ns;k++){unsigned a0=st+i*ns+k,a1=st+i*ns+(k+1)%ns,b0=a0+ns,b1=a1+ns;m.tri(a0,a1,b1,mt);m.tri(a0,b1,b0,mt);}
 auto cap=[&](int i,bool end){V c(0);for(int k=0;k<ns;k++)c+=P[i*ns+k];c=c/float(ns);V t=unit(C[end?n-1:1]-C[end?n-2:0]);unsigned cc=m.v(c,end?t:-t);
  for(int k=0;k<ns;k++){unsigned a=st+i*ns+k,b=st+i*ns+(k+1)%ns;if(end)m.tri(cc,a,b,mt);else m.tri(cc,b,a,mt);}};
 if(capA)cap(0,false);if(capB)cap(n-1,true);}
// a limb between joints: points sampled on a quadratic through A, B (joint) and C, with radii interpolated along it
inline void limb(Mesh&m,V A,V B,V Cc,std::initializer_list<float> rr,V ref,unsigned mt,int ns,std::function<float(float,float)> rf=nullptr,float flat=1){
 vector<float> R(rr);int n=R.size();vector<V> C;vector<float> ra,rb;
 for(int i=0;i<n;i++){float s=i/float(n-1);V p=s<.5f?mix(A,B,s*2):mix(B,Cc,s*2-1);if(i>0&&i<n-1){V q=s<.5f?mix(A,B,s*2):mix(B,Cc,s*2-1);p=q;}C.push_back(p);ra.push_back(R[i]*flat);rb.push_back(R[i]);}
 // soften the bend at the joint
 for(int k=0;k<2;k++)for(int i=1;i<n-1;i++)C[i]=C[i]*.6f+(C[i-1]+C[i+1])*.2f;
 loft(m,C,ra,rb,ref,mt,ns,rf);}
// two-bone solve: joint position for a limb of lengths L1, L2 from root R to end E, bending toward dir
inline V solve2(V R,V E,float L1,float L2,V dir){V d=E-R;float L=length(d);if(L>L1+L2-1e-3f){E=R+d*((L1+L2-1e-3f)/L);d=E-R;L=length(d);}V u=d/L;
 float a=(L1*L1-L2*L2+L*L)/(2*L),h=sqrt(max(0.f,L1*L1-a*a));V w=unit(dir-u*dot(dir,u));return R+u*a+w*h;}

struct KingMats3{unsigned skin,hair,hair2,bronze,gold,lamel,leather,dleather,trousers,sash,cape,steel,scab;};
inline KingMats3 kingMats(Mesh&m){return {m.mat(col(0x8a5636),SKIN),m.mat(col(0x1a110b),HAIR),m.mat(col(0x3a2416),HAIR),m.mat(col(0xa6743c),METAL),m.mat(col(0xd2a24a),METAL),
  m.mat(col(0x9a6a36),LAMEL),m.mat(col(0x5a3520)),m.mat(col(0x2c1b10)),m.mat(col(0x8a5230),CLOTH),m.mat(col(0x6a1e14),CLOTH),m.mat(col(0x7a3c18),CAPE),
  m.mat(col(0xd6d2c8),STEEL),m.mat(col(0x3a2416))};}

inline void king3(Mesh&m,V at,float yaw,float up,float t,const KingMats3&k,int det=2){
 Xf T0=m.T;m.T=Xf(at,yaw,0,0,1.f);unsigned g0=m.grp;m.grp=1;int S=det>1?28:14;float u=up;   // up arrives already eased (may dip slightly below 0 and overshoot 1)
 const V F(1,0,0),U(0,1,0),L(0,0,1);
 // ---- legs: baggy draped trousers into boots ----
 V hipL(.0f,.93f,.098f),hipR(-.01f,.93f,-.098f),ftL(.17f,0,.2f),ftR(-.15f,0,-.16f);
 for(int s=0;s<2;s++){V hp=s?hipR:hipL,ft=s?ftR:ftL;V an=ft+V(-.05f,.085f,0);V kn=solve2(hp,an,.45f,.43f,F+V(0,0,s?-.15f:.2f));
  auto folds=[&](float q,float a){return 1+.07f*sin(a*5+q*9+s*2)*ss(.05f,.4f,q)+.05f*sin(a*9-q*15);};
  limb(m,hp+V(0,.04f,0),kn,an+V(0,.22f,0),{.125f,.13f,.125f,.115f,.105f,.1f,.098f,.1f,.096f},F,k.trousers,S,folds);
  // boot: shaft from mid-calf to ankle, foot with sole and toe
  V b0=mix(kn,an,.48f),b1=an;limb(m,b0,mix(b0,b1,.5f),b1,{.072f,.068f,.062f,.056f,.054f},F,k.leather,S,[&](float q,float a){return 1+.04f*ss(.0f,.15f,1-q)*sin(a*2);});
  m.tube(b0+V(0,.01f,0),b0+V(0,-.025f,0),.076f,.074f,k.dleather,S,false);
  {vector<V> C;vector<float> ra,rb;for(int i=0;i<=8;i++){float q=i/8.f;C.push_back(ft+V(-.08f+.27f*q,.045f*(1-q*q*.6f)+.01f,0));ra.push_back(.045f*(1-.45f*q*q)+.012f);rb.push_back(.048f*(1-.3f*q)+.004f);}
   loft(m,C,ra,rb,U,k.leather,S);m.box(ft+V(.05f,.006f,0),V(.15f,.006f,.05f),k.dleather);}
  m.tube(an+V(0,.06f,0),an+V(0,.04f,0),.06f,.06f,k.gold,S,false);}
 // ---- pelvis, sash, armour flaps ----
 {vector<V> C;vector<float> ra,rb;float ys[]={.82f,.88f,.95f,1.02f,1.07f},dp[]={.13f,.135f,.13f,.118f,.112f},wd[]={.175f,.18f,.172f,.158f,.152f};
  for(int i=0;i<5;i++){C.push_back(V(-.005f,ys[i],0));ra.push_back(dp[i]);rb.push_back(wd[i]);}loft(m,C,ra,rb,F,k.trousers,S,[&](float q,float a){return 1+.03f*sin(a*7+q*4);});}
 {vector<V> C;vector<float> ra,rb;for(int i=0;i<6;i++){float q=i/5.f;C.push_back(V(-.005f,.955f+.1f*q,0));ra.push_back(.137f-.012f*q);rb.push_back(.18f-.016f*q);}
  loft(m,C,ra,rb,F,k.sash,S,[&](float q,float a){return 1+.035f*sin(a*3+q*20);});}
 m.tube(V(-.005f,1.045f,0),V(-.005f,1.06f,0),.124f*1.03f,.124f*1.03f,k.gold,S,false);
 for(int i=0;i<18;i++){float a=TAU*(i+.5f)/18;V d(cos(a)*.14f,0,sin(a)*.185f),tg=unit(V(-sin(a)*.14f,0,cos(a)*.185f));V nn=unit(V(d.x/.14f,0,d.z/.185f));
  float len=(abs(sin(a))>.6f?.27f:.2f)+.02f*H(i+500);V t0=V(-.005f,.97f,0)+d*1.04f,t1=t0+nn*(.03f+.012f)+V(0,-len,0);
  auto fl=[&](float uu,float vv){return mix(t0,t1,vv)+tg*((uu-.5f)*.07f)+nn*(.006f*vv*vv);};m.sheet(2,4,fl,i%3==2?k.dleather:k.lamel);
  m.blob(mix(t0,t1,.92f)+nn*.008f,V(.008f),k.gold,600+i,0,5,3);}
 size_t iT0=m.p.size();
 // ---- torso: lamellar cuirass over a shaped chest and back ----
 {float ys[]={1.0f,1.07f,1.14f,1.21f,1.28f,1.35f,1.41f,1.46f,1.5f},dp[]={.118f,.112f,.114f,.122f,.132f,.138f,.134f,.122f,.09f},wd[]={.158f,.152f,.155f,.166f,.18f,.19f,.195f,.19f,.15f};
  vector<V> C;vector<float> ra,rb;for(int i=0;i<9;i++){C.push_back(V(-.02f-.012f*sin(i*.35f),ys[i],0));ra.push_back(dp[i]);rb.push_back(wd[i]);}
  loft(m,C,ra,rb,F,k.lamel,S+4);}
 m.tube(V(-.03f,1.33f,0),V(-.03f,1.345f,0),.142f,.142f,k.gold,S,false);   // a gold band across the cuirass
 for(int i=0;i<2;i++)m.tube(V(-.02f,1.003f+i*.47f,0),V(-.02f,1.013f+i*.47f,0),.16f-.02f*i,.16f-.02f*i,k.gold,S,false);
 // neck and head (turned a little toward the enemy on his left)
 limb(m,V(-.02f,1.46f,0),V(-.01f,1.53f,.005f),V(.0f,1.6f,.01f),{.072f,.064f,.058f,.056f,.056f},F,k.skin,S);
 V hd(.0f,1.685f,.012f);float hy=.45f;Xf TH=m.T;
 m.blob(hd,V(.098f,.118f,.088f),k.skin,11,0,S,S/2);
 m.blob(hd+V(.045f*cos(hy),-.085f,.045f*sin(hy)),V(.06f,.05f,.06f),k.hair,12,.12f,12,8);   // beard along the jaw
 // hair: a crown cap and long waving locks to the shoulders
 m.blob(hd+V(-.014f,.028f,0),V(.1f,.104f,.094f),k.hair,13,.03f,S,S/2);
 for(int i=0;i<170;i++){float a=mix(-2.45f,2.45f,H(i+700))+PI,el=mix(.0f,.9f,H(i+703)),r=.098f;V dir=V(cos(a)*cos(el),sin(el),sin(a)*cos(el));if(dir.x>.35f)continue;
  V s0=hd+V(-.014f,.028f,0)+V(dir.x*r,dir.y*.104f,dir.z*.094f);float len=mix(.16f,.34f,H(i+702))*(1-.35f*sin(el));
  vector<V> C;vector<float> ra,rb;for(int j=0;j<=9;j++){float q=j/9.f;V o=V(dir.x*(.01f+.05f*q)-.035f*q*q,-len*q*(.4f+.6f*(1-sin(el)))-(1-q)*0,dir.z*(.012f+.045f*q))+V(0,-.02f*q,0);
   o+=V(.01f*sin(q*11+i),0,.012f*sin(q*10+i*1.7f+t*1.3f))*q;C.push_back(s0+o);ra.push_back(.008f*(1-.6f*q)+.003f);rb.push_back(.016f*(1-.55f*q)+.004f);}
  loft(m,C,ra,rb,F,(i%4==0)?k.hair2:k.hair,6);}
 // ---- shoulders: layered bronze pauldrons with gold rims ----
 V shL(-.03f,1.44f,.205f),shR(-.03f,1.44f,-.205f);
 for(int s=0;s<2;s++){float sd=s?-1.f:1.f;V sh=s?shR:shL;V ax=unit(V(-.05f,1,sd*.85f)+V(0,s?u*.5f:0,s?u*.3f:0)),e1=unit(cross(ax,F)),e2=cross(e1,ax);
  auto cap=[&](float R,float b0,float b1,unsigned mt){m.sheet(20,6,[&](float uu,float vv){float a=TAU*uu,b=mix(b0,b1,vv);return sh+V(0,-.025f,sd*.01f)+(ax*cos(b)+(e1*cos(a)+e2*sin(a))*sin(b))*R;},mt);};
  cap(.13f,0,1.32f,k.bronze);cap(.133f,1.27f,1.36f,k.gold);
  // two lamellar bands below the cap, flaring down the upper arm
  V ea=s?unit(mix(V(.03f,-.29f,-.06f),V(.05f,.24f,-.17f),u)):unit(V(.02f,-.29f,.075f));
  for(int l=0;l<2;l++){V c0=sh+ea*(.07f+.055f*l);m.tube(c0,c0+ea*.06f,.088f-.006f*l,.094f-.006f*l,k.lamel,S,false);m.tube(c0+ea*.055f,c0+ea*.062f,.095f-.006f*l,.095f-.006f*l,k.gold,S,false);}
  m.blob(sh+V(.08f,.05f,-sd*.06f),V(.026f,.026f,.012f),k.gold,40+s,0,10,6);}   // cape clasps
 // ---- arms ----
 // left arm: hanging, hand on the hilt of the sheathed sword
 V eL=shL+V(.02f,-.29f,.075f),wL=V(.11f,1.0f,.25f);
 limb(m,shL+V(0,-.02f,0),eL,eL,{.068f,.066f,.062f,.056f,.05f},F,k.skin,S);
 limb(m,eL,mix(eL,wL,.5f),wL,{.05f,.052f,.048f,.042f,.036f},F,k.bronze,S);
 m.tube(mix(eL,wL,.12f),mix(eL,wL,.18f),.056f,.056f,k.gold,S,false);m.tube(mix(eL,wL,.88f),mix(eL,wL,.94f),.044f,.044f,k.gold,S,false);
 m.tube(mix(shL,eL,.42f)+V(0,0,.008f),mix(shL,eL,.5f)+V(0,0,.008f),.071f,.07f,k.gold,S,false);
 m.blob(wL+V(.04f,-.02f,0),V(.05f,.055f,.035f),k.skin,20,0,12,8);
 // right arm: from hanging with the sword down (up = 0) to raised high (up = 1)
 // three key poses (down, out to the side at shoulder height, overhead) joined by quadratic curves through the middle key
 auto bez=[&](V A,V M,V B){V C=M*2-(A+B)*.5f;return A*sq(1-u)+C*(2*u*(1-u))+B*(u*u);};
 V shRe=shR+V(-.012f,.045f,0)*u;
 V eR0=shR+V(.03f,-.29f,-.06f),hR0=V(.12f,.99f,-.27f),eRm=shR+V(.1f,-.04f,-.27f),hRm=eRm+V(.09f,.2f,.0f),eR1=shR+V(.07f,.13f,-.22f),hR1=eR1+V(-.02f,.18f,.1f);
 V eR=bez(eR0,eRm,eR1),hR=bez(hR0,hRm,hR1);eR=shRe+unit(eR-shRe)*.3f;hR=eR+unit(hR-eR)*.28f;
 limb(m,shRe+V(0,-.02f,0),mix(shRe,eR,.5f),eR,{.072f,.074f,.068f,.06f,.054f},F,k.skin,S);
 m.tube(mix(shRe,eR,.45f),mix(shRe,eR,.53f),.071f,.069f,k.gold,S,false);
 limb(m,eR,mix(eR,hR,.5f),hR,{.054f,.055f,.05f,.043f,.037f},F,k.bronze,S);
 m.tube(mix(eR,hR,.12f),mix(eR,hR,.18f),.058f,.058f,k.gold,S,false);m.tube(mix(eR,hR,.88f),mix(eR,hR,.94f),.045f,.045f,k.gold,S,false);
 // sword in the right hand: down along the leg (B1) or raised, tilted toward his left (B2)
 V sdir=unit(bez(V(.22f,-1,-.12f),unit(V(.15f,.45f,-.88f)),V(.16f,1,.78f)));V side=unit(L-sdir*dot(L,sdir));V gr=hR+sdir*.0f;
 m.blob(hR,V(.05f,.052f,.048f),k.skin,21,0,12,8);
 m.tube(gr-sdir*.06f,gr+sdir*.07f,.017f,.017f,k.dleather,10);m.blob(gr-sdir*.085f,V(.028f),k.gold,22,0,10,6);
 {V gc=gr+sdir*.085f;for(int s=-1;s<=1;s+=2){vector<V> C;vector<float> r;for(int i=0;i<=6;i++){float q=i/6.f;C.push_back(gc+side*(s*.11f*q)+sdir*(.03f*q*q-.0f));r.push_back(.014f*(1-.3f*q));}loft(m,C,r,r,sdir,k.gold,8);
   m.blob(gc+side*(s*.115f)+sdir*.03f,V(.016f),k.gold,23+s,0,8,5);}
  m.blob(gc,V(.03f,.022f,.03f),k.gold,25,0,10,6);m.blade(gc+sdir*.02f,sdir,side,.76f,.036f,.0075f,k.steel,12);}
 size_t iS0=m.p.size();
 // curved sword in its scabbard at the left hip
 {V a0(.06f,1.0f,.19f);vector<V> C;vector<float> ra,rb;for(int i=0;i<=10;i++){float q=i/10.f;C.push_back(a0+V(-.33f*q-.06f*q*q,-.62f*q+.1f*q*q,.05f*q));ra.push_back(.018f);rb.push_back(.04f*(1-.3f*q));}
  loft(m,C,ra,rb,L,k.scab,12);for(int i:{0,4,9})m.tube(C[i]-unit(C[i+1]-C[i])*.012f,C[i]+unit(C[i+1]-C[i])*.012f,.045f,.045f,k.gold,10,false);
  V hd2=a0+V(.07f,.09f,0);m.tube(a0,hd2,.016f,.016f,k.dleather,8);m.blob(hd2+V(.02f,.03f,0),V(.03f,.025f,.022f),k.gold,26,0,10,6);m.tube(a0-V(0,.01f,.05f),a0+V(0,-.01f,.05f),.012f,.012f,k.gold,8);}
 size_t iS1=m.p.size();
 // ---- cape: pinned at both shoulders, heavy folds, blowing to his right (image right) ----
 auto CP=[&](float uu,float vv)->V{float z0=mix(.2f,-.2f,uu);float w=1.f;
  float fold=(.02f+.09f*vv)*sin(uu*TAU*2.6f+1.1f+t*.9f*vv+vv*1.5f)+.025f*vv*sin(uu*TAU*5.3f-t*1.7f);
  V top(-.1f-.06f*sin(PI*uu),1.47f-.03f*sq(2*uu-1),z0*1.02f);
  float blow=w*(.55f*pow(vv,1.6f)+.04f*vv*sin(t*1.6f+uu*3))+.22f*vv*(1-uu)*(1-uu);
  return top+V(-.12f*vv-.12f*vv*vv+fold-.05f*vv*sin(t*1.3f+uu*4+vv*2),-1.12f*vv+.16f*vv*vv*w+.05f*vv*vv*sin(t*2.1f+uu*5),z0*.42f*vv-blow*(.6f+.6f*uu)+.03f*vv*sin(t*1.7f+vv*4));};
 m.sheetUV(36,44,CP,k.cape);
 // upper body follows the raise: a slight twist, lean back and lift of the right side, plus breathing; pivot at the waist
 {V P=m.T(V(-.01f,1.f,0));float tw=-.09f*u,lb=.05f*u,sb=.06f*u,br=.006f*sin(TAU*t/3.4f);
  auto rot=[&](V l){V a(l.x*cos(tw)+l.z*sin(tw),l.y,-l.x*sin(tw)+l.z*cos(tw));V b(a.x*cos(lb)-a.y*sin(lb),a.x*sin(lb)+a.y*cos(lb),a.z);return V(b.x,b.y*cos(sb)-b.z*sin(sb),b.y*sin(sb)+b.z*cos(sb));};
  auto apply=[&](size_t i0,size_t i1){for(size_t i=i0;i<i1;i++){V d=m.p[i]-P;V l(dot(d,m.T.x),dot(d,m.T.y),dot(d,m.T.z));V r=rot(l);m.p[i]=P+m.T.x*r.x+m.T.y*(r.y+br)+m.T.z*r.z;
    if(norm2(m.n[i])>0){V nn=m.n[i];V ln(dot(nn,m.T.x),dot(nn,m.T.y),dot(nn,m.T.z));V rn2=rot(ln);m.n[i]=m.T.x*rn2.x+m.T.y*rn2.y+m.T.z*rn2.z;}}};
  apply(iT0,iS0);apply(iS1,m.p.size());}
 m.T=T0;m.grp=g0;}
