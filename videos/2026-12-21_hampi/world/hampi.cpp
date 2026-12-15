// WHY? "Why is Hampi in ruins?" · the Hampi world (RECONSTRUCTION)
// Built on the C++ 3D Styles engine of #612 "Tilt-shift time-lapse photography" (lens.hpp rasteriser, shadow map,
// occlusion, Kit builders, tilted-focal-plane print). Original engine Copyright (c) 2026 petergpt and contributors,
// MIT (see LICENSE). WHY? work: a world modelled on Hampi's real layout: the 9-tier Virupaksha east gopuram at the
// west end of a ~750 m chariot street (Hampi Bazaar), two-storey pillared granite pavilions on both sides, the
// east-end pavilion, Hemakuta Hill to the south-west, Matanga Hill and the Nandi at the east end, the Tungabhadra to
// the north, granite boulder country and the city walls on the ridges. Eras are parameters of the SAME world.
// v2 (owner review Dec 14): every permanent object (terrain, rocks, hills, buildings, walls, trees) is generated
// from fixed world bounds and fixed seeds, never from the camera; the shadow map covers a fixed region per shot.
// Usage: ./hampi SHOT W H FIRST COUNT FPS [key=value ...]  > rgb24 frames
#include "town.hpp"
#include <map>
enum{ROCK=40,GEM,WATER,EARTH,GRANITE,TOWER,CLOTH2,DARK,LEAF,GLOW,SMOKE,WALL,GRASS,WOOD};
const V granite=col(0xad9a80),graniteDk=col(0x857260),plasterW=col(0xe9dcc0),ochreP=col(0xd8b27a),redBand=col(0xa8452c),
 earth=col(0xbc9a74),earthDk=col(0x9d7f60),rockC=col(0xb39a84),teakW=col(0x5a3a22),cream2=col(0xf1e6cf),
 turmeric=col(0xf0b21c),chilli=col(0xb8231a),indigo=col(0x2e3f6e),maroon=col(0x6b1f28),
 leafG=col(0x4d6e2a),marigold=col(0xff9a1a),oxW=col(0xd8d0c2),sack=col(0x9b7a52),brassC=col(0xc99a45),
 elephantC=col(0x6f6a66),gold=col(0xd8a63a);
const float STREET_END=720.f;
struct Look{V sun,key,fill,skyHor,skyZen,hazeC;float haze,night;};
struct Scene{
 int era=0;          // 0 market 1520, 1 festival, 2 news at dusk, 3 night departure, 4 dawn (stranded), 5 sack (time-lapse), 6 empty 1567
 float sack=0;
 float wallGlow=0;
 float dots=0;
 float tiger=-1;
 float crowd=1;
 float tCrowd=0;
 V cam=V(0,1000,0);
};
std::vector<V> torches;
static Look LK;
static V skyC(V d){V s=mix(LK.skyHor,LK.skyZen,ss(-.02f,.6f,d.y));return s+LK.key*.25f*powf(sat(dot(d,LK.sun)),24.f)*(1-LK.night);}
static float H(unsigned a){return randf(a*2654435761u+97);}
struct World:Kit{
 Scene sc; float t;
 void at(V c,float yaw=0){center=c;R=Axes{}.turn(Y,yaw);}
 static float len(float a,float b){return sqrt(a*a+b*b);}
 static float hillH(float x,float z){
  float h=0;
  h+=22.f*gauss(len((x+70)/70.f,(z-95)/55.f));
  h+=75.f*gauss(len((x-830)/60.f,(z+40)/50.f));
  h+=30.f*gauss(len((x-300)/220.f,(z+95)/22.f));
  h+=45.f*gauss(len((x+150)/120.f,(z+120)/30.f));
  h+=55.f*gauss(len((x-250)/380.f,(z-230)/50.f));
  h+=25.f*gauss(len((x+300)/90.f,(z-110)/80.f));
  h+=40.f*gauss(len((x-200)/480.f,(z+300)/40.f));
  h+=35.f*gauss(len((x-1000)/90.f,(z-120)/70.f));
  return h;
 }
 static float riverC(float x){return -165+14*sin(x*.012f)+6*sin(x*.031f+1);}
 static float riverD(float x,float z){return abs(z-riverC(x));}
 static float ground(float x,float z){
  float h=hillH(x,z)+1.2f*fbm(x*.02f,z*.02f,3);
  if(x>-30&&x<STREET_END+40)h*=ss(20.f,60.f,abs(z));
  float r=riverD(x,z);h=mix(-2.2f,h,ss(16.f,40.f,r));
  return h;
 }
 void rock(V p,V r,int seed,float yaw){
  V c=mix(rockC,col(0x9c8270),H(seed))*(.88f+.22f*H(seed+5));
  at(p,yaw);ball(V(0),r,c,ROCK,14);
 }
 void boulderPile(V p,float size,int n,int seed){
  float y=0;
  for(int i=0;i<n;i++){
   unsigned k=seed*131+i*7;
   float s=size*mix(.35f,1.f,H(k))*(1-.5f*i/float(n));
   V o((H(k+1)*2-1)*size*(1.2f-.8f*i/n),y+s*.55f,(H(k+2)*2-1)*size*(1.2f-.8f*i/n));
   rock(p+o,V(s*mix(.9f,1.4f,H(k+3)),s*mix(.6f,.9f,H(k+4)),s*mix(.85f,1.3f,H(k+5))),k,H(k+6)*TAU);
   if(H(k+7)<.55f)y+=s*.8f;
  }
 }
 void terrain(){
  const float X0=-460,X1=1200,Z0=-460,Z1=460;
  S.cast=false;
  S.mesh(150,150,[&](float u,float v){float x=mix(-3600.f,3800.f,u),z=mix(-3600.f,3600.f,v);
   bool in=x>X0+5&&x<X1-5&&z>Z0+5&&z<Z1-5;
   float hgt=in?-4.f:22.f*sq(sat(fbm(x*.0016f,z*.0016f,4)+.15f))*ss(300.f,900.f,max(abs(x-370),abs(z)))+ground(clip(x,X0,X1),clip(z,Z0,Z1))*(1-ss(0.f,300.f,max(max(X0-x,x-X1),max(Z0-z,z-Z1))));
   V p(x,hgt,z);return Point{p,earth,p,EARTH};});
  S.mesh(415,230,[&](float u,float v){float x=mix(X0,X1,u),z=mix(Z0,Z1,v);V p(x,ground(x,z),z);return Point{p,earth,p,EARTH};});
  if(sc.cam.y<40){   // fine ground near a low camera: large terrain triangles that reach behind the lens are dropped by the rasteriser
   float cx=sc.cam.x,cz=sc.cam.z,R0=90;
   S.mesh(240,240,[&](float u,float v){float x=cx+mix(-R0,R0,u),z=cz+mix(-R0,R0,v);V p(x,ground(x,z)+.015f,z);return Point{p,earth,p,EARTH};});
  }
  S.mesh(160,8,[&](float u,float v){float x=mix(X0,X1,u);V p(x,-.6f,riverC(x)+mix(-30.f,30.f,v));return Point{p,col(0x2e6f73),p,WATER};});
  S.cast=true;
  for(int i=0;i<5200;i++){
   float x=mix(X0+20,X1-20,H(i*3+1)),z=mix(Z0+20,Z1-20,H(i*3+2));
   float h=hillH(x,z);
   if(abs(z)<32&&x>-30&&x<STREET_END+60)continue;
   if(riverD(x,z)<26)continue;
   if(H(i*3+3)>sat(h/18.f)*.95f+.015f)continue;
   float s=mix(2.f,6.5f,H(i*7+11))*(1+h/35.f);
   boulderPile(V(x,ground(x,z)-s*.35f,z),s,2+int(H(i*5+9)*5),i);
  }
  for(int i=0;i<60;i++){float x=mix(-20.f,STREET_END+40,H(9000+i)),z=(H(9100+i)<.5f?-1:1)*mix(55.f,95.f,H(9200+i));
   boulderPile(V(x,ground(x,z)-2,z),mix(3.f,7.f,H(9300+i)),2+int(H(9400+i)*3),5000+i);}
 }
 void walls(){
  auto seg=[&](V a,V b){V d=b-a;float L=length(d);int n=max(1,int(L/6));
   for(int i=0;i<n;i++){V p=mix(a,b,(i+.5f)/n);float g=ground(p.x,p.z);at(V(p.x,g,p.z),-atan2f(d.z,d.x));
    box(V(0,2.6f,0),V(L/n*.52f,2.6f+(i%2)*.15f,1.4f),granite,WALL);
    for(int k=0;k<2;k++)box(V((k-.5f)*L/n*.5f,5.5f,0),V(.6f,.35f,1.45f),granite,WALL);}};
  std::vector<V> ring={V(-200,0,-150),V(-60,0,-210),V(200,0,-200),V(560,0,-170),V(900,0,-150),V(1080,0,40),V(980,0,230),
                       V(650,0,260),V(300,0,250),V(-60,0,230),V(-250,0,120),V(-300,0,-40)};
  for(size_t i=0;i<ring.size();i++)seg(ring[i],ring[(i+1)%ring.size()]);
 }
 void tree(V p,int i,float s=1){
  at(p);
  rod(V(0),Y*(3.f*s),.25f*s,teakW,WOOD);
  for(int j=0;j<12;j++){V b(H(i*40+j)*2-1,H(i*40+j+13)*2-1,H(i*40+j+27)*2-1);b=unit(b);
   V c=mix(col(0x2f4a26),col(0x6f8a3a),sat(.45f+.5f*b.y+.25f*(H(i*9+j)*2-1)));
   ball(Y*(3.6f*s)+b*V(2.2f,1.2f,2.2f)*s,V(mix(.9f,1.4f,H(i*5+j))*s),c,LEAF,9);}
 }
 void palm(V p,int i){
  at(p,i*1.3f);
  S.pipe(10,6,[&](float u){return Point{world(V(.5f*u*u,9.f*u,0)),teakW,.22f-.08f*u,WOOD};});
  for(int k=0;k<9;k++){float a=k*TAU/9;V dir(cos(a),0,sin(a));
   S.pipe(8,4,[&](float u){return Point{world(V(.5f,9.f,0)+dir*(2.8f*u)+Y*(.7f*u-2.f*u*u)),col(0x4f7f30),.16f*(1-u)+.02f,LEAF};});}
 }
 void gopuram(){
  at(V(0,0,0));
  float W0=12.5f,D0=8.5f;
  box(V(0,.5f,0),V(D0+1,.5f,W0+1),granite,GRANITE);
  box(V(0,5.8f,0),V(D0,4.8f,W0),granite,GRANITE);
  box(V(0,10.9f,0),V(D0+.5f,.35f,W0+.5f),granite,GRANITE);
  box(V(0,11.6f,0),V(D0+.2f,.35f,W0+.2f),graniteDk,GRANITE);
  box(V(0,14.4f,0),V(D0-.25f,2.5f,W0-.25f),granite,GRANITE);
  box(V(0,17.1f,0),V(D0+.35f,.3f,W0+.35f),granite,GRANITE);
  for(int k=-5;k<=5;k++){ if(abs(k)<=1)continue;
   box(V(D0+.14f,5.8f,k*2.2f),V(.18f,4.4f,.34f),graniteDk,GRANITE);
   box(V(D0+.05f,6.6f,k*2.2f+1.1f),V(.1f,2.4f,.55f),col(0x5d4f40),GRANITE);
   box(V(D0-.08f,14.4f,k*2.2f),V(.16f,2.1f,.3f),graniteDk,GRANITE);
   if(k%2)box(V(D0-.12f,14.4f,k*2.2f+1.1f),V(.08f,1.2f,.4f),col(0x2d2219),DARK);}
  for(float s2:{-1.f,1.f})for(int k=-3;k<=3;k++)box(V(k*2.2f,5.8f,s2*(W0+.1f)),V(.3f,4.4f,.16f),graniteDk,GRANITE);
  box(V(D0+.05f,5.4f,0),V(.12f,5.f,2.2f),col(0x1a120c),DARK);
  box(V(D0+.2f,5.4f,0),V(.1f,5.3f,2.9f),graniteDk,GRANITE);
  box(V(D0+.3f,5.4f,0),V(.06f,4.8f,2.0f),col(0x140d09),DARK);
  float y=17.4f,h=3.1f;
  for(int k=0;k<9;k++){
   float f0=1-.64f*k/9.f,f1=1-.64f*(k+1)/9.f;
   f0=f0*(1+.05f*sin(k/9.f*PI));f1=f1*(1+.05f*sin((k+1)/9.f*PI));
   float w=(W0-.5f)*f0,d=(D0-.6f)*(.55f+.45f*f0),w1=(W0-.5f)*f1;
   V tone=mix(col(0xdcc69c),col(0xcdb488),k/8.f);
   box(V(0,y+h*.42f,0),V(d,h*.42f,w),tone,TOWER);
   box(V(0,y+h*.88f,0),V(d*.96f+.1f,h*.06f,(w+w1)*.5f+.1f),tone*.72f,TOWER);
   box(V(0,y+h-.1f,0),V(d+.55f,.16f,w+.5f),tone*1.06f,TOWER);
   box(V(d+.35f,y+h*.45f,0),V(.35f,h*.42f,w*.2f),tone*1.02f,TOWER);
   ball(V(d+.72f,y+h*.5f,0),V(.08f,h*.26f,w*.09f),col(0x22180f),DARK,10);
   box(V(d+.5f,y+h+.32f,0),V(.5f,.38f,w*.2f+.2f),tone,TOWER);
   S.pipe(1,10,[&](float u){return Point{world(V(d+.5f,y+h+.85f,mix(-w*.2f,w*.2f,u))),tone*1.04f,V(.48f,0,0),TOWER};});
   int n=max(5,int(w/1.0f));
   for(int i=0;i<n;i++){
    float z=(i-(n-1)*.5f)*(2*w/n);
    if(abs(z)<w*.24f)continue;
    box(V(d+.12f,y+h*.42f,z),V(.18f,h*.36f,.26f),tone*.93f,TOWER);
    if(i%2) box(V(d+.16f,y+h*.38f,z),V(.08f,h*.22f,.2f),col(0x2d2219),DARK);
    if(i%2==0){box(V(d+.25f,y+h+.25f,z),V(.32f,.28f,.36f),tone,TOWER);ball(V(d+.25f,y+h+.6f,z),V(.28f,.22f,.28f),tone*1.03f,TOWER,8);
     ball(V(d+.25f,y+h+.86f,z),V(.06f,.11f,.06f),tone,TOWER,6);}
   }
   int m=max(2,int(d/1.2f));
   for(int i=0;i<m;i++){float x=(i-(m-1)*.5f)*(2*d/m);
    for(float s2:{-1.f,1.f}){box(V(x,y+h*.42f,s2*(w+.1f)),V(.26f,h*.36f,.16f),tone*.93f,TOWER);
     if(i%2==0){box(V(x,y+h+.25f,s2*(w+.25f)),V(.34f,.3f,.34f),tone,TOWER);}}}
   for(float s2:{-1.f,1.f}){box(V(d+.1f,y+h+.3f,s2*(w+.05f)),V(.5f,.35f,.5f),tone,TOWER);
    S.pipe(1,8,[&](float u){return Point{world(V(d+.1f,y+h+.8f,s2*(w+.05f)+mix(-.5f,.5f,u))),tone*1.03f,V(.38f,0,0),TOWER};});}
   y+=h;h*=.965f;
  }
  float vl=(W0-.5f)*.33f+.4f;
  box(V(0,y+.35f,0),V(2.8f,.4f,vl+.7f),col(0xcdb48a),TOWER);
  S.pipe(1,22,[&](float u){return Point{world(V(0,y+1.7f,mix(-vl,vl,u))),col(0xd9c79f),V(2.3f,0,0),TOWER};});
  box(V(2.2f,y+1.6f,0),V(.12f,1.1f,vl*.8f),col(0xcdb48a),TOWER);
  ball(V(2.4f,y+1.7f,0),V(.1f,1.f,1.2f),col(0x22180f),DARK,10);
  for(float s2:{-1.f,1.f}){
   S.pipe(12,8,[&](float u){return Point{world(V(0,y+1.f+3.f*u,s2*(vl+.3f+1.4f*sin(u*2.4f)))),col(0xcdb48a),V(1.4f-.8f*u,0,0),TOWER};});
   box(V(0,y+1.7f,s2*(vl+.05f)),V(2.4f,1.4f,.15f),col(0x3a2c20),DARK);}
  for(int i=0;i<11;i++){float z=mix(-vl+.3f,vl-.3f,i/10.f);
   ball(V(0,y+4.35f,z),V(.3f,.38f,.3f),brassC,ENAMEL,8);rod(V(0,y+4.6f,z),V(0,y+5.25f,z),.05f,brassC,ENAMEL);}
  rod(V(0,y+4.f,-1.8f),V(0,y+9.5f,-1.8f),.06f,teakW,WOOD);
  float fl=.15f*sin(t*2.1f);
  rect(V(0,y+8.9f,-1.f),V(0,0,.8f)+X*fl,Y*.45f,col(0xff6a1a),CANVAS);
 }
 void templeComplex(){
  at(V(-60,0,0));
  for(float s:{-1.f,1.f})box(V(0,3.f,s*42),V(48,3.f,1.f),granite,GRANITE);
  box(V(-48,3.f,0),V(1.f,3.f,42),granite,GRANITE);
  at(V(-40,0,0));
  box(V(0,4.f,0),V(6,4.f,11),granite,GRANITE);
  float y=8.f,w=10.f,d=5.f;for(int k=0;k<3;k++){box(V(0,y+1.5f,0),V(d,1.5f,w),col(0xd5be93),TOWER);y+=3;w*=.82f;d*=.8f;}
  S.pipe(1,14,[&](float u){return Point{world(V(0,y+.8f,mix(-w,w,u))),col(0xd6c095),V(1.4f,0,0),TOWER};});
  at(V(-80,0,0));
  box(V(14,2.5f,0),V(12,2.5f,12),granite,GRANITE);
  for(int i=-3;i<=3;i++)for(int j=-3;j<=3;j++)if(abs(i)==3||abs(j)==3)rod(V(14+i*3.6f,5,j*3.6f),V(14+i*3.6f,9,j*3.6f),.35f,granite,GRANITE,4);
  box(V(14,9.4f,0),V(12.5f,.4f,12.5f),granite,GRANITE);
  box(V(0,4.f,0),V(7,4.f,7),granite,GRANITE);
  float yy=8.f,r=6.5f;for(int k=0;k<5;k++){box(V(0,yy+1.1f,0),V(r,1.1f,r),col(0xd5be93),TOWER);yy+=2.2f;r*=.8f;}
  ball(V(0,yy+1.2f,0),V(2.2f,1.6f,2.2f),col(0xd6c095),TOWER,12);
  ball(V(0,yy+3.f,0),V(.4f,.6f,.4f),brassC,ENAMEL,8);
  for(int i=0;i<7;i++){float x=-90+i*14+(H(300+i)*2-1)*5,z=70+(H(310+i)*2-1)*18;float g=ground(x,z);
   at(V(x,g,z),H(320+i));box(V(0,1.5f,0),V(3,1.5f,3),granite,GRANITE);
   float yy2=3.f,rr=3.2f;for(int k=0;k<4;k++){box(V(0,yy2+.45f,0),V(rr,.45f,rr),granite,GRANITE);yy2+=.9f;rr*=.72f;}
   ball(V(0,yy2+.3f,0),V(.6f,.5f,.6f),granite,GRANITE,8);}
 }
 float fallState(unsigned id,float &f,float chance){
  float sack=sc.era==6?1.f:(sc.era==5?sc.sack:0.f);
  f=0; if(H(id)>chance)return 0;
  float tc=mix(.12f,.92f,H(id+77));
  if(sack<tc)return 0;
  f=sat((sack-tc)/.025f);
  return 1;
 }
 void pavilionRow(int side,float x0,float x1){
  float zf=side*14.5f,zb=side*22.5f,zm=side*18.5f;
  int bay=0;
  bool intact=sc.era<5;
  for(float x=x0;x<x1;x+=3.6f,bay++){
   unsigned id=bay*17+(side>0?100000:0)+7;
   if(H(id)<.06f||bay%14==13)continue;
   at(V(0,0,0));
   float ph=1.3f;
   box(V(x+1.8f,ph*.5f,zm),V(1.8f,ph*.5f,4.2f),granite,GRANITE);
   box(V(x+1.8f,ph+.04f,zm),V(1.82f,.05f,4.22f),graniteDk,GRANITE);
   box(V(x+.9f,ph*.25f,zf-side*.25f),V(.6f,ph*.25f,.3f),graniteDk,GRANITE);
   float ff; float roofGone=fallState(id+1,ff,.22f);
   for(float z:{zf,zm,zb}){
    float pf; float pg=fallState(id+(unsigned)(abs(z)*10)+3,pf,roofGone?.5f:.08f);
    if(pg&&pf>=1){box(V(x+1.f,ph+.25f,z),V(1.6f,.24f,.24f),granite*.95f,GRANITE);continue;}
    float tilt=pg?pf*1.4f:0;
    center=V(x+.25f,ph,z);R=Axes{}.turn(Z,-tilt*side*.5f);
    box(V(0,1.6f,0),V(.24f,1.6f,.24f),granite,GRANITE);box(V(0,3.05f,0),V(.36f,.15f,.36f),granite,GRANITE);
    at(V(0,0,0));
   }
   if(!roofGone||ff<1){
    float drop=roofGone?ff*ff*3.f:0,rot=roofGone?ff*.5f:0;
    center=V(x+1.8f,ph+3.55f-drop,zm);R=Axes{}.turn(X,rot*side);
    box(V(0,0,0),V(1.9f,.13f,4.6f),granite,GRANITE);
    box(V(0,-.25f,zf-zm),V(1.85f,.12f,.25f),granite,GRANITE);
    at(V(0,0,0));
   }else{
    center=V(x+1.8f,ph+.5f,zm);R=Axes{}.turn(X,.18f*side).turn(Y,.1f);
    box(V(0,0,0),V(1.7f,.13f,2.2f),granite*.92f,GRANITE);box(V(.3f,.2f,2.f*side),V(1.2f,.13f,1.6f),granite*.9f,GRANITE);
    at(V(0,0,0));
   }
   box(V(x+1.8f,ph+3.3f,zb),V(1.85f,.35f,.12f),granite,GRANITE);
   box(V(x+1.8f,ph+1.6f,zb+side*.05f),V(1.8f,1.6f,.1f),graniteDk,GRANITE);
   bool upper=((bay/3+(side>0))%4)!=0&&H(id+9)<.85f;
   float uf; float upGone=upper?fallState(id+21,uf,.6f):0;
   if(upper&&(!upGone||uf<1)&&!(roofGone&&ff>0)){
    float y2=ph+3.7f,zu=side*16.8f,drop=upGone?uf*uf*4.f:0;
    for(float z:{zu,zb}){box(V(x+.25f,y2+1.25f-drop,z),V(.2f,1.25f,.2f),granite,GRANITE);}
    box(V(x+1.8f,y2+.35f-drop,zu),V(1.8f,.35f,.1f),granite,GRANITE);
    box(V(x+1.8f,y2+2.6f-drop,side*19.5f),V(1.9f,.12f,3.6f),granite,GRANITE);
    if(intact){box(V(x+1.8f,y2+2.85f,side*19.5f),V(1.9f,.16f,3.6f),col(0xd6c3a0),PLASTER);
     box(V(x+1.8f,y2+2.6f,zu-side*.02f),V(1.9f,.13f,.04f),redBand,PLASTER);
     if(bay%3==1)rect(V(x+1.8f,y2+1.3f,zu-side*.05f),X*1.5f,Y*.9f,bay%2?col(0x8f3a2e):col(0x2e3f6e),CANVAS);}
   }else if(upper&&upGone){
    box(V(x+1.6f,ph+3.85f,side*18.5f),V(1.4f,.3f,2.4f),granite*.9f,GRANITE);
   }
   if(intact){
    box(V(x+1.8f,ph+3.55f,zf-side*.05f),V(1.9f,.13f,.04f),redBand,PLASTER);
    V awn[]={col(0xe8dcc0),col(0xb5532d),col(0xd9a441),col(0x8f3a2e),col(0x4f6b4a),col(0xece3cf)};
    V awc=H(id+31)<.5f?cream2:awn[(bay*3+(side>0)+12)%6];
    float zo=side*12.2f;
    if(sc.era!=3){
     rect(V(x+1.8f,ph+2.85f,(zf+zo)*.5f),X*1.75f,V(0,.45f,side*1.15f),awc,CANVAS);
     rod(V(x+.2f,0,zo),V(x+.2f,ph+2.45f,zo),.05f,teakW,WOOD);}
    if(sc.era<=2||sc.era==4){
     for(int k=0;k<3;k++){
      float gx=x+.7f+k*1.1f; int kind=(bay+k+(side>0))%8;
      V gp(gx,ph+.25f,zf+side*1.f);
      if(kind==0){V cc2=k%2?turmeric:chilli;S.pipe(6,9,[&](float u){return Point{world(gp+Y*(.55f*u)),cc2,.42f*(1-u)+.02f,CLOTH2};});}
      else if(kind==1)box(gp,V(.35f,.25f,.35f),sack,CLOTH2);
      else if(kind==2){box(gp,V(.45f,.12f,.3f),awn[(bay+k)%6],CLOTH2);box(gp+Y*.24f,V(.4f,.12f,.27f),awn[(bay+k+3)%6],CLOTH2);box(gp+Y*.48f,V(.36f,.12f,.25f),awn[(bay+k+1)%6],CLOTH2);}
      else if(kind==3){for(int j=0;j<3;j++){ball(gp+V(j*.3f-.3f,.12f,0),V(.16f,.2f,.16f),brassC,ENAMEL,8);ball(gp+V(j*.3f-.3f,.34f,0),V(.06f,.05f,.06f),brassC,ENAMEL,6);}}
      else if(kind==4)ball(gp+Y*.1f,V(.42f,.26f,.42f),marigold,CLOTH2,9);
      else if(kind==5){for(int j=0;j<4;j++)ball(gp+V(j*.22f-.33f,.12f,(j%2)*.1f),V(.12f),j%2?col(0x7f9a3a):col(0xd8c23a),CLOTH2,7);}
      else if(kind==6){S.pipe(4,10,[&](float u){return Point{world(gp+Y*(.3f*u)),col(0x9a7a4a),.4f-.08f*u,WOOD};});}
      else {rect(gp+Y*.9f+V(0,0,-side*.2f),X*.5f,Y*.8f,awn[(bay+k+2)%6],CLOTH2);}
     }
     if(H(id+41)<.55f)person(V(x+1.8f,ph,zf+side*1.8f),side<0?PI/2:-PI/2,1.57f,bay*2+(side>0)+40,0);
    }
   }
  }
 }
 void eastPavilion(){   // matches the pavilion in the foreground of the present-day photograph: tall solid base, one pillared storey
  at(V(688,0,1.5f));
  box(V(0,1.3f,0),V(2.6f,1.3f,4.6f),granite,GRANITE);
  box(V(0,2.65f,0),V(2.75f,.08f,4.75f),graniteDk,GRANITE);
  for(int i=-1;i<=1;i+=2)for(int j=-2;j<=2;j++){box(V(i*2.3f,3.6f,j*2.2f),V(.22f,.9f,.22f),granite,GRANITE);box(V(i*2.3f,4.55f,j*2.2f),V(.32f,.08f,.32f),granite,GRANITE);}
  box(V(0,4.8f,0),V(2.95f,.18f,4.95f),granite,GRANITE);
  if(sc.era<5){box(V(0,5.02f,0),V(2.95f,.06f,4.95f),col(0xd6c3a0),PLASTER);box(V(2.97f,4.8f,0),V(.04f,.13f,4.95f),redBand,PLASTER);}
 }
 void backTown(int side){
  bool burnt=sc.era>=5;
  for(int i=0;i<300;i++){unsigned k=4242+(side>0)*1000+i;float x=mix(-10.f,STREET_END+30,H(k)),z=side*mix(27.f,140.f,H(k+1));
   if(ground(x,z)>2.5f||riverD(x,z)<45)continue;
   at(V(x,0,z),H(k+2)*.2f);float hh=mix(2.5f,4.5f,H(k+3));V c=H(k+4)<.5f?plasterW:ochreP;
   float bf; float gone=burnt?fallState(k+5,bf,.85f):0;
   if(gone&&bf>=1){box(Y*.5f,V(2.8f,.5f,2.8f),col(0x8a7a66),PLASTER);continue;}
   box(Y*(hh*.5f),V(mix(2.5f,4.f,H(k+6)),hh*.5f,mix(2.5f,4.f,H(k+7))),burnt?c*.75f:c,PLASTER);
   box(Y*(hh+.1f),V(4.2f,.1f,4.2f),graniteDk,GRANITE);}
  for(int i=0;i<70;i++){unsigned k=7700+(side>0)*500+i;float x=mix(0.f,STREET_END+30,H(k)),z=side*mix(26.f,130.f,H(k+1));if(ground(x,z)>2.5f)continue;
   if(i%3==0)palm(V(x,0,z),i);else tree(V(x,0,z),i+(side>0)*50,mix(.8f,1.2f,H(k+2)));}
 }
 void person(V p,float yaw,float phase,int i,float stride,float scale=1,float look=0){
  at(p,yaw);
  float hs=scale*mix(.92f,1.06f,H(i*977+31));R.x*=hs;R.y*=hs;R.z*=hs;
  bool woman=H(i*977+32)<.38f;
  V skins[]={col(0x8a5636),col(0x6e4128),col(0x9c6440),col(0x5a3420)};V skin=skins[i&3];
  V whites[]={col(0xefe7d6),col(0xe4d8c0),col(0xf3eee2),col(0xd9cbb0)};V white=whites[(i/3)&3];
  V saris[]={col(0x9e2b25),col(0x2e3f6e),col(0xc98a2a),col(0x3f6b3a),col(0x6b1f28),col(0xb5532d),col(0x7a5c8a)};
  V sari=saris[unsigned(i*5)%7];
  float a=sin(phase)*stride;
  float bob=.03f*sq(a);
  V hip(0,.9f+bob,0);
  for(float s2:{-1.f,1.f}){
   V root=hip+Z*(.09f*s2);V knee=V(.16f*a*s2+.04f,.48f,.1f*s2);V foot=V(.3f*a*s2,.06f+.06f*max(0.f,s2*a),.1f*s2);
   S.pipe(1,7,[&](float u){return Point{world(mix(root,knee,u)),skin,.075f-.01f*u,PERSON};});
   S.pipe(1,7,[&](float u){return Point{world(mix(knee,foot,u)),skin,.062f-.02f*u,PERSON};});
   ball(foot+V(.06f,-.03f,0),V(.11f,.04f,.05f),skin*.9f,PERSON,7);
  }
  V shoulder(0,1.4f+bob,0);
  if(woman){
   S.pipe(6,12,[&](float u){float r=mix(.2f,.3f,u*u);return Point{world(V(0,mix(1.0f,.06f,u)+bob,0)),sari*(1-.12f*u),r,CLOTH2};});
   ball(V(0,1.2f+bob,0),V(.15f,.24f,.19f),sari*.92f,CLOTH2,10);
   S.pipe(4,6,[&](float u){return Point{world(V(.02f-.1f*u,mix(1.43f,.86f,u)+bob,mix(.17f,-.2f,u))),sari*1.1f,.07f,CLOTH2};});
  }else{
   S.pipe(5,12,[&](float u){float r=mix(.18f,.2f,u)+.03f*abs(a)*u;return Point{world(V(.03f*a*u,mix(.98f,.3f,u)+bob,0)),white*(1-.1f*u),r,CLOTH2};});
   S.pipe(3,8,[&](float u){return Point{world(V(.17f,mix(.95f,.45f,u)+bob,.02f)),white*.95f,.05f,CLOTH2};});   // front pleats
   bool bare=H(i*977+33)<.45f;
   ball(V(0,1.2f+bob,0),V(.13f,.25f,.19f),bare?skin:white,bare?(int)PERSON:(int)CLOTH2,12);ball(V(.01f,1.33f+bob,0),V(.12f,.1f,.21f),bare?skin:white,bare?(int)PERSON:(int)CLOTH2,10);
   if(bare)S.pipe(4,5,[&](float u){return Point{world(V(.03f-.08f*u,mix(1.42f,.95f,u)+bob,mix(.15f,-.17f,u))),white,.045f,CLOTH2};});
  }
  for(float s2:{-1.f,1.f}){V up=shoulder+Z*(.18f*s2);V el=up+V(-.16f*a*s2,-.28f,.04f*s2);V hd=el+V(.05f-.1f*a*s2,-.25f,0);
   S.pipe(1,7,[&](float u){return Point{world(mix(up,el,u)),skin,.058f-.012f*u,PERSON};});
   S.pipe(1,6,[&](float u){return Point{world(mix(el,hd,u)),skin,.042f,PERSON};});
   ball(hd+V(0,-.04f,0),V(.04f,.06f,.035f),skin,PERSON,6);}
  ball(shoulder+V(0,.08f,0),V(.05f,.08f,.05f),skin,PERSON,6);
  Axes R0=R;R=R.turn(Y,look);
  V head=shoulder+V(.02f,.21f,0);
  ball(head,V(.105f,.125f,.1f),skin,PERSON,10);
  ball(head+V(.1f,-.01f,0),V(.02f,.03f,.02f),skin*.95f,PERSON,5);
  if(woman){ball(head+V(-.04f,.04f,0),V(.115f,.105f,.105f),col(0x1b1512),PERSON,9);ball(head+V(-.12f,-.03f,0),V(.06f),col(0x1b1512),PERSON,7);
   ball(head+V(.09f,.02f,0),V(.012f),col(0xb0201a),PERSON,4);
   if(H(i*977+34)<.25f)ball(head+Y*.17f,V(.14f,.12f,.14f),brassC,ENAMEL,8);}
  else{float r=H(i*977+35);V tc=r<.6f?white:(r<.8f?col(0xa3342a):col(0xd59a3a));
   if(H(i*977+36)<.75f){ball(head+V(-.01f,.08f,0),V(.13f,.085f,.125f),tc,CLOTH2,9);ball(head+V(-.01f,.13f,0),V(.1f,.05f,.1f),tc*.95f,CLOTH2,8);}
   else ball(head+V(-.03f,.05f,0),V(.112f,.09f,.108f),col(0x1b1512),PERSON,8);
   if(H(i*977+37)<.3f)ball(head+V(.06f,-.07f,0),V(.05f,.04f,.08f),col(0x1b1512),PERSON,6);}
  R=R0;
 }
 void ox(V p,float yaw,float ph,bool laden,int i){
  at(p,yaw);float sw=sin(ph);
  V c=i%3?oxW:col(0xb8ad9c);
  ball(V(0,1.3f,0),V(1.15f,.55f,.42f),c,ENAMEL,12);
  ball(V(.75f,1.82f,0),V(.32f,.3f,.28f),c,ENAMEL,9);
  ball(V(.72f,1.05f,0),V(.35f,.32f,.18f),c*.95f,ENAMEL,8);
  ball(V(1.45f,1.45f+.03f*sin(ph*2),0),V(.38f,.24f,.22f),c,ENAMEL,9);
  for(float s:{-1.f,1.f})rod(V(1.4f,1.65f,s*.15f),V(1.3f,2.05f,s*.32f),.05f,col(0x3a2e24));
  ball(V(1.25f,1.2f,0),V(.05f),brassC,ENAMEL,6);
  for(int k=0;k<4;k++){float x=k<2?.75f:-.8f,z=(k%2?-.25f:.25f),a=(k==0||k==3?sw:-sw)*.25f;
   rod(V(x,1.05f,z),V(x+a,0,z),.13f,c,ENAMEL,6);}
  rod(V(-1.1f,1.4f,0),V(-1.3f,.7f,0),.04f,c);
  if(laden){for(float s:{-1.f,1.f})ball(V(-.1f,1.45f,s*.55f),V(.6f,.38f,.25f),sack,CLOTH2,9);
   box(V(-.1f,1.88f,0),V(.62f,.08f,.5f),i%2?col(0x8f3a2e):col(0x2e3f6e),CLOTH2);}
 }
 static float gait(float dist){return dist/1.1f*TAU;}
 void cart(V p,float yaw,float dist,int i){
  at(p,yaw);V b=center;Axes r0=R;
  V o1=world(V(2.6f,0,.55f)),o2=world(V(2.6f,0,-.55f)),dr=world(V(1.6f,1.2f,0));
  ox(o1,yaw,gait(dist),false,i);ox(o2,yaw,gait(dist)+1,false,i+1);center=b;R=r0;
  rod(V(.8f,1.1f,0),V(2.4f,1.4f,0),.08f,teakW,WOOD);
  box(V(-.2f,1.3f,0),V(1.2f,.1f,.8f),teakW,WOOD);
  float ang=-dist/.95f;
  for(float s:{-1.f,1.f}){hoopW(V(-.2f,.95f,s*.9f),X*.95f,Y*.95f,.07f,teakW);
   for(int k=0;k<6;k++){float a=k*PI/3+ang;rod(V(-.2f,.95f,s*.9f),V(-.2f+.9f*cos(a),.95f+.9f*sin(a),s*.9f),.04f,teakW,WOOD);}}
  for(int k=0;k<4;k++)ball(V(-.8f+k*.45f,1.6f,0),V(.35f,.28f,.55f),k%2?col(0xe7d7b0):sack,CLOTH2,9);
  person(dr,yaw,0,i+77,0);
 }
 void hoopW(V p,V u,V v,float r,V c){S.pipe(23,6,[&](float s){return Point{world(p+u*sin(TAU*s)+v*cos(TAU*s)),c,r,WOOD};});}
 void elephant(V p,float yaw,float ph,int i,bool howdah,bool chests){
  at(p,yaw);float sw=sin(ph);
  V c=elephantC*(.95f+.1f*H(i));
  ball(V(0,2.55f,0),V(2.f,1.35f,1.2f),c,ENAMEL,14);
  ball(V(1.9f,2.85f,0),V(.85f,.9f,.75f),c,ENAMEL,12);
  for(float s:{-1.f,1.f})ball(V(1.6f,2.9f,s*.85f),V(.12f,.75f,.6f),c*.92f,ENAMEL,9);
  S.pipe(10,8,[&](float u){return Point{world(V(2.55f+.35f*u,2.6f-2.1f*u,.25f*sin(ph*.5f+u*2)*u)),c,.32f-.2f*u,ENAMEL};});
  for(float s:{-1.f,1.f})S.pipe(6,6,[&](float u){return Point{world(V(2.5f+.6f*u,2.2f-.3f*u+.4f*u*u,s*.35f)),cream2,.09f*(1-u)+.02f,ENAMEL};});
  for(int k=0;k<4;k++){float x=k<2?1.2f:-1.2f,z=(k%2?-.6f:.6f),a=(k==0||k==3?sw:-sw)*.35f;
   rod(V(x,2.0f,z),V(x+a,0,z),.42f,c,ENAMEL,8);}
  rect(V(0,3.9f,0),X*1.3f,Z*1.25f,col(0x8f1b23),CLOTH2);
  for(float s:{-1.f,1.f})rect(V(0,3.1f,s*1.22f),X*1.3f,Y*.7f,col(0x8f1b23),CLOTH2);
  if(howdah){box(V(-.1f,4.4f,0),V(.9f,.5f,.75f),gold,ENAMEL);for(float a:{-1.f,1.f})for(float b:{-1.f,1.f})rod(V(-.1f+a*.8f,4.9f,b*.65f),V(-.1f+a*.8f,5.9f,b*.65f),.04f,gold,ENAMEL);
   ball(V(-.1f,6.1f,0),V(.95f,.35f,.8f),col(0xb0261e),CLOTH2,10);}
  if(chests){for(float s:{-1.f,1.f}){box(V(-.2f,3.4f,s*1.45f),V(.7f,.4f,.3f),teakW,WOOD);box(V(-.2f,3.42f,s*1.76f),V(.72f,.06f,.02f),gold,ENAMEL);}}
  V mh=world(V(1.5f,3.75f,0));person(mh,yaw,0,i+300,0);
 }
 void horse(V p,float yaw,float ph,int i,bool rider){
  at(p,yaw);float sw=sin(ph);V c=i%2?col(0x6b4a2e):col(0xd9d2c4);
  ball(V(0,1.45f,0),V(.95f,.42f,.34f),c,ENAMEL,12);
  S.pipe(4,8,[&](float u){return Point{world(V(.8f+.35f*u,1.6f+.55f*u,0)),c,.22f-.06f*u,ENAMEL};});
  ball(V(1.35f,2.15f,0),V(.35f,.15f,.13f),c,ENAMEL,9);
  for(int k=0;k<4;k++){float x=k<2?.65f:-.7f,z=(k%2?-.18f:.18f),a=(k==0||k==3?sw:-sw)*.45f;
   rod(V(x,1.2f,z),V(x+a,0,z),.09f,c,ENAMEL,6);}
  rod(V(-.95f,1.55f,0),V(-1.2f,.8f,0),.08f,c*.7f,ENAMEL,5);
  if(rider){V rp=world(V(-.05f,1.05f,0));person(rp,yaw,1.2f,i+500,.15f);}
 }
 void gemStall(V p,float yaw,int seed){
  at(p,yaw);
  box(V(0,.35f,0),V(1.3f,.35f,.8f),teakW,WOOD);
  rect(V(0,.72f,0),X*1.32f,Z*.82f,col(0x8e1b1f),CLOTH2);
  rect(V(1.33f,.5f,0),Y*.22f,Z*.82f,col(0x8e1b1f),CLOTH2);
  for(int tr=0;tr<3;tr++){V c(-.75f+tr*.75f,.76f,.05f);
   hoop(c,X*.3f,Z*.3f,.035f,brassC,ENAMEL);
   rect(c+Y*.01f,X*.3f,Z*.3f,brassC*.8f,ENAMEL);
   V gc=tr==0?col(0xd0102a):tr==1?col(0xf4f6ff):col(0xf3ead8);
   for(int g=0;g<46;g++){unsigned k=seed*1000+tr*100+g;float a=H(k)*TAU,r=sqrt(H(k+50))*.26f;float gs=tr==2?.02f:.017f;
    ball(c+V(r*cos(a),.025f,r*sin(a)),V(gs,gs*.8f,gs),gc*(.8f+.3f*H(k+90)),tr==2?(int)ENAMEL:(int)GEM,tr==2?8:4);}}
  for(float a:{-1.f,1.f})for(float b:{-1.f,1.f})rod(V(a*1.35f,0,b*.85f),V(a*1.35f,2.3f,b*.85f),.035f,teakW,WOOD);
  rect(V(0,2.35f,0),X*1.45f,Z*.95f,col(0xe8c169),CANVAS);
  V m=world(V(0,0,-1.25f)),b2=world(V(.4f,0,1.35f));
  person(m,yaw+PI/2,1.57f,3+seed,0);person(b2,yaw-PI/2,1.57f,12+seed,0,1,.3f*sin(t*.7f));
 }
 void crowd(float x0,float x1,int n,int seed,float share){
  for(int i=0;i<n;i++){
   unsigned k=seed+i*13;
   if(H(k+99)>share)continue;
   float kind=H(k);
   float z=mix(-12.f,12.f,H(k+1));
   if(kind<.24f){
    float x=mix(x0,x1,H(k+2));float side=z<0?-1:1;z=side*mix(9.5f,12.5f,H(k+3));
    person(V(x,.02f,z),(z<0?1:-1)*PI/2+(H(k+4)*2-1)*1.2f,1.57f,i,0,H(k+5)<.15f?.72f:1,.4f*sin(t*.5f+i));continue;}
   float dir=kind<.62f?-1:1,speed=mix(.8f,1.4f,H(k+6));
   float L=x1-x0;float d=H(k+7)*L+dir*speed*sc.tCrowd;
   float x=x0+frac(d/L)*L;
   float wob=.5f*sin(sc.tCrowd*.35f+i);
   bool child=H(k+8)<.12f;
   person(V(x,.02f,z+wob),(dir<0?PI:0.f)+.12f*cos(sc.tCrowd*.35f+i),gait(abs(speed*sc.tCrowd))+i,i,.72f,child?.72f:1);
  }
 }
 void caravan(float x0,int n,float speed,float zc,int seed){
  for(int i=0;i<n;i++){float d=speed*sc.tCrowd;float x=x0-d+i*3.2f;ox(V(x,0,zc+.4f*sin(i*1.7f)),PI,gait(d)+i*1.3f,true,seed+i);
   if(i%3==0)person(V(x+1.2f,.02f,zc+1.3f),PI,gait(d)+i,seed+i+3,.72f);}
 }
 void nandi(){
  at(V(760,0,-16));box(V(0,1.f,0),V(6,1,6),granite,GRANITE);
  for(float a:{-1.f,1.f})for(float b:{-1.f,1.f})box(V(a*4.5f,4.f,b*4.5f),V(.35f,2.f,.35f),granite,GRANITE);
  box(V(0,6.2f,0),V(6,.3f,6),granite,GRANITE);
  ball(V(0,3.f,0),V(2.8f,1.4f,1.4f),graniteDk,GRANITE,12);ball(V(-2.2f,4.f,0),V(.9f,.8f,.7f),graniteDk,GRANITE,10);
 }
 void torch(V p){at(p);rod(V(0),V(0,2.2f,0),.05f,teakW,WOOD);float fl=1+.15f*sin(t*13+p.x);ball(V(0,2.35f,0),V(.12f,.22f*fl,.12f),col(0xffa040),GLOW,7);torches.push_back(p+V(0,2.4f,0));}
 void chariot(V p,float dist){
  at(p,PI);
  float ang=dist/1.55f;
  for(float a:{-1.f,1.f})for(float s:{-1.f,1.f}){V c(a*2.2f,1.6f,s*2.4f);hoopW(c,X*1.55f,Y*1.55f,.16f,teakW);
   for(int k=0;k<8;k++){float b=k*PI/4+ang;rod(c,c+V(1.5f*cos(b),1.5f*sin(b),0),.07f,teakW,WOOD);}}
  box(V(0,3.f,0),V(3.f,.8f,2.3f),teakW,WOOD);
  for(int k=0;k<4;k++){float w=2.9f-k*.35f;box(V(0,4.f+k*.9f,0),V(w,.45f,w*.8f),k%2?col(0x6a4426):teakW,WOOD);}
  for(float a:{-1.f,1.f})for(float b:{-1.f,1.f})rod(V(a*1.4f,7.6f,b*1.1f),V(a*1.4f,10.5f,b*1.1f),.08f,teakW,WOOD);
  ball(V(0,9.2f,0),V(.6f,.7f,.6f),col(0xf0e2c0),CLOTH2,10);
  S.pipe(10,14,[&](float u){float r=mix(2.6f,.3f,u);int b=int(u*7)%3;V c=b==0?col(0xc3261f):(b==1?col(0xf4ead4):col(0xe7b62a));return Point{world(V(0,10.5f+6.5f*u,0)),c,r,CLOTH2};});
  ball(V(0,17.2f,0),V(.35f,.45f,.35f),gold,ENAMEL,8);
  for(int k=0;k<6;k++){float a=k*TAU/6;rect(V(2.3f*cos(a),12.f,2.3f*sin(a)),Y*.6f,V(-sin(a),0,cos(a))*.2f,k%2?col(0xff6a1a):col(0xf4ead4),CANVAS);}
  for(float s:{-1.f,1.f})S.pipe(30,6,[&](float u){float x=-3.5f-60.f*u;return Point{world(V(x,1.1f-.12f*sin(u*PI),s*(1.4f+2.f*u))),col(0xc6a46a),.09f,CLOTH2};});
 }
 void build(){
  terrain();walls();
  gopuram();templeComplex();
  for(int side:{-1,1}){pavilionRow(side,14.f,STREET_END-40);backTown(side);}
  eastPavilion();nandi();
 }
};
Look lookDay(){return {unit(V(.55f,.34f,.76f)),V(1.f,.84f,.6f)*1.35f,V(.30f,.33f,.40f),col(0xf0d9b5),col(0x8fadc6),col(0xe6d6bd),1,0};}
Look lookDusk(){return {unit(V(-.75f,.1f,.45f)),V(1.f,.55f,.3f)*1.3f,V(.26f,.24f,.32f),col(0xf2a86a),col(0x5d6f98),col(0xd99a72),1.2f,.2f};}
Look lookNight(){return {unit(V(.3f,.55f,-.4f)),V(.32f,.4f,.62f)*.55f,V(.05f,.06f,.1f),col(0x1c2438),col(0x070b18),col(0x1a2134),.8f,1};}
Look lookDawn(){return {unit(V(.95f,.12f,.25f)),V(1.f,.72f,.62f)*1.0f,V(.3f,.31f,.4f),col(0xe8c0a6),col(0x7d93b4),col(0xd8c6b8),.55f,.1f};}
Look mixLook(Look a,Look b,float u){Look r;r.sun=unit(mix(a.sun,b.sun,u));r.key=mix(a.key,b.key,u);r.fill=mix(a.fill,b.fill,u);r.skyHor=mix(a.skyHor,b.skyHor,u);
 r.skyZen=mix(a.skyZen,b.skyZen,u);r.hazeC=mix(a.hazeC,b.hazeC,u);r.haze=mix(a.haze,b.haze,u);r.night=mix(a.night,b.night,u);return r;}
struct Shot{V from,at;float width,haze,ap;V lightAt;float lightW;V fP,fN;};
std::map<std::string,float> P;
float A(const char*k,float d){auto it=P.find(k);return it==P.end()?d:it->second;}
V CAM_PHOTO_FROM(755.5f,13.1f,1.9f),CAM_PHOTO_AT(0,-23.f,0);float CAM_PHOTO_W=124.f;
Shot cam(V from,V at,float w,float haze,float ap){return {from,at,w,haze,ap,V(380,0,0),1600,at,unit(from-at)};}
Shot zoomTo(V p0,V t0,float w0,V p1,V t1,float w1,float e){
 float d0=length(t0-p0),d1=length(t1-p1);
 V from=mix(p0,p1,e);V dir=unit(mix(unit(t0-p0),unit(t1-p1),soft(clip((e-.05f)/.85f,0,1))));
 float dist=expf(mix(logf(d0),logf(d1),e)),wr=expf(mix(logf(w0/d0),logf(w1/d1),e));
 return cam(from,from+dir*dist,dist*wr,.0028f,0);
}
int main(int argc,char**argv){
 if(argc<7)return 1;
 initNoise();
 std::string shot=argv[1];int w=atoi(argv[2]),h=atoi(argv[3]),f0=atoi(argv[4]),count=atoi(argv[5]);float fps=atof(argv[6]);
 for(int i=7;i<argc;i++){std::string s=argv[i];auto e=s.find('=');if(e!=std::string::npos)P[s.substr(0,e)]=atof(s.substr(e+1).c_str());}
 CAM_PHOTO_FROM=V(A("PX",755.5f),A("PY",13.1f),A("PZ",1.9f));CAM_PHOTO_AT=V(0,A("AY",-23.f),A("AZ",0));CAM_PHOTO_W=A("PW",124.f);
 float D=A("D",3);
 for(int fi=0;fi<count;++fi){
  float t=(f0+fi)/fps;torches.clear();
  Stage S(w,h,2);
  World wd{S,V(0),Axes{},Scene{},t};
  Scene &sc=wd.sc;sc.tCrowd=t+A("T0",0);
  LK=lookDay();
  Shot c=cam(V(400,10,0),V(0,10,0),100,.002f,2);
  float u=clip(t/max(.1f,D),0,1);
  if(shot=="s1"){
   float e=.25f*u+.75f*soft(u);
   c=zoomTo(V(706.2f,1.55f,-10.6f),V(704.2f,.8f,-11.f),1.9f,CAM_PHOTO_FROM,CAM_PHOTO_AT,CAM_PHOTO_W,e);
   c.ap=mix(9.f,1.2f,e);c.haze=mix(.0028f,.0006f,e);if(e>.5f)c.fP=V(300,0,0);
  }else if(shot=="photo"){
   c=cam(CAM_PHOTO_FROM,CAM_PHOTO_AT,CAM_PHOTO_W,.0006f,1.2f);c.fP=V(300,0,0);
  }else if(shot=="s4"){
   float L=A("L",6);float a=ss(0.f,L,t),v=ss(L,D,t);
   V a0(980,150,190),a1(170,22,9),a2(98,5.0f,6.5f);
   V from=bez(a0,V(800,125,150),V(330,55,55),a1,a);from=mix(from,a2,soft(v)*.999f);
   V at=mix(mix(V(470,0,0),V(15,12,0),soft(a)),V(0,21,0),soft(v));
   float wdt=mix(mix(520.f,120.f,soft(a)),66.f,soft(v));
   c=cam(from,at,wdt,mix(.0002f,.0018f,a),mix(2.f,5.f,v));
  }else if(shot=="gems"){
   c=cam(mix(V(205.5f,1.7f,-7.2f),V(204.9f,1.55f,-7.7f),u),V(203.f,.78f,-10.f),2.6f,.003f,7);
  }else if(shot=="oxen"){
   sc.tCrowd=t+20;
   c=cam(mix(V(300,2.0f,9.5f),V(296,2.0f,9.5f),u),V(282,1.4f,-2),15,.003f,4);
  }else if(shot=="fest"){
   sc.era=1;
   c=cam(mix(V(330,4.5f,6),V(318,4.2f,5),u),V(250,7.5f,0),38,.0025f,3);
  }else if(shot=="rise"){
   sc.era=1;float e=soft(u);
   c=cam(mix(V(318,4.2f,5),V(470,560,300),e),mix(V(250,7.5f,0),V(340,0,15),e),mix(38.f,980.f,e*e),mix(.0025f,.00015f,e),mix(3.f,1.f,e));
   sc.wallGlow=ss(A("G",2),A("G",2)+1.2f,t);
  }else if(shot=="news"){
   sc.era=2;LK=lookDusk();
   c=cam(mix(V(420,2.4f,-8),V(416,2.3f,-7.5f),u),V(330,2.4f,2),30,.0035f,3);
  }else if(shot=="night"){
   sc.era=3;LK=lookNight();
   c=cam(mix(V(232,3.2f,9.5f),V(228,3.1f,9.f),u),V(190,3.2f,-1),34,.004f,2.5f);
  }else if(shot=="dawn"){
   sc.era=4;LK=lookDawn();sc.crowd=.5f;
   c=cam(mix(V(300,1.75f,3.5f),V(292,1.75f,3.2f),u),V(150,6,0),26,.003f,3);
  }else if(shot=="sack"){
   sc.era=5;sc.sack=u;
   float day=u*3.f+.25f;float cyc=.5f-.5f*cos(TAU*frac(day));
   LK=mixLook(lookNight(),lookDay(),soft(sat(cyc*1.3f-.15f)));
   sc.crowd=1-ss(.05f,.55f,u);
   c=cam(V(300,7,3),V(0,12,0),120,.0018f,1.2f);
  }else if(shot=="empty"){
   sc.era=6;sc.crowd=0;sc.tiger=A("TG",-1)<0?-1:ss(A("TG",3),D,t);
   c=cam(mix(V(300,7,3),V(294,6.8f,3),u),V(0,12,0),120,.0018f,1.2f);
  }else if(shot=="payoff"){
   sc.era=6;sc.crowd=0;sc.wallGlow=ss(.5f,1.5f,t);sc.dots=ss(A("DT",3),A("DT",3)+2.f,t);
   c=cam(mix(V(480,540,320),V(470,520,300),u),V(340,0,-10),1000,.00015f,1.f);
  }
  if(sc.era==3){for(int k=0;k<18;k++){float x=40+k*14;wd.torch(V(x,0,(k%2?-1:1)*11.5f));}}
  S.aim(c.from,c.at,c.width);
  V ls=LK.sun;if(ls.y<.08f)ls=unit(V(ls.x,.08f,ls.z));
  S.light(ls,c.lightAt,c.lightW,8192);
  S.focusP=c.fP;S.focusN=c.fN;
  sc.cam=c.from;
  wd.build();
  float tc=sc.tCrowd;
  if(sc.era==0){
   wd.crowd(16,STREET_END+30,1300,700,sc.crowd);
   wd.caravan(260,6,1.1f,-3.5f,30);wd.caravan(420,5,1.f,4.f,60);
   if(shot=="oxen")wd.caravan(300,14,1.05f,-1.f,90);
   wd.cart(V(95+1.3f*tc,0,6.f),0,1.3f*tc,5);wd.cart(V(380-1.2f*tc,0,-6.f),PI,1.2f*tc,9);wd.cart(V(560+1.25f*tc,0,5.f),0,1.25f*tc,13);
   for(int k=0;k<6;k++)wd.gemStall(V(40+k*85,0,(k%2?1:-1)*10.8f),0,k);
   wd.gemStall(V(704.2f,0,-11.f),0,9);wd.gemStall(V(712.f,0,9.5f),0,15);wd.gemStall(V(724.f,0,-10.f),0,17);wd.cart(V(700-1.1f*tc,0,-3.f),PI,1.1f*tc,21);wd.gemStall(V(203.f,0,-10.6f),0,11);
   wd.elephant(V(520-.9f*tc,0,2.f),PI,World::gait(.9f*tc)*.7f,3,true,false);
   for(int k=0;k<3;k++)wd.horse(V(150+k*4+1.6f*tc,0,-8.f+k*1.3f),0,World::gait(1.6f*tc)+k,k,true);
  }else if(sc.era==1){
   float d=.55f*t+A("C0",0);V cp(258+d,0,0);
   wd.chariot(cp,d);
   for(int k=0;k<70;k++)for(float s:{-1.f,1.f}){float x=cp.x+6+k*.85f;float z=s*(1.4f+2.f*(k*.85f/60.f))+(H(k)-.5f)*.4f;
    wd.person(V(x,.02f,z),0.f,World::gait(d)+k,900+k+(s>0?100:0),.6f,1,0);}
   wd.crowd(16,STREET_END-60,600,1700,1);
  }else if(sc.era==2){
   // the news arrives: a rider gallops in and stops; the market slows to a halt and turns toward him
   float R2=A("R",2.6f);float uu=sat(t/R2);float rx=370+22*(1-sq(1-uu));V rp(rx,0,-4.5f);
   float tEff=t<R2?t:R2+(1-expf(-(t-R2)*1.8f))/1.8f;
   sc.tCrowd=tEff+A("T0",0);
   wd.horse(rp,0,World::gait(rx)*(.5f+.5f*(1-uu)),7,true);
   float stopped=ss(R2,R2+1.2f,t);
   for(int i=0;i<520;i++){unsigned k=2700+i*13;float kind=H(k);float z=mix(-12.f,12.f,H(k+1));
    float dir=kind<.6f?-1:1,speed=mix(.8f,1.4f,H(k+6));float L=320;float d=H(k+7)*L+dir*speed*sc.tCrowd;float x=200+frac(d/L)*L;
    if(abs(x-rx)<3&&abs(z+4.5f)<2)continue;
    float yaw=(dir<0?PI:0.f);V to=rp-V(x,0,z);float want=atan2f(-to.z,to.x);float dl=want-yaw;dl=atan2f(sinf(dl),cosf(dl));
    float look=clip(dl,-1.3f,1.3f)*stopped;
    wd.person(V(x,.02f,z),yaw+.5f*look*stopped,World::gait(abs(speed*sc.tCrowd))+i,i+2000,.72f*(1-stopped),H(k+8)<.12f?.72f:1,look*.6f);}
  }else if(sc.era==3){
   for(int k=0;k<14;k++){float x=95+k*8.5f+1.4f*t;wd.elephant(V(x,0,(k%2?.9f:-.9f)),0,World::gait(1.4f*t)*.8f+k,k,k%3==0,true);}
   for(int k=0;k<40;k++){float x=mix(60.f,200.f,H(k+5000));float z=(H(k+5100)<.5f?-1:1)*mix(6.f,11.f,H(k+5200));wd.person(V(x,.02f,z),(z<0?1:-1)*PI/2,1.57f,k+600,0,1,.5f*sin(t*.3f+k));}
  }else if(sc.era==4){
   for(int k=0;k<160;k++){float x=mix(30.f,290.f,H(k+6000));float z=(H(k+6100)<.5f?-1:1)*mix(3.f,12.f,H(k+6200));
    wd.person(V(x,.02f,z),.3f+(H(k+6300)-.5f)*.8f,1.57f,k+700,0,H(k+6400)<.15f?.72f:1,.25f*sin(t*.4f+k));}
  }else if(sc.era==5){
   wd.crowd(16,STREET_END-60,900,700,sc.crowd);
  }
  if(sc.era==5){
   for(int b=0;b<26;b++){float tb=mix(.08f,.8f,H(b+8000));float life=ss(tb,tb+.04f,sc.sack)*(1-ss(tb+.16f,tb+.3f,sc.sack));if(life<=0)continue;
    float x=mix(40.f,620.f,H(b+8100)),z=(H(b+8200)<.5f?-1:1)*mix(28.f,70.f,H(b+8300));
    wd.at(V(x,0,z));
    for(int k=0;k<34;k++){float q=frac(k/34.f+t*.18f+H(b*50+k)*.03f);V sp(9*q*q+1.5f*sin(k*1.7f+t*.4f),1.5f+30*q,4*q*q+1.2f*cos(k*2.3f));
     float r=(.8f+3.2f*q)*life*(.7f+.6f*H(b*90+k));
     wd.ball(sp,V(r,r*.8f,r),mix(V(.16f,.15f,.14f),V(.42f,.41f,.4f),q)*(.85f+.3f*H(b*70+k)),SMOKE,8);}
    wd.ball(V(0,1.2f,0),V(2.2f*life,1.2f*life,2.2f*life),col(0xff7a2a),GLOW,8);torches.push_back(wd.world(V(0,2,0)));
   }
  }
  if(sc.era==6){
   V tg=V(mix(272.f,250.f,max(0.f,sc.tiger)),0,mix(5.f,-2.f,max(0.f,sc.tiger)));
   for(int i=0;i<2600;i++){float x=mix(20.f,STREET_END-60,H(i+11000)),z=mix(-13.f,13.f,H(i+11100));
    float hh=mix(.4f,1.2f,H(i+11200));V base(x,0,z);
    float wind=.12f*sin(t*1.6f+x*.25f+z*.4f);
    V bend(wind,0,0);
    if(sc.tiger>=0){V d=base-tg;d.y=0;float dd=length(d);if(dd<2.5f)bend=bend+unit(d)*(1.1f*(1-dd/2.5f));}
    wd.at(base,H(i+11300)*TAU);
    for(int b=0;b<3;b++){V off((b-1)*.08f,0,(b%2)*.06f);
     S.pipe(3,4,[&](float q){return Point{wd.world(off+V(0,hh*q,0))+bend*(q*q*hh),mix(col(0x7b7a3a),col(0xc9b46a),q),.04f*(1-q)+.005f,GRASS};});}
   }
  }
  if(sc.dots>0){for(int k=0;k<36;k++){float q=k/36.f;if(q>sc.dots)break;float zq=-45-1300*q,xq=330-60*q;V p=V(xq,World::ground(xq,zq)+6,zq);
    wd.at(p);wd.ball(V(0),V(5.f+7*q),col(0xffb02e),GLOW,8);}}
  S.resolve([&](int k,V p,V N,V E,Film a){
   V cc=a.c;
   float shade=S.shade(p,.05f,1.4f);
   V Rf=reflect(-E,N);
   if(a.tag==GLOW)return cc*2.2f;
   if(a.tag==EARTH){float hgt=p.y;cc=mix(earth,earthDk,sat(.5f+.6f*fbm(p.x*.08f,p.z*.08f,3)));
    cc=mix(cc,col(0x8f8461),ss(2.f,12.f,hgt)*.55f);cc=mix(cc,col(0x77864a),ss(70.f,35.f,World::riverD(p.x,p.z))*.75f*(.7f+.3f*fbm(p.x*.1f,p.z*.1f,2)));
    cc=mix(cc,col(0x6f7a46),.25f*ss(.2f,.6f,fbm(p.x*.05f,p.z*.05f,3))*ss(1.f,6.f,hgt));
    if(abs(p.z)<14&&p.x>12&&p.x<STREET_END-30){float e=min(frac(p.x*.45f+.5f*floorf(p.z*.6f)),frac(p.z*.6f));cc*=.95f-.1f*ss(.07f,.02f,e);
     if(sc.era==6)cc=mix(cc,col(0x8a8a4e),.35f*ss(.3f,.7f,fbm(p.x*.3f,p.z*.3f,3)));}}
   if(a.tag==ROCK){cc*=.82f+.3f*fbm3(p*.35f,4);cc*=1-.25f*ss(.3f,.8f,fbm(p.x*.7f+p.y*.2f,p.y*1.6f,3))*sat(.6f-N.y);}
   if(a.tag==GRANITE||a.tag==WALL){cc*=.88f+.18f*fbm3(p*1.1f,4)+.06f*(randf(unsigned(p.x*40)*7+unsigned(p.y*40)*13+unsigned(p.z*40))-.5f);
    cc*=1-.18f*ss(2.f,0.f,p.y-World::ground(p.x,p.z));
    if(sc.era>=5)cc*=1-.25f*ss(.55f,.8f,fbm3(p*.5f,3));}
   if(a.tag==TOWER){cc*=.86f+.2f*fbm3(p*.8f,4);cc*=1-.22f*ss(.4f,.9f,fbm(p.x*.4f+p.z*.4f,p.y*.9f,3));}
   if(a.tag==PLASTER)cc*=.92f+.1f*fbm3(p*2.f,3);
   if(a.tag==LEAF)cc*=.8f+.35f*fbm3(p*1.6f,3);
   if(a.tag==WATER){V sk=skyC(V(Rf.x,abs(Rf.y),Rf.z));float fr=.08f+.9f*powf(1-sat(dot(N,E)),5.f);
    float rip=.04f*fbm(p.x*.3f+t*.2f,p.z*.9f,3);return mix(col(0x3c5a4e)*.6f*(1-.8f*LK.night),sk*V(.85f,.9f,.9f),sat(fr+.3f+rip));}
   float ao=1-.8f*S.occlusion(k,N,1.2f);
   float n=sat(dot(N,LK.sun));
   V key=LK.key*(n*shade);
   V fill=LK.fill*(.65f+.35f*sat(N.y))+V(.12f,.09f,.06f)*sat(-N.y+.2f)*(1-LK.night);
   V out=cc*(key+fill);
   for(V tp:torches){V d=tp-p;float dd=norm2(d);out+=cc*V(1.f,.62f,.3f)*(10.f/(1+dd))*sat(dot(N,d*(1/sqrtf(dd+1e-4f)))*.8f+.2f);}
   if(a.tag==SMOKE)out=mix(cc*(.5f+.5f*(key.x+fill.x)),LK.hazeC,.2f);
   float shiny=a.tag==ENAMEL?.3f:a.tag==GEM?2.5f:a.tag==DARK?0.f:.012f;
   float gl=a.tag==GEM?20.f:60.f;
   out+=V(1.f,.9f,.75f)*(shiny*shade*powf(sat(dot(Rf,LK.sun)),gl))*(1-LK.night*.7f);
   if(a.tag==GEM){out+=cc*.25f;float g=noise3(p*260.f+V(t*2.3f,t*1.7f,0));out+=V(1.4f,1.35f,1.25f)*(2.2f*ss(.42f,.75f,g));}
   if(a.tag==WALL)out=mix(out,col(0xffb02e)*1.6f,.75f*sc.wallGlow);
   out*=ao;
   float d=S.z[k];
   float hz=1-expf(-max(0.f,d-25.f)*c.haze*LK.haze);
   return mix(out,LK.hazeC*.95f,hz*.9f);
  },[&](V d){return skyC(d);});
  S.print(0,c.ap,11.f,.12f,.008f,.38f,1.1f).write(.0039f,f0+fi);
 }
 return 0;
}
