// WHY? Filmmaking Lab · Clip B · "The engine hall"
// Built on the C++ 3D Styles engine of #229 "Rolling copper" (stage.hpp rasteriser, shadow map,
// screen-space AO, atelier.hpp primitives, mill.hpp foundry() metal shader, finish() bloom + depth of field).
// Original work Copyright (c) 2026 petergpt and contributors, MIT licence (see LICENSE).
// WHY? changes: new subject — a mill steam engine with a spoked flywheel, exact slider-crank kinematics
// (crank, connecting rod, crosshead, piston rod), meshing spur gears with a true 48:16 ratio, bearing
// pedestals, bolts and pipework; new hall environment for metal reflections; tracking camera; 9:16.
// Usage: ./engine W H FIRST COUNT > rgb24 frames (24 fps; 192 frames = 8 s)
#include "mill.hpp"
const V green=rgb(0x2c4a3c),oil=rgb(0x15120f),wallc=rgb(0x3b3a36);
constexpr float CX=150,CY=110,RC=46,ROD=210,OMEGA=tau*.42f;   // crank centre, crank radius, rod, rad/s
struct Hall{
 // Tall factory windows on the back wall and roof lights: what polished metal reflects.
 static V env(V p,V r,float rough){
  V c=V(18,16,15)+V(26,22,18)*S(-.3f,.2f,r.y);
  if(r.z<-.05f){
   float k=(-430-p.z)/r.z;V h=p+r*k;
   float pane=S(.06f-rough,.1f+rough,teeth(h.x/38))*S(.05f-rough,.09f+rough,teeth(h.y/52));
   float bay=S(.18f,.24f,teeth(h.x/210+.5f))*S(-40,10,h.y)*S(520,440,h.y);
   c+=V(120,140,156)*pane*bay*S(-.2f,.2f,-r.z);
   c+=V(255,196,120)*.5f*g(h.y,330,40)*S(.3f,.1f,teeth(h.x/420));
  }
  if(r.y>.05f){
   float k=(520-p.y)/r.y;V h=p+r*k;
   c+=V(120,140,160)*S(.32f,.4f,teeth(h.z/260))*S(.7f,.2f,r.y)*.6f;
  }
  c+=V(255,170,90)*.9f*spec(dot(r,unit(V(-.55f,.35f,.76f))),70);   // warm work lamp
  return c;
 }
};
struct Engine{
 Studio&s;float t,th;
 Engine(Studio&s,float t):s(s),t(t),th(OMEGA*t+.6f){}
 V crankPin()const{return V(CX-RC*cs(th),CY+RC*sn(th),62);}
 float crossX()const{V c=crankPin();return c.x-sqrt(sq(ROD)-sq(c.y-CY));}
 // Spur gear about axis Z at centre p. Trapezoidal teeth, extruded, with a raised hub ring.
 void gear(V p,float R,int N,float thick,float phase,V c,Material m,float hubR){
  float add=R*1.15f/N*2.f;
  auto rad=[&](float a){
   float x=frac(a*N/tau+phase);
   float tooth=S(.02f,.16f,x)*S(.6f,.46f,x);
   return R-add*.55f+add*1.1f*tooth;
  };
  int K=N*14;
  s.grid(K,2,m,[&](float u,float v){float a=tau*u;return Point(p+xy(a)*rad(a)+Z*mix(-thick*.5f,thick*.5f,v),c,R*a,v*thick);},true);
  for(float side:{-1.f,1.f})
   s.grid(K,4,m,[&](float u,float v){float a=tau*u;float rootR=R-add*.6f;float r=v<.99f?mix(hubR,rootR,v*1.5f>1?1:v*1.5f):rad(a)-.01f;
    float dish=side*(thick*.5f-thick*.18f*S(.2f,.35f,v)*S(.6f,.5f,v));
    return Point(p+xy(a)*r+Z*dish,c,r*cs(a),r*sn(a));},true);
  s.cylinder(p-Z*(thick*.9f),p+Z*(thick*.9f),hubR,hubR,c,m,28);
 }
 void flywheel(){
  V p(CX,CY,-6);float R=148,r0=128,w=34;
  for(float rr:{R,r0})
   s.grid(120,2,rr==R?STEEL:IRON,[&](float u,float v){float a=tau*u+th;return Point(p+xy(a)*rr+Z*mix(-w*.5f,w*.5f,v),rr==R?silver*.95f:soot,rr*a*.08f,v*w*.08f);},true);
  for(float side:{-1.f,1.f})
   s.grid(120,1,IRON,[&](float u,float v){float a=tau*u+th;return Point(p+xy(a)*mix(r0,R,v)+Z*(side*w*.5f),soot,a*3,v*2);},true);
  for(int i=0;i<6;i++){
   float a=th+tau*i/6;
   s.tube(12,10,IRON,soot,[&](float u){return p+xy(a+.05f*sn(u*pi))*mix(26.f,r0+4,u);},[&](float u){return mix(11.f,7.f,u)*(1+.3f*S(.85f,1.f,u));});
  }
  s.cylinder(p-Z*24,p+Z*24,30,30,soot,IRON,28);
  for(int i=0;i<8;i++){V b=p+xy(th+tau*i/8+.2f)*21+Z*24;bolt(s,b,Z,3.2f);}
 }
 void crank(){
  V c=V(CX,CY,44),pin=crankPin();
  // Crank web: a lozenge plate swept from shaft to pin.
  V d=unit(pin-c);V n=cross(Z,d);
  s.grid(16,1,IRON,[&](float u,float v){float a=tau*u;V q=mix(c,pin,.5f+.5f*cs(a)*1.1f)+n*(sn(a)*mix(30.f,20.f,.5f+.5f*cs(a)));return Point(q+Z*mix(-7.f,7.f,v),soot,u*100,v);},true);
  for(float zz:{-7.f,7.f})s.grid(16,1,IRON,[&](float u,float v){float a=tau*u;V q=mix(c,pin,.5f+.5f*cs(a)*1.1f)+n*(sn(a)*mix(30.f,20.f,.5f+.5f*cs(a)));return Point(mix(mix(c,pin,.5f),q,v)+Z*zz,soot,u,v);},true);
  s.cylinder(pin+Z*4,pin+Z*26,9,9,silver,CHROME,20);
  // Connecting rod: tapered, polished, big end around the pin, small end at the crosshead.
  V xh(crossX(),CY,62);
  V a=pin+Z*18,b=xh+Z*0;
  s.tube(20,14,STEEL,steel,[&](float u){return mix(a,b,u);},[&](float u){return mix(11.f,8.f,u);},Z);
  s.cylinder(a-Z*8,a+Z*8,19,19,brass,GOLD,24);
  s.cylinder(b-Z*10,b+Z*10,13,13,brass,GOLD,20);
  // Crosshead block between two polished guide bars, and the piston rod into the cylinder.
  s.box(xh,{40,30,34},silver,CHROME);
  for(float yy:{13.f,-13.f})s.box(xh+Y*yy,{44,5,36},brass,GOLD);
  for(float yy:{CY+24.f,CY-24.f}){s.box({-20,yy,62},{250,8,26},silver,CHROME);s.box({-20,yy+(yy>CY?7.f:-7.f),62},{250,6,30},soot,IRON);}
  s.cylinder(xh-X*20,V(-150,CY,62),6.5f,6.5f,silver,CHROME,18);
  // Steam cylinder: lagged green body, brass bands, polished end cover with a ring of bolts.
  V c0(-310,CY,62),c1(-150,CY,62);
  s.cylinder(c0,c1,52,52,green,LACQUER,40);
  for(float k:{.12f,.5f,.88f})s.cylinder(mix(c0,c1,k)-X*4,mix(c0,c1,k)+X*4,54,54,brass,GOLD,40,false);
  s.cylinder(c1,c1+X*10,58,56,silver,CHROME,40);
  for(int i=0;i<12;i++){V b=c1+X*10+(Y*cs(tau*i/12)+Z*sn(tau*i/12))*48;bolt(s,b,X,3.5f);}
  s.cylinder(c1+X*10,c1+X*22,16,12,steel,STEEL,24);
  pipe(s,V(-260,CY+52,62),V(-260,CY+120,62),V(-200,CY+170,62),V(-200,CY+260,62),9,steel);
 }
 void shaftAndGears(){
  V p(CX,CY,0);
  s.cylinder(p-Z*150,p+Z*70,10,10,silver,CHROME,24);
  for(float zz:{-118.f,24.f+30.f}){
   s.box({CX,CY-58,zz},{70,96,34},soot,IRON);
   s.cylinder(V(CX,CY,zz-18),V(CX,CY,zz+18),20,20,brass,GOLD,28);
   for(float xx:{-24.f,24.f})bolt(s,V(CX+xx,CY+12,zz+17),Z,3.f);
  }
  // 48-tooth wheel on the main shaft drives a 16-tooth pinion: pinion turns three times as fast.
  float R1=96,R2=32;int N1=48,N2=16;
  V g1(CX,CY,-86),g2(CX-(R1+R2)*cs(.55f),CY-(R1+R2)*sn(.55f),-86);
  float a1=th,a2=-th*float(N1)/N2;
  {Local L(s,Frame{g1,xy(a1),xy(a1+pi/2),Z});gear(V(),R1,N1,22,0,steel*.9f,STEEL,24);}
  float meshPhase=.5f+(.55f*N2/tau)+(.55f*N1/tau);
  {Local L(s,Frame{g2,xy(a2),xy(a2+pi/2),Z});gear(V(),R2,N2,24,meshPhase,brass,GOLD,12);}
  s.cylinder(g2-Z*60,g2+Z*30,7,7,silver,CHROME,20);
  s.box({g2.x,g2.y-60,-86},{40,70,30},soot,IRON);
 }
 void room(){
  // Large planes are tessellated: the rasteriser drops any triangle with a vertex behind the lens.
  s.grid(60,60,CONCRETE,rgb(0x221f1c),1,1,[&](float u,float v){return V(mix(-3000.f,3000.f,u),-25.f,mix(-3000.f,3000.f,v));});
  s.box({-60,-5,30},{560,40,300},soot,IRON);              // engine bed
  s.box({-60,18,30},{540,6,280},slate,IRON);
  s.grid(80,12,WALL,rgb(0x1d1915),1,1,[&](float u,float v){return V(mix(-3000.f,3000.f,u),mix(-25.f,700.f,v),-640.f);});
  for(int i=-6;i<7;i++){
   float x=i*240.f;
   s.box({x,300,-560},{34,700,34},rgb(0x2a231d),IRON);           // columns
   float ly=330.f+40.f*(i&1),lz=-420.f+60.f*(i%3);
   s.egg({x+60,ly,lz},{9,9,9},V(255,190,120),BULB,12,8);   // hanging lamps
   s.stick({x+60,ly+10,lz},{x+60,700,lz},1.2f,soot,IRON,5);
  }
 }
 void supports(){
  s.box({-30,50,62},{260,70,40},soot,IRON);
  s.box({-30,84,62},{250,4,44},slate,IRON);
  s.box({-230,35,62},{150,70,90},soot,IRON);
  for(float x:{-290.f,-170.f})s.box({x,60,62},{16,90,100},soot,IRON);
  s.box({60,40,-40},{60,50,150},soot,IRON);
 }
 void build(){room();supports();flywheel();crank();shaftAndGears();}
};
int main(int argc,char**argv){
 if(argc!=5)return 2;
 int w=atoi(argv[1]),h=atoi(argv[2]),first=atoi(argv[3]),count=atoi(argv[4]);
 for(int f=first;f<first+count;f++){
  float t=f/24.f,u=S(0,8.2f,t);
  Studio s(w,h,2,f,'a');
  Engine E(s,t);
  float uu=S(0,8.f,t);
  V target=V(mix(-60.f,125.f,uu),mix(100.f,112.f,uu),mix(62.f,0.f,uu));
  float ang=mix(-.32f,.42f,uu),dist=mix(200.f,420.f,uu);
  V eye=target+V(sn(ang)*dist,mix(95.f,170.f,uu),cs(ang)*dist);
  if(getenv("DBG")){target=V(CX,CY,-86);eye=V(CX+40,CY+80,-420);}
  s.eye(eye,target,mix(1.7f,1.35f,uu));
  V key(-700,900,-900);
  V fillDir=unit(V(.35f,.55f,.76f));
  s.shadows(2048,key,{40,80,0},.55f);
  E.build();
  s.develop([&](Surface q,int x,int y){
   V p=q.p,n=q.n,v=q.view,r=refl(-v,n),l=unit(key-p);
   float vis=s.visibility(p,.9f);
   float ao=1-.5f*s.ao(x,y,6);
   if(q.mat==BULB)return V(255,196,130)*(1.3f+.4f*dot(n,v));
   V c;
   if(q.mat==WALL){float brick=S(.04f,.1f,teeth(p.y/9.f))*S(.03f,.07f,teeth(p.x/22.f+.5f*floorf(p.y/9.f)));c=rgb(0x3a2e24)*(.5f+.5f*brick)*(.35f+.9f*vis*pos(dot(n,l)))*(.8f+.3f*value(p.x*.05f,p.y*.05f));}
   else {
   c=foundry(q,l,vis,ao,V(.36f,.42f,.5f),V(1.15f,.95f,.72f));
   float wear=value(q.u*.05f,q.v*.07f),fine=value(q.u*.9f,q.v*.9f);
   if(q.mat==CHROME||q.mat==STEEL||q.mat==GOLD){
    float rough=q.mat==CHROME?.008f:q.mat==STEEL?.04f:.025f;
    float lathe=sn(sqrt(q.u*q.u+q.v*q.v)*2.4f)*.5f+.5f;          // machining rings
    V rr=unit(r+V(fine,wear,fine)*rough*1.2f);
    V e=Hall::env(p,rr,rough);
    V tint=q.mat==GOLD?V(1.f,.74f,.42f):q.mat==STEEL?V(.86f,.88f,.9f):V(.95f,.96f,.97f);
    float F=.7f+.3f*pow4(1-dot(n,v));
    V diff=q.c*(.10f+.32f*pos(dot(n,l))*vis)*.6f;
    c=(diff+e*tint*F*(.93f+.07f*lathe)*(.92f+.08f*wear))*ao;
    c+=V(255,232,196)*spec(dot(n,unit(v+l)),q.mat==CHROME?380.f:120.f)*vis*(q.mat==CHROME?1.2f:.7f);
    c=mix(c,c*V(.55f,.5f,.45f),S(.3f,.9f,wear)*(q.mat==STEEL?.35f:.15f));   // oil film
   }
   if(q.mat==IRON){
    V paint=rgb(0x1c2a24)*(.85f+.25f*wear);
    float edge=pow4(1-dot(n,v));
    c=paint*(V(.22f,.23f,.25f)+V(2.1f,1.7f,1.25f)*pos(dot(n,l))*vis+V(.75f,.62f,.5f)*pos(dot(n,fillDir)))*ao;
    c+=Hall::env(p,unit(r+V(wear,fine,wear)*.25f),.4f)*(.05f+.14f*edge)*ao;
    c+=V(255,225,180)*spec(dot(n,unit(v+l)),60.f)*vis*.35f;
   }
   if(q.mat==CONCRETE){c=rgb(0x2b2622)*(.85f+.15f*wave(p.x*.05f,p.z*.05f))*(V(.2f,.2f,.22f)+V(1.2f,1.f,.8f)*pos(dot(n,l))*vis)*ao;c=mix(c,oil*1.f,S(.2f,.6f,wave(p.x*.004f,p.z*.006f))*.5f*S(400,100,len(V(p.x,0,p.z))));
    c+=V(40,34,28)*spec(dot(n,unit(v+l)),30.f)*vis;}
   }
   float d=len(p-eye);
   c=mix(c,V(30,28,26),.5f*S(500,1600,d));
   // Light shafts from the windows through the dusty hall.
   V dir=p-eye;float L=len(dir);V e1=dir/L;float acc=0;
   float jitter=noise(x,y,f)*1.f;
   for(int k=0;k<10;k++){
    float tt=(k+jitter)/10.f*min(L,1400.f);V qq=eye+e1*tt;
    if(qq.y<-25||qq.y>690)continue;
    float win=S(.3f,.6f,teeth(qq.x/210.f+qq.z*.0004f+.5f));
    acc+=s.visibility(qq,.9f)*(.55f+.45f*win);
   }
   acc*=min(L,1400.f)/10.f;
   float phase=.5f+2.5f*sq(pos(dot(e1,unit(key-p))));
   return c+V(.26f,.21f,.15f)*acc*.16f*phase;
  });
  s.finish(.26f,.3f,1.4f,len(eye-target),mix(11.f,6.f,u),V(1.45f,1.4f,1.32f));
  s.emit();
 }
}
