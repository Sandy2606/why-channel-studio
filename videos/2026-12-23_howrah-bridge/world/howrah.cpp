// WHY? "Why is there no pillar under Howrah Bridge?" · the Howrah world (RECONSTRUCTION)
// Built on the C++ 3D Styles engine of #612 "Tilt-shift time-lapse photography" (lens.hpp rasteriser, shadow map,
// occlusion, Kit builders, tilted-focal-plane print) with the mirror-camera water of the River Valley clip (#615 idea).
// Original engine Copyright (c) 2026 petergpt and contributors, MIT (see LICENSE).
// WHY? work: ONE world of the Hooghly crossing between Howrah (west, -x) and Calcutta (east, +x), river flowing south (-z),
// in three states that are parameters of the same world: era 0 = 1900 (Bradford Leslie's 1874 pontoon bridge: 1528 ft between
// abutments, 48 ft roadway + two 7 ft footways, pontoons 160 x 10 ft, three 160 ft bowstring shore spans at each end, a 200 ft
// centre section floated out for ships), era 1 = 1936-43 construction (towers, anchor arms built first, cantilever arms advancing
// panel by panel, the two 86 m halves of the suspended span advancing from the arm tips and joined), era 3 = today.
// New bridge geometry (Wikipedia/BBJ/The Constructor): towers 85 m, anchor arms 99 m, cantilever arms 142 m, suspended span
// 172 m (2 x 86 m), 457 m between towers, 705 m total; K-trusses in the anchor and cantilever arms, N-truss in the suspended span.
// Stability: all permanent geometry comes from fixed world bounds and fixed seeds; fine meshes near the camera are snapped to a
// world grid; rivets fade in by size with distance (no popping); the shadow map covers a fixed region per shot.
// Usage: ./howrah SHOT W H FIRST COUNT FPS [key=value ...]  > rgb24 frames
#include "town.hpp"
#include <map>
enum{WATER=40,EARTH,STEEL,ST_T,ST_A,ST_C,ST_S,GLOW,SMOKE,WOOD,LEAF,BRICK,BLDG,DECK,HULL,CONC,GHOST,MUD,CLOTH2};
const V steelC=col(0x9aa2a2),steelDk=col(0x6f7878),brickC=col(0xa4452f),stuccoW=col(0xe8dfcc),stuccoY=col(0xd9c49a),
 teakW=col(0x5a3a22),concC=col(0xb7b0a2),earthC=col(0x8c7a5e),grassC=col(0x6f7c45),hullC=col(0x1c1d1f),funnelC=col(0xc9a25a),
 amber=col(0xffb224),sack=col(0x9b7a52),oxW=col(0xd8d0c2),brassC=col(0xc99a45),cream2=col(0xf1e6cf);
const float BANK=215.f,OLDZ=-70.f,TOWX=228.5f,ANCX=327.5f,TIPX=86.5f,ENDX=352.f,PLANE=11.6f;
struct Look{V sun,key,fill,skyHor,skyZen,hazeC;float haze,night;};
static Look LK;
static float A_NEAR=9.f;
static V skyC(V d){V s=mix(LK.skyHor,LK.skyZen,ss(-.02f,.55f,d.y));return s+LK.key*.22f*powf(sat(dot(d,LK.sun)),20.f)*(1-LK.night);}
static float H(unsigned a){return randf(a*2654435761u+97);}
struct ShipS{V p;float yaw,speed,len;};
std::vector<ShipS> ships;
std::vector<V> lamps;
struct Scene{
 int era=3;
 float tow=1,anc=1,can=1,sus=1;   // construction progress
 float demo=0,anchorGlow=0,xr=0,hlC=0,hlS=0,hlT=0;
 float open=0;                     // pontoon centre section floated out (0..1)
 float t=0,tCrowd=0;
 V cam=V(0,100,0);
 float trainX=-9999;
 bool mirror=false;
};
static float yb(float x){return 10.6f+1.4f*(1-sq(x/ENDX));}
static float depth(float ax){
 if(ax<=TIPX)return 22.f+6.f*(1-sq(ax/TIPX));
 if(ax<=TOWX)return mix(22.f,75.5f,powf((ax-TIPX)/(TOWX-TIPX),1.35f));
 if(ax<=ANCX)return mix(75.5f,15.f,powf((ax-TOWX)/(ANCX-TOWX),.8f));
 return 6.f;
}
static float yt(float x){return yb(x)+depth(abs(x));}
struct World:Kit{
 Scene sc;
 void at(V c,float yaw=0){center=c;R=Axes{}.turn(Y,yaw);}
 void box(V p,V w,V c,int mat=PLASTER){
  V wc=world(p);float dc=max(0.f,length(wc-sc.cam)-length(w));const float M=clip(dc*.3f,.5f,7.f);int nx=min(60,max(1,int(ceilf(w.x/M)))),ny=min(60,max(1,int(ceilf(w.y/M)))),nz=min(60,max(1,int(ceilf(w.z/M))));
  if(nx*ny*nz==1){Kit::box(p,w,c,mat);return;}
  V hw(w.x/nx,w.y/ny,w.z/nz);
  for(int i=0;i<nx;i++)for(int j=0;j<ny;j++)for(int k=0;k<nz;k++){
   bool sx0=i==0,sx1=i==nx-1,sy0=j==0,sy1=j==ny-1,sz0=k==0,sz1=k==nz-1;
   if(!(sx0||sx1||sy0||sy1||sz0||sz1))continue;
   V q=p+V(-w.x+hw.x*(2*i+1),-w.y+hw.y*(2*j+1),-w.z+hw.z*(2*k+1));
   if(sx1)Kit::rect(q+X*hw.x,Y*hw.y,Z*hw.z,c,mat);if(sx0)Kit::rect(q-X*hw.x,Y*hw.y,Z*hw.z,c,mat);
   if(sy1)Kit::rect(q+Y*hw.y,X*hw.x,Z*hw.z,c,mat);if(sy0)Kit::rect(q-Y*hw.y,X*hw.x,Z*hw.z,c,mat);
   if(sz1)Kit::rect(q+Z*hw.z,X*hw.x,Y*hw.y,c,mat);if(sz0)Kit::rect(q-Z*hw.z,X*hw.x,Y*hw.y,c,mat);}
 }
 void rect(V p,V x,V y,V c,int mat=PLASTER){
  V wc=world(p);float dc=max(0.f,length(wc-sc.cam)-length(x)-length(y));const float M=clip(dc*.3f,.5f,7.f);int nx=min(60,max(1,int(ceilf(length(x)/M)))),ny=min(60,max(1,int(ceilf(length(y)/M))));
  for(int i=0;i<nx;i++)for(int j=0;j<ny;j++)Kit::rect(p+x*((2*i+1.f)/nx-1)+y*((2*j+1.f)/ny-1),x*(1.f/nx),y*(1.f/ny),c,mat);
 }
 void id(){center=V(0);R=Axes{};}
 static float bankX(float z){return BANK+4.f*sin(z*.013f)+2.5f*sin(z*.041f+1.f);}
 static float ground(float x,float z){
  float b=bankX(z),ax=abs(x);
  if(ax<b)return -3.f;
  return mix(-1.f,4.f,ss(b,b+11.f,ax))+.15f*fbm(x*.05f,z*.05f,2);
 }
 // ---------- land and water
 void land(){
  S.cast=false;
  for(int side:{-1,1}){
   S.mesh(60,90,[&](float u,float v){float x=side*mix(BANK-12,1800.f,u),z=mix(-1800.f,1800.f,v);V p(x,ground(x,z),z);return Point{p,earthC,p,EARTH};});
   S.mesh(70,160,[&](float u,float v){float x=side*mix(BANK-12,BANK+60,u),z=mix(-500.f,500.f,v);V p(x,ground(x,z)+.01f,z);return Point{p,earthC,p,EARTH};});
  }
  // water: coarse plus a fine patch snapped to a world grid near a low camera (big triangles behind the lens are dropped)
  if(!sc.mirror)S.mesh(40,120,[&](float u,float v){float x=mix(-BANK-8,BANK+8,u),z=mix(-2400.f,2400.f,v);V p(x,0,z);return Point{p,V(.2f),p,WATER};});
  if(sc.cam.y<60&&!sc.mirror){float cx=floorf(sc.cam.x/20)*20,cz=floorf(sc.cam.z/20)*20;
   S.mesh(120,120,[&](float u,float v){float x=clip(cx+mix(-240.f,240.f,u),-BANK-8,BANK+8),z=cz+mix(-240.f,240.f,v);V p(x,.001f,z);return Point{p,V(.2f),p,WATER};});
   {float fx=floorf(sc.cam.x/4)*4,fz=floorf(sc.cam.z/4)*4;S.mesh(100,100,[&](float u,float v){float x=clip(fx+mix(-40.f,40.f,u),-BANK-8,BANK+8),z=fz+mix(-40.f,40.f,v);V p(x,.002f,z);return Point{p,V(.2f),p,WATER};});}
   for(int side:{-1,1}){S.mesh(150,150,[&](float u,float v){float x=cx+mix(-150.f,150.f,u),z=cz+mix(-150.f,150.f,v);x=side>0?max(x,BANK-12):min(x,-BANK+12);
    V p(x,ground(x,z)+.02f,z);return Point{p,earthC,p,EARTH};});}
  }
  S.cast=true;
 }
 void ghat(float x,float z,int side,int n){ // stone steps into the river
  for(int k=0;k<n;k++){id();float xx=x-side*k*1.4f;box(V(xx,-1.2f+k*.55f,z),V(.7f,.28f,9.f),concC*(.95f-.03f*k),CONC);}
 }
 void tree(V p,int i,float s=1){
  at(p);rod(V(0),Y*(3.2f*s),.3f*s,teakW,WOOD);
  for(int j=0;j<12;j++){V b(H(i*40+j)*2-1,H(i*40+j+13)*2-1,H(i*40+j+27)*2-1);b=unit(b);
   V c=mix(col(0x2f4a26),col(0x6f8a3a),sat(.45f+.5f*b.y+.25f*(H(i*9+j)*2-1)));
   ball(Y*(4.f*s)+b*V(2.6f,1.4f,2.6f)*s,V(mix(1.f,1.6f,H(i*5+j))*s),c,LEAF,9);}
 }
 void palm(V p,int i){
  at(p,i*1.3f);
  S.pipe(10,6,[&](float u){return Point{world(V(.6f*u*u,11.f*u,0)),teakW,.25f-.09f*u,WOOD};});
  for(int k=0;k<9;k++){float a=k*TAU/9;V dir(cos(a),0,sin(a));
   S.pipe(8,4,[&](float u){return Point{world(V(.6f,11.f,0)+dir*(3.2f*u)+Y*(.8f*u-2.3f*u*u)),col(0x4f7f30),.18f*(1-u)+.02f,LEAF};});}
 }
 // ---------- buildings
 void block(V p,V hs,V c,int seed,int roof=0){
  id();box(p+Y*hs.y,hs,c,BLDG);
  box(p+Y*(2*hs.y+.4f),V(hs.x+.25f,.4f,hs.z+.25f),c*.9f,BLDG);
  if(roof==1){for(int k=0;k<3;k++)box(p+V((k-1)*hs.x*.55f,2*hs.y+1.5f,0),V(hs.x*.2f,1.1f,hs.z*.9f),col(0x7a3a2a),CONC);}
  if(H(seed)<.3f)box(p+V(hs.x*.3f,2*hs.y+1.6f,hs.z*.2f),V(1.2f,1.2f,1.2f),c*.8f,BLDG);
 }
 void colonnade(V p,float len,float hgt,V c,int seed){   // colonial river-front building (Strand), as seen in the 1905 postcard
  id();box(p+V(0,hgt*.5f,0),V(6,hgt*.5f,len*.5f),c,BLDG);
  int n=int(len/4.2f);for(int k=0;k<n;k++){float z=p.z-len*.5f+2.1f+k*4.2f;rod(V(p.x-6.6f,0,z),V(p.x-6.6f,hgt*.8f,z),.45f,stuccoW,CONC,10);}
  box(p+V(-6.6f,hgt*.82f,0),V(.9f,.6f,len*.5f),stuccoW,CONC);
  box(p+V(0,hgt+.6f,0),V(6.4f,.6f,len*.5f+.3f),stuccoW*.95f,CONC);
  if(seed%2==0){at(p+V(0,hgt+1.2f,0));ball(V(0),V(4.f,3.f,4.f),stuccoW,CONC,12);}
 }
 void chimney(V p,float h){id();rod(p,p+Y*h,1.6f,brickC*.85f,BRICK,10);rod(p+Y*(h-.5f),p+Y*h,1.9f,coal,BRICK,10);}
 void calcutta(){
  // the Strand: colonial frontage behind the ghats, then the city
  float x0=bankX(0)+16;
  for(int i=0;i<9;i++){float z=-420+i*95+H(i)*20;colonnade(V(x0+8,4,z),mix(50.f,80.f,H(i+3)),mix(12.f,18.f,H(i+5)),i%3?stuccoW:stuccoY,i);}
  chimney(V(x0+40,4,-150),34);
  for(int i=0;i<520;i++){float x=mix(x0+28,1500.f,sq(H(i*3+1))),z=mix(-1500.f,1500.f,H(i*3+2));if(abs(z)<14&&x<480)continue;
   float hgt=mix(7.f,18.f,H(i*3+3));if(sc.era==3&&H(i*7)<.18f)hgt*=mix(1.6f,3.2f,H(i*9));
   V c=mix(stuccoY,stuccoW,H(i*5))*(.85f+.15f*H(i*11));if(H(i*13)<.25f)c=mix(c,brickC,.5f);
   block(V(x,4,z),V(mix(6.f,14.f,H(i*17)),hgt*.5f,mix(6.f,14.f,H(i*19))),c,i,i%4==0);}
 }
 void howrahSide(){
  // warehouses, sheds and chimneys of industrial Howrah; the 1905 station building only from era 1 on
  for(int i=0;i<380;i++){float x=-mix(BANK+40,1500.f,sq(H(i*3+501))),z=mix(-1500.f,1500.f,H(i*3+502));
   if(x>-700&&z<-80&&z>-260)continue;          // station yard
   if(abs(z-OLDZ)<14&&x>-450)continue;if(abs(z)<14&&x>-480)continue;
   float hgt=mix(6.f,14.f,H(i*3+503));if(sc.era==3&&H(i*7+1)<.12f)hgt*=2.2f;
   V c=H(i*13+5)<.5f?mix(brickC,stuccoY,.3f*H(i)):mix(stuccoY,stuccoW,H(i*5+2));
   block(V(x,4,z),V(mix(7.f,16.f,H(i*17+5)),hgt*.5f,mix(7.f,16.f,H(i*19+5))),c,i+500,i%3==0);}
  chimney(V(-420,4,160),40);chimney(V(-610,4,60),36);
 }
 void pyramid(V c,float hw,float h,V col_,int tag){
  V t=c+Y*h;V q[4]={c+V(-hw,0,-hw),c+V(hw,0,-hw),c+V(hw,0,hw),c+V(-hw,0,hw)};
  for(int i=0;i<4;i++){V a=q[i],b=q[(i+1)%4];S.triangle(Point{a,col_,a,tag},Point{b,col_,b,tag},Point{t,col_,t,tag});}
 }
 void train(float xFront,float z,int seed){   // steam locomotive and carriages (period type), facing east
  float x=xFront;id();
  rod(V(x-2,6.8f,z),V(x-9,6.8f,z),1.3f,coal,ENAMEL,14);                       // boiler
  rod(V(x-3,8.0f,z),V(x-3,9.8f,z),.45f,coal,ENAMEL,10);rod(V(x-3,9.6f,z),V(x-3,10.f,z),.6f,coal,ENAMEL,10);   // chimney
  box(V(x-11,7.6f,z),V(2,2.1f,1.5f),col(0x2c3a2e),ENAMEL);box(V(x-11,9.8f,z),V(2.3f,.15f,1.7f),coal,ENAMEL);   // cab
  box(V(x-5.5f,5.2f,z),V(5.8f,.4f,1.5f),coal,ENAMEL);box(V(x-.2f,5.4f,z),V(.2f,.6f,1.6f),col(0x9a2a1e),ENAMEL);
  for(int k=0;k<3;k++)for(float s:{-1.f,1.f}){hoop(V(x-4-k*2.4f,5.f,z+s*1.4f),X*.95f,Y*.95f,.12f,coal,ENAMEL);}
  box(V(x-16,6.5f,z),V(3,1.6f,1.4f),coal,ENAMEL);   // tender
  for(int c=0;c<6;c++){float cx=x-24-c*15.5f;box(V(cx,7.f,z),V(7.3f,2.f,1.45f),c%2?col(0x5a2a20):col(0x63301f),WOOD);
   box(V(cx,9.1f,z),V(7.4f,.25f,1.55f),col(0x3a3a38),ENAMEL);
   for(int k=0;k<8;k++)for(float s:{-1.f,1.f})rect(V(cx-6+k*1.7f,7.5f,z+s*1.46f),X*.5f,Y*.55f,col(0x2a2218),WOOD);
   for(float s:{-1.f,1.f})for(float dx:{-5.f,5.f})hoop(V(cx+dx,4.9f,z+s*1.3f),X*.45f,Y*.45f,.08f,coal,ENAMEL);}
  if(!sc.mirror)for(int k=0;k<18;k++){float q=frac(k/18.f+sc.t*.35f+H(seed*30+k)*.04f);V sp=V(x-3-6*q,10+7*q,1.8f*sin(k*1.9f+sc.t));
   float r=(.6f+2.4f*q)*(1-q*.4f);at(V(0));ball(sp,V(r,r*.85f,r),mix(V(.85f),V(.6f),q),SMOKE,8);}
 }
 void station(){
  // Howrah terminus: tracks run east-west and end facing the river; platforms under iron train sheds
  float xb=-268;
  for(int k=0;k<8;k++){float z=-100-k*18;
   id();box(V(-480,4.45f,z+4.5f),V(212,.45f,2.6f),col(0x9a8e7a),DECK);   // platform
   for(float dz:{-1.f,1.f})box(V(-480,4.05f,z+dz*.75f-3.5f),V(212,.06f,.06f),iron,IRON);
   box(V(xb-1,4.6f,z-3.5f),V(.5f,.6f,1.2f),col(0x7a2a20),CONC);   // buffer stop
  }
  for(int b=0;b<4;b++){float z=-113-b*36;   // shed roofs: pitched iron on columns, a ridge skylight
   for(int k=0;k<22;k++){float x=xb-8-k*18;id();for(float dz:{-17.f,17.f}){rod(V(x,4.9f,z+dz),V(x,13,z+dz),.22f,iron,IRON,6);}
    rod(V(x,13,z-17),V(x,16.2f,z),.16f,iron,IRON,4);rod(V(x,13,z+17),V(x,16.2f,z),.16f,iron,IRON,4);rod(V(x,13,z-17),V(x,13,z+17),.12f,iron,IRON,4);}
   id();rect(V(-468,14.6f,z-8.6f),X*200,unit(V(0,3.2f,8.6f))*9.2f,col(0x6a6d69),IRON);
   rect(V(-468,14.6f,z+8.6f),X*200,unit(V(0,3.2f,-8.6f))*9.2f,col(0x737672),IRON);
   rect(V(-468,16.25f,z),X*200,Z*1.6f,col(0x9da19c),IRON);   // ridge skylight (glazed, not glowing)
  }
  if(sc.era>=1){   // the 1905 red-brick building with its towers (not in 1900)
   id();box(V(xb+8,14,-176),V(7,10,82),brickC,BRICK);
   for(int k=0;k<6;k++){float z=-246+k*28;id();box(V(xb+8,29,z),V(5,5,5),brickC*.95f,BRICK);pyramid(V(xb+8,34,z),5.4f,6,col(0x6a3428),CONC);}
  }else{   // 1900: low concourse sheds south of the exit, leaving the way to the bridge open
   for(int k=0;k<4;k++){id();box(V(xb+7,7,-150-k*26),V(5,3,11),mix(stuccoY,brickC,.35f),BLDG);pyramid(V(xb+7,10,-150-k*26),5.5f,0.01f,col(0x6a3428),CONC);}
  }
 }
 // ---------- 1874 pontoon bridge
 void pontoon(V p){id();box(p+Y*(-.4f),V(1.5f,1.3f,24.4f),col(0x2b2f31),HULL);box(p+Y*1.f,V(1.55f,.12f,24.4f),col(0x4a4f50),HULL);}
 void bowstring(float x0,float x1,float y0,float y1,float z){
  int n=14;
  for(int k=0;k<n;k++){float u0=k/float(n),u1=(k+1)/float(n);
   V b0(mix(x0,x1,u0),mix(y0,y1,u0),z),b1(mix(x0,x1,u1),mix(y0,y1,u1),z);
   V t0=b0+Y*(.3f+6.f*sinf(PI*u0)),t1=b1+Y*(.3f+6.f*sinf(PI*u1));
   rod(b0,b1,.28f,steelC*.9f,STEEL,6);rod(t0,t1,.32f,steelC*.9f,STEEL,6);rod(b1,t1,.12f,steelC*.85f,STEEL,4);
   rod(b0,t1,.08f,steelC*.8f,STEEL,4);rod(t0,b1,.08f,steelC*.8f,STEEL,4);}
 }
 void oldBridge(){
  float z=OLDZ,halfW=9.45f;
  float shore=146.3f;   // three 160 ft bowstring spans each end
  float xa=-233,xf0=xa+shore,xf1=-xf0,xb=233;
  float yd=2.6f;   // floating deck level above water
  float gap=30.5f; // half of the 200 ft removable section
  float off=-sc.open*72.f;   // floated out downstream (south)
  id();
  for(int side:{-1,1}){
   float x0=side<0?xa:xb,x1=side<0?xf0:xf1;
   for(int s=0;s<3;s++){float a=mix(x0,x1,s/3.f),b=mix(x0,x1,(s+1)/3.f);float y0=mix(5.f,yd,s/3.f),y1=mix(5.f,yd,(s+1)/3.f);
    for(float zz:{z-7.6f,z+7.6f})bowstring(a,b,y0,y1,zz);
    box(V((a+b)*.5f,(y0+y1)*.5f-.2f,z),V(abs(b-a)*.5f,.25f,halfW),col(0x6e5a44),DECK);
    if(s>0)pontoon(V(a,0,z));for(int q=1;q<5;q++)pontoon(V(mix(a,b,q/5.f),0,z));}
   pontoon(V(x1,0,z));
  }
  // floating deck from xf0 to xf1 with the centre section removable
  auto deck=[&](float a,float b,float dz){
   id();box(V((a+b)*.5f,yd,z+dz),V((b-a)*.5f,.25f,halfW),col(0x6e5a44),DECK);
   for(float zz:{-halfW,halfW}){int n=int((b-a)/2.2f);
    for(int k=0;k<=n;k++){float x=mix(a,b,k/float(n));rod(V(x,yd,z+dz+zz),V(x,yd+1.25f,z+dz+zz),.06f,iron,IRON,4);}
    rod(V(a,yd+1.25f,z+dz+zz),V(b,yd+1.25f,z+dz+zz),.08f,iron,IRON,4);
    for(int k=0;k<n;k++){float x0=mix(a,b,k/float(n)),x1=mix(a,b,(k+1)/float(n));rod(V(x0,yd+.1f,z+dz+zz),V(x1,yd+1.2f,z+dz+zz),.03f,iron,IRON,4);}}
   for(float x=a+6;x<b-3;x+=24){for(float zz:{-halfW+.6f,halfW-.6f}){id();rod(V(x,yd,z+dz+zz),V(x,yd+5.5f,z+dz+zz),.1f,iron,IRON,6);
    at(V(x,yd+5.8f,z+dz+zz));ball(V(0),V(.35f,.45f,.35f),col(0xfff0c0),GLOW,6);}}
  };
  deck(xf0,-gap,0);deck(gap,xf1,0);
  for(int k=0;k<11;k++){float x=mix(xf0,-gap,(k+.5f)/11);pontoon(V(x,0,z));pontoon(V(-x,0,z));}
  deck(-gap,gap,off);
  for(int k=0;k<6;k++)pontoon(V(mix(-gap,gap,(k+.5f)/6),0,z+off));
  // abutments
  for(int side:{-1,1}){id();box(V(side*238,2.5f,z),V(6,3,12),concC,CONC);}
 }
 // ---------- the new bridge
 V gussetC=steelC*.95f;
 void member(V a,V b,float r,int tag,float f,int sides=8){
  if(f<=0)return;V e=mix(a,b,min(1.f,f));id();rod(a,e,r,steelC,tag,sides);
  // rivets: only near the camera, growing in by distance so they never pop
  if(f>=1&&!sc.mirror){V m=(a+b)*.5f;float d=length(m-sc.cam)-length(b-a)*.5f;float fade=ss(46.f,30.f,d);
   if(fade>0){V dir=unit(b-a);V u=unit(cross(dir,abs(dir.y)>.9f?X:Y)),w=cross(dir,u);float L=length(b-a);int n=int(L/.42f);
    for(int k=1;k<n;k++){V q=a+dir*(k*.42f);for(float s:{-1.f,1.f}){V o=q+u*(r*.98f)+w*(s*r*.5f);
     S.oval(o,V(.05f*fade),steelC*.9f,tag,Axes{},4);}}}}
 }
 float prog(float p,int N,int k,int m){if(p>=.999f)return 1;return clip((p*N-k-m*.16f)/.36f,0,1);}   // member m of panel k appears in order
 void panel(float xa,float xb,float z,int tag,float p,int N,int k,bool ktype,bool towerSide){
  float ya=yb(xa),yb2=yb(xb),ta=yt(xa),tb=yt(xb);
  V A(xa,ya,z),B(xb,yb2,z),At(xa,ta,z),Bt(xb,tb,z);
  member(A,B,.95f,tag,prog(p,N,k,0),8);
  member(At,Bt,1.0f,tag,prog(p,N,k,1),8);
  if(!towerSide)member(B,Bt,.62f,tag,prog(p,N,k,2),6);
  V mid=(B+Bt)*.5f;
  if(ktype){member(mid,At,.45f,tag,prog(p,N,k,3),6);member(mid,A,.45f,tag,prog(p,N,k,4),6);}
  else member(At,B,.48f,tag,prog(p,N,k,3),6);
  // gusset plates at the finished node
  if(prog(p,N,k,4)>=1){id();for(float s:{-1.f,1.f}){rect(V(xb,yb2,z+s*1.0f),X*1.6f,Y*1.4f,gussetC,tag);rect(V(xb,tb,z+s*1.05f),X*1.6f,Y*1.4f,gussetC,tag);}}
 }
 void crossing(float xa,float xb,int tag,float f){   // floor beams, deck, top struts and lateral bracing between the two truss planes
  if(f<1)return;
  float y=yb(xb),t=yt(xb),ya=yb(xa),ta=yt(xa);
  id();rod(V(xb,y-.6f,-PLANE),V(xb,y-.6f,PLANE),.55f,steelDk,STEEL,6);
  box(V((xa+xb)*.5f,(y+ya)*.5f-.1f,0),V(abs(xb-xa)*.5f+.05f,.3f,10.8f),col(0x56565a),DECK);
  for(float s:{-1.f,1.f}){box(V((xa+xb)*.5f,(y+ya)*.5f+.05f,s*14.3f),V(abs(xb-xa)*.5f+.05f,.18f,2.3f),col(0x7c7a74),DECK);
   rod(V(xa,ya+1.2f,s*16.6f),V(xb,y+1.2f,s*16.6f),.07f,steelDk,STEEL,4);
   for(int k=0;k<4;k++){float x=mix(xa,xb,k/4.f);rod(V(x,yb(x)+.1f,s*16.6f),V(x,yb(x)+1.2f,s*16.6f),.05f,steelDk,STEEL,4);}}
  if(t-y>9){rod(V(xb,t-.4f,-PLANE),V(xb,t-.4f,PLANE),.42f,steelC,STEEL,6);
   rod(V(xa,ta-.4f,-PLANE),V(xb,t-.4f,PLANE),.18f,steelC,STEEL,4);rod(V(xa,ta-.4f,PLANE),V(xb,t-.4f,-PLANE),.18f,steelC,STEEL,4);
   for(float s:{-1.f,1.f})rod(V(xb,t-.4f,s*PLANE*.5f),V(xb,t-4.f,s*PLANE),.15f,steelC,STEEL,4);}
 }
 void tower(float x,float f){
  if(f<=0)return;float top=mix(6.f,yt(x),f);
  for(float z:{-PLANE,PLANE}){id();box(V(x,(6+top)*.5f,z),V(2.1f,(top-6)*.5f,1.25f),steelC,ST_T);
   for(float y=10;y<top-4;y+=7.f){rod(V(x-2.1f,y,z+1.3f),V(x+2.1f,y+7,z+1.3f),.12f,steelC,ST_T,4);rod(V(x+2.1f,y,z+1.3f),V(x-2.1f,y+7,z+1.3f),.12f,steelC,ST_T,4);}}
  for(float y:{28.f,44.f,60.f,76.f}){if(y>top)break;id();rod(V(x,y,-PLANE),V(x,y,PLANE),.6f,steelC,ST_T,6);
   if(y+16<top){rod(V(x,y,-PLANE),V(x,y+16,PLANE),.3f,steelC,ST_T,6);rod(V(x,y,PLANE),V(x,y+16,-PLANE),.3f,steelC,ST_T,6);}}
  if(f>=1){id();box(V(x,top+.8f,0),V(2.6f,.8f,PLANE+1.6f),steelC,ST_T);}
 }
 void newBridge(){
  for(int s:{-1,1}){
   float sx=float(s);
   id();box(V(sx*TOWX,2.5f,0),V(24,3.5f,15),concC,CONC);           // monolith (caisson top)
   box(V(sx*ANCX,3.5f,0),V(7,4.5f,17),concC*.95f,CONC);             // anchorage
   tower(sx*TOWX,sc.tow);
   for(float z:{-PLANE,PLANE}){
    for(int i=0;i<7;i++){float xa=sx*(ANCX-i*99.f/7),xb=sx*(ANCX-(i+1)*99.f/7);panel(xa,xb,z,ST_A,sc.anc,7,i,true,i==6);}
    for(int i=0;i<10;i++){float xa=sx*(TOWX-i*14.2f),xb=sx*(TOWX-(i+1)*14.2f);panel(xa,xb,z,ST_C,sc.can,10,i,true,false);}
    for(int i=0;i<6;i++){float xa=sx*(TIPX-.5f-i*86.f/6),xb=sx*(TIPX-.5f-(i+1)*86.f/6);panel(xa,xb,z,ST_S,sc.sus,6,i,false,false);}
    if(sc.anc>=1){float a=sx*ANCX,b=sx*ENDX;member(V(a,yb(a),z),V(b,yb(b),z),.8f,STEEL,1,8);member(V(a,yt(a),z),V(b,yt(b),z),.6f,STEEL,1,6);member(V(b,yb(b),z),V(b,yt(b),z),.5f,STEEL,1,6);}
   }
   for(int i=0;i<7;i++){float xa=sx*(ANCX-i*99.f/7),xb=sx*(ANCX-(i+1)*99.f/7);crossing(xa,xb,ST_A,prog(sc.anc,7,i,4));}
   for(int i=0;i<10;i++){float xa=sx*(TOWX-i*14.2f),xb=sx*(TOWX-(i+1)*14.2f);crossing(xa,xb,ST_C,prog(sc.can,10,i,4));}
   for(int i=0;i<6;i++){float xa=sx*(TIPX-.5f-i*86.f/6),xb=sx*(TIPX-.5f-(i+1)*86.f/6);crossing(xa,xb,ST_S,prog(sc.sus,6,i,4));}
   if(sc.anc>=1)crossing(sx*ANCX,sx*ENDX,STEEL,1);
   // approach road down to the ground
   if(sc.anc>=1){id();box(V(sx*(ENDX+40),(yb(ENDX)+4)*.5f-.3f,0),V(40,(yb(ENDX)-4)*.5f+.3f,16),concC*.9f,CONC);}
   // creeper crane at the working front during construction
   if(sc.era==1){float xf=-1;
    if(sc.can>0&&sc.can<1)xf=sx*(TOWX-floorf(sc.can*10)*14.2f);else if(sc.sus>0&&sc.sus<1)xf=sx*(TIPX-.5f-floorf(sc.sus*6)*86.f/6);
    if(xf!=-1){float y=yt(xf)+.5f;id();for(float z:{-PLANE,PLANE}){rod(V(xf,y,z),V(xf,y+12,z),.35f,col(0x3a3a36),IRON,6);
      rod(V(xf,y+12,z),V(xf-sx*14,y+6,z),.25f,col(0x3a3a36),IRON,6);rod(V(xf-sx*14,y+6,z),V(xf-sx*14,y-12+3*sin(sc.t),z),.05f,coal,IRON,4);
      box(V(xf-sx*14,y-13+3*sin(sc.t),z),V(3.5f,.4f,.4f),steelC,STEEL);}}}
  }
  // simplified balance demonstration: an amber outline of tower + cantilever arm tipping about the tower foot
  if(sc.demo>0){for(int s:{-1,1}){float sx=s,th=sx*.07f*sc.demo;V pv(sx*TOWX,6,0);
    auto rot=[&](V q){V d=q-pv;return pv+V(d.x*cosf(th)-d.y*sinf(th),d.x*sinf(th)+d.y*cosf(th),d.z);};
    float z=-PLANE-2.5f;id();
    rod(rot(V(sx*TOWX,6,z)),rot(V(sx*TOWX,yt(TOWX),z)),.55f,amber,GHOST,6);
    for(int i=0;i<10;i++){float a=sx*(TOWX-i*14.2f),b=sx*(TOWX-(i+1)*14.2f);
     rod(rot(V(a,yb(a),z)),rot(V(b,yb(b),z)),.45f,amber,GHOST,6);rod(rot(V(a,yt(a),z)),rot(V(b,yt(b),z)),.45f,amber,GHOST,6);}
    float b=sx*TIPX;rod(rot(V(b,yb(b),z)),rot(V(b,yt(b),z)),.45f,amber,GHOST,6);}}
  if(sc.anchorGlow>0){for(int s:{-1,1}){float sx=s;for(float z:{-PLANE,PLANE})for(int k=0;k<3;k++){float y=yb(ANCX)+16-k*5-4*frac(sc.t*.8f);
     id();V c(sx*ANCX,y,z);rod(c+V(-2.5f,2.5f,0),c,.35f,amber,GLOW,6);rod(c+V(2.5f,2.5f,0),c,.35f,amber,GLOW,6);}}}
 }
 // ---------- people, animals and vehicles (from the Hampi world)
 static float gait(float dist){return dist/1.1f*TAU;}
 void person(V p,float yaw,float phase,int i,float stride,float scale=1){
  if(!sc.mirror&&length(p-sc.cam)<A_NEAR)return;
  at(p,yaw);
  float hs=scale*mix(.92f,1.06f,H(i*977+31));R.x*=hs;R.y*=hs;R.z*=hs;
  bool woman=H(i*977+32)<.3f;
  V skins[]={col(0x8a5636),col(0x6e4128),col(0x9c6440),col(0x5a3420)};V skin=skins[i&3];
  V whites[]={col(0xefe7d6),col(0xe4d8c0),col(0xf3eee2),col(0xd9cbb0)};V white=whites[(i/3)&3];
  V saris[]={col(0x9e2b25),col(0x2e3f6e),col(0xc98a2a),col(0x3f6b3a),col(0x6b1f28),col(0xb5532d),col(0x7a5c8a)};
  V sari=saris[unsigned(i*5)%7];
  float a=sin(phase)*stride,bob=.03f*sq(a);
  V hip(0,.9f+bob,0);
  for(float s2:{-1.f,1.f}){V root=hip+Z*(.09f*s2);V knee=V(.16f*a*s2+.04f,.48f,.1f*s2);V foot=V(.3f*a*s2,.06f+.06f*max(0.f,s2*a),.1f*s2);
   S.pipe(1,6,[&](float u){return Point{world(mix(root,knee,u)),skin,.075f-.01f*u,PERSON};});
   S.pipe(1,6,[&](float u){return Point{world(mix(knee,foot,u)),skin,.062f-.02f*u,PERSON};});}
  V shoulder(0,1.4f+bob,0);
  if(woman){S.pipe(5,10,[&](float u){float r=mix(.2f,.3f,u*u);return Point{world(V(0,mix(1.0f,.06f,u)+bob,0)),sari*(1-.12f*u),r,CLOTH2};});
   ball(V(0,1.2f+bob,0),V(.15f,.24f,.19f),sari*.92f,CLOTH2,9);}
  else{S.pipe(4,10,[&](float u){float r=mix(.18f,.2f,u)+.03f*abs(a)*u;return Point{world(V(.03f*a*u,mix(.98f,.3f,u)+bob,0)),white*(1-.1f*u),r,CLOTH2};});
   ball(V(0,1.2f+bob,0),V(.13f,.25f,.19f),white,CLOTH2,10);}
  for(float s2:{-1.f,1.f}){V up=shoulder+Z*(.18f*s2);V el=up+V(-.16f*a*s2,-.28f,.04f*s2);V hd=el+V(.05f-.1f*a*s2,-.25f,0);
   S.pipe(1,6,[&](float u){return Point{world(mix(up,el,u)),skin,.058f-.012f*u,PERSON};});
   S.pipe(1,5,[&](float u){return Point{world(mix(el,hd,u)),skin,.042f,PERSON};});}
  V head=shoulder+V(.02f,.21f,0);
  ball(head,V(.105f,.125f,.1f),skin,PERSON,9);
  if(woman)ball(head+V(-.04f,.04f,0),V(.115f,.105f,.105f),col(0x1b1512),PERSON,8);
  else{float r=H(i*977+35);V tc=r<.6f?white:(r<.8f?col(0xa3342a):col(0xd59a3a));
   if(H(i*977+36)<.5f)ball(head+V(-.01f,.09f,0),V(.13f,.085f,.125f),tc,CLOTH2,8);else ball(head+V(-.03f,.05f,0),V(.112f,.09f,.108f),col(0x1b1512),PERSON,8);}
  if(H(i*977+40)<.2f){ball(head+Y*.2f,V(.22f,.12f,.22f),sack,CLOTH2,8);}   // head load
 }
 void horse(V p,float yaw,float ph,int i){
  at(p,yaw);float sw=sin(ph);V c=i%2?col(0x6b4a2e):col(0xd9d2c4);
  ball(V(0,1.45f,0),V(.95f,.42f,.34f),c,ENAMEL,10);
  S.pipe(4,8,[&](float u){return Point{world(V(.8f+.35f*u,1.6f+.55f*u,0)),c,.22f-.06f*u,ENAMEL};});
  ball(V(1.35f,2.15f,0),V(.35f,.15f,.13f),c,ENAMEL,8);
  for(int k=0;k<4;k++){float x=k<2?.65f:-.7f,z=(k%2?-.18f:.18f),a=(k==0||k==3?sw:-sw)*.45f;rod(V(x,1.2f,z),V(x+a,0,z),.09f,c,ENAMEL,6);}
 }
 void carriage(V p,float yaw,float dist,int i){   // a hackney carriage with one horse
  at(p,yaw);V b=center;Axes r0=R;V hp=world(V(2.4f,0,0));horse(hp,yaw,gait(dist)*.8f,i);center=b;R=r0;
  box(V(-.3f,1.7f,0),V(1.3f,.75f,.8f),i%2?col(0x2a2220):col(0x3a2a1a),WOOD);box(V(-.3f,2.5f,0),V(1.4f,.08f,.9f),coal,WOOD);
  for(float s:{-1.f,1.f}){float ang=-dist/.8f;for(float x:{-1.1f,.6f}){hoop(V(x,.8f,s*.85f),X*.8f,Y*.8f,.05f,coal,WOOD);
   for(int k=0;k<4;k++){float a=k*PI/4+ang;rod(V(x,.8f,s*.85f),V(x+.8f*cos(a),.8f+.8f*sin(a),s*.85f),.03f,coal,WOOD,4);}}}
  rod(V(.9f,1.2f,0),V(2.1f,1.5f,0),.05f,teakW,WOOD);
 }
 void handcart(V p,float yaw,float dist,int i){
  at(p,yaw);box(V(0,1.f,0),V(1.4f,.12f,.7f),teakW,WOOD);for(int k=0;k<3;k++)ball(V(-.6f+k*.6f,1.35f,0),V(.35f,.25f,.5f),k%2?cream2:sack,CLOTH2,8);
  for(float s:{-1.f,1.f}){hoop(V(0,.6f,s*.75f),X*.6f,Y*.6f,.05f,teakW,WOOD);}
  V b=center;Axes r0=R;V pp=world(V(2.,0,0));person(pp,yaw,gait(dist),i,.7f);center=b;R=r0;
 }
 // ---------- ships
 void steamer(V p,float yaw,int seed,float t){   // a typical river steamer of the period (not a specific historical vessel)
  at(p,yaw);
  ball(V(0,.3f,0),V(23,2.1f,4.2f),hullC,HULL,18);box(V(0,1.6f,0),V(19,.6f,3.6f),hullC,HULL);
  box(V(0,2.3f,0),V(21,.15f,3.9f),col(0x8a7a62),WOOD);
  box(V(-2,3.6f,0),V(12,1.2f,3.2f),cream2,CONC);box(V(-3,5.0f,0),V(8,.2f,3.5f),cream2*.9f,CONC);
  rod(V(2,3,0),V(2,10.5f,0),1.1f,funnelC,ENAMEL,12);rod(V(2,9.6f,0),V(2,10.6f,0),1.15f,coal,ENAMEL,12);
  rod(V(12,2,0),V(12,14,0),.12f,teakW,WOOD,5);rod(V(-14,2,0),V(-14,12,0),.12f,teakW,WOOD,5);
  if(!sc.mirror)for(int k=0;k<14;k++){float q=frac(k/14.f+t*.25f+H(seed*30+k)*.04f);V sp=V(2-14*q-3*q*q,11+6*q,1.5f*sin(k*1.9f));
   float r=(.8f+2.8f*q)*(1-q*.5f);ball(sp,V(r,r*.8f,r),mix(V(.25f,.24f,.23f),V(.6f,.6f,.6f),q),SMOKE,8);}
 }
 void countryBoat(V p,float yaw,int seed){
  at(p,yaw);ball(V(0,.2f,0),V(5.f,.7f,1.1f),teakW*.8f,WOOD,12);
  at(p+V(0,.4f,0),yaw);S.pipe(6,8,[&](float u){return Point{world(V(mix(-1.6f,1.4f,u),.9f,0)),col(0x8a6a3e),1.f,CLOTH2};});
 }
 void build(){
  land();
  for(int side:{-1,1}){
   for(int i=0;i<12;i++){float z=-480+i*80+H(i*7+side)*30;if(abs(z-OLDZ)<20||abs(z)<20)continue;ghat(side*(bankX(z)-2),z,side,8);}
   for(int i=0;i<90;i++){unsigned k=3000+(side>0)*500+i;float z=mix(-900.f,900.f,H(k));if(abs(z)<22||abs(z-OLDZ)<18)continue;
    float x=side*(bankX(z)+mix(14.f,60.f,H(k+1)));if(side<0&&z<-80&&z>-260&&x>-700)continue;
    if(i%3==0)palm(V(x,4,z),i);else tree(V(x,4,z),i+side*50,mix(.9f,1.4f,H(k+2)));}
  }
  calcutta();howrahSide();station();
  if(sc.trainX>-9000)train(sc.trainX,-121.5f,7);
  if(sc.era==0){id();V a(-262,4.05f,-112),b(-244,4.05f,-70);V d=b-a;float L=length(d);at((a+b)*.5f,-atan2f(d.z,d.x));box(V(0),V(L*.5f+6,.06f,7.f),col(0x8a7c66),DECK);}
  if(sc.era<=1){oldBridge();
   for(int i=0;i<16;i++){float x=-bankX(OLDZ)+8+i*5.2f;float z=OLDZ+22+H(i+900)*6;id();box(V(x,.3f,z),V(1.8f,.7f,16.f+4*H(i+901)),teakW*(.8f+.3f*H(i+902)),WOOD);
    box(V(x,1.05f,z),V(1.9f,.08f,16.5f),col(0x8a6a44),WOOD);}
   for(int i=0;i<10;i++){float z=mix(-300.f,250.f,H(i+950));if(abs(z-OLDZ)<40)continue;if(length(V(-bankX(z)+14+H(i+951)*30,0,z)-sc.cam)<120)continue;countryBoat(V(-bankX(z)+14+H(i+951)*30,0,z),H(i+952)*PI,i);}}
  if(sc.era>=1)newBridge();
  if(sc.era==3){   // today's traffic: buses, yellow taxis, lorries, bicycles and walkers
   for(int i=0;i<70;i++){unsigned k=70000+i*7;float dir=i%2?1:-1;float lane=dir*mix(1.8f,9.f,H(k));float sp=mix(6.f,11.f,H(k+1));float L=900;
    float x=-450+frac((H(k+2)*L+dir*sp*sc.t)/L)*L;float y=x<-ENDX||x>ENDX?mix(yb(ENDX),4.f,ss(ENDX,ENDX+80,abs(x))):yb(x);
    float r=H(k+3);V c=r<.45f?col(0xf2c21a):r<.65f?col(0x2f6db0):r<.8f?col(0xd9d4c8):col(0xb8442c);V hs=r>=.45f&&r<.65f?V(5.5f,1.6f,1.25f):V(2.2f,.75f,.9f);
    id();box(V(x,y+hs.y+.35f,lane),hs,c,ENAMEL);}
   for(int i=0;i<140;i++){unsigned k=80000+i*5;float dir=i%2?1:-1;float L=704;float x=-352+frac((H(k)*L+dir*1.3f*sc.t)/L)*L;float z=dir*mix(12.8f,15.6f,H(k+1));
    person(V(x,yb(x)+.2f,z),dir<0?PI:0.f,gait(1.3f*sc.t)+i,i+1200,.7f);}
  }
 }
};
Look lookToday(){return {unit(V(-.45f,.32f,-.8f)),V(1.f,.78f,.55f)*1.35f,V(.32f,.33f,.40f),col(0xf0cfa8),col(0x88a2bd),col(0xe2cfb5),1.0f,0};}
Look look1900(){return {unit(V(.6f,.45f,-.6f)),V(1.f,.88f,.7f)*1.3f,V(.33f,.35f,.42f),col(0xece0c8),col(0x9ab2c6),col(0xe6dccb),1.1f,0};}
Look lookBuild(){return {unit(V(.35f,.62f,-.6f)),V(1.f,.9f,.75f)*1.3f,V(.33f,.35f,.42f),col(0xebe0cc),col(0x8fa9c0),col(0xe0d8ca),.75f,0};}
struct Cam{V from,at;float width,haze,ap;V fP,fN;};
std::map<std::string,float> P;
float A(const char*k,float d){auto it=P.find(k);return it==P.end()?d:it->second;}
Cam cam(V from,V at,float w,float haze=.0012f,float ap=0){return {from,at,w,haze,ap,at,unit(from-at)};}
Cam lerpC(Cam a,Cam b,float e){V f=mix(a.from,b.from,e),t=mix(a.at,b.at,e);float da=length(a.at-a.from),db=length(b.at-b.from);float wr=mix(a.width/da,b.width/db,e);
 float d=length(t-f);return {f,t,wr*d,mix(a.haze,b.haze,e),mix(a.ap,b.ap,e),t,unit(f-t)};}
int main(int argc,char**argv){
 if(argc<7)return 1;
 initNoise();
 std::string shot=argv[1];int w=atoi(argv[2]),h=atoi(argv[3]),f0=atoi(argv[4]),count=atoi(argv[5]);float fps=atof(argv[6]);
 for(int i=7;i<argc;i++){std::string s=argv[i];auto e=s.find('=');if(e!=std::string::npos)P[s.substr(0,e)]=atof(s.substr(e+1).c_str());}
 float D=A("D",3);
 for(int fi=0;fi<count;++fi){
  float t=(f0+fi)/fps;float u=clip(t/max(.1f,D),0,1);
  Scene sc;sc.t=t;sc.tCrowd=t+A("T0",0);
  LK=lookToday();Cam c=cam(V(-300,40,-300),V(0,30,0),300);
  ships.clear();lamps.clear();
  float shipX=A("SHIPX",-9999);
  if(shot=="o1"){         // hook: today, from the Howrah bank south of the bridge (matched to the side-view photo), dropping to show open water
   sc.era=3;float e=soft(u);
   c=lerpC(cam(V(-150,7,-235),V(60,42,0),255),cam(V(-108,3.2f,-165),V(80,24,0),235),e);
  }else if(shot=="o2"){   // under the deck, along open water from bank to bank
   sc.era=3;float e=soft(u);
   c=lerpC(cam(V(-150,16,-48),V(230,12,0),330),cam(V(-110,2.4f,-3),V(230,9,0),360),e);
  }else if(shot=="dbg"){sc.era=3;c=cam(V(A("X",-110),A("Y0",2.4f),A("Z",-3)),V(A("X",-110)+A("DX",1),A("UY",30),A("Z",-3)+A("DZ",0)),A("W",40));
  }else if(shot=="o3"){   // low, up at the span between the towers
   sc.era=3;float e=soft(u);
   c=lerpC(cam(V(-40,2.2f,-120),V(120,46,10),260),cam(V(-30,2.f,-110),V(125,50,10),250),e);
  }else if(shot=="p1900"){   // matched to the 1905 postcard: on the Howrah shore span, looking east along the deck
   sc.era=0;LK=look1900();float e=soft(u);
   Cam c0=cam(V(A("CX",-232),A("CY",20.f),OLDZ+A("CZ",-13.f)),V(A("AX",-90),A("AY",-6.f),OLDZ+A("AZ",8.f)),A("CW",118));
   c=lerpC(c0,cam(c0.from+V(14,-1.5f,1),c0.at+V(14,0,0),c0.width),e);
  }else if(shot=="plat"){
   A_NEAR=15.f;  // 1900: off the train at Howrah, POV walking out toward the ghat and the bridge
   sc.era=0;LK=look1900();float e=soft(u);
   float wk=ss(0.f,1.f,u);V p0(-372,4.9f+1.6f,-114),p1(-258,4.9f+1.6f,-112);V pos=mix(p0,p1,wk);pos.y+=.04f*sinf(World::gait(length(p1-p0)*wk));
   V look=mix(V(-250,6.4f,-116),V(-232,4.8f,-76),ss(.55f,1.f,u));
   c=cam(pos,look+V(0,1.2f,0),length(look-pos)*.92f,.0012f,0);
   sc.trainX=mix(-335.f,-272.f,1-sq(1-ss(0.f,.8f,u)));
  }else if(shot=="c11"){   // construction: the towers rise on their foundations
   sc.era=1;LK=lookBuild();
   sc.tow=ss(A("TW0",1.f),A("TW1",2.6f),t);sc.anc=ss(A("AN0",2.4f),A("AN1",3.f),t);sc.can=0;sc.sus=0;
   c=lerpC(cam(V(-470,72,-46),V(80,30,0),240),cam(V(-458,70,-43),V(80,30,0),235),soft(u));
  }else if(shot=="c12"){   // cantilever arms advance panel by panel; simplified balance demo; anchor arms tie down
   sc.era=1;LK=lookBuild();sc.tow=1;sc.anc=1;
   sc.can=ss(A("CA0",.9f),A("CA1",6.3f),t)*.999f+(t>A("CA1",6.3f)?.001f:0);
   sc.demo=ss(A("DM0",3.4f),A("DM0",3.4f)+.7f,t)*(1-ss(A("BL",5.8f),A("BL",5.8f)+.8f,t));
   sc.anchorGlow=ss(A("BL",5.8f)-.2f,A("BL",5.8f)+.3f,t);
   float e=soft(u);
   e=ss(.25f,.55f,u);
   c=lerpC(cam(V(-120,38,-95),V(-185,38,0),85),cam(V(-120,52,-275),V(-205,36,0),300),e);
  }else if(shot=="c13"){   // the two halves of the suspended span advance from the tips and are joined
   sc.era=1;LK=lookBuild();sc.tow=1;sc.anc=1;sc.can=1;sc.sus=ss(A("SU0",.6f),A("SU1",3.5f),t);
   c=lerpC(cam(V(-8,9,-200),V(0,27,0),250),cam(V(-4,11,-185),V(0,28,0),240),soft(u));
  }else if(shot=="c14"){   // hero: finished, river untouched, a ship passes under
   sc.era=1;LK=lookBuild();sc.tow=sc.anc=sc.can=sc.sus=1;
   c=lerpC(cam(V(-230,24,-300),V(30,34,0),340),cam(V(-195,18,-270),V(40,32,0),325),soft(u));
   shipX=0;
  }
  if(sc.era<=1){   // pontoon era: crowd and traffic on the old bridge
  }
  if(shot=="o1"||shot=="o2"||shot=="o3"||shot=="c14"){float zs=-260.f+11.f*(t+A("SH0",21));ships.push_back({V(A("SHIPXX",60),0,zs),-PI/2,0,46});}
  sc.cam=c.from;
  auto setup=[&](Stage&S,bool mir){Cam q=c;if(mir){q.from.y=-q.from.y;q.at.y=-q.at.y;S.clipOn=true;S.clipY=0;}
   S.aim(q.from,q.at,q.width);V ls=LK.sun;if(ls.y<.1f)ls=unit(V(ls.x,.1f,ls.z));S.light(ls,V(c.at.x,0,c.at.z),mir?900.f:900.f,mir?2048:6144);S.focusP=c.fP;S.focusN=c.fN;};
  auto populate=[&](World&wd){
   Scene&s=wd.sc;float tc=s.tCrowd;
   if(s.era<=1){float z=OLDZ;
    for(int i=0;i<420;i++){unsigned k=40000+i*13;float dir=H(k)<.5f?-1:1,sp=mix(.9f,1.4f,H(k+1));float L=430;float d=H(k+2)*L+dir*sp*tc;float x=-215+frac(d/L)*L;
     if(abs(x)<31&&s.open>.02f)continue;float zz=z+mix(-8.6f,8.6f,H(k+3));float yd=abs(x)>87?mix(2.6f,5.f,ss(87.f,233.f,abs(x))):2.6f;
     wd.person(V(x,yd+.25f,zz),dir<0?PI:0.f,World::gait(sp*tc)+i,i,.7f,H(k+4)<.1f?.75f:1);}
    for(int i=0;i<22;i++){unsigned k=50000+i*7;float dir=i%2?1:-1;float L=430,d=H(k)*L+dir*2.2f*tc;float x=-215+frac(d/L)*L;if(abs(x)<31&&s.open>.02f)continue;
     float yd=abs(x)>87?mix(2.6f,5.f,ss(87.f,233.f,abs(x))):2.6f;float zz=z+dir*2.6f;
     if(i%3==0)wd.handcart(V(x,yd+.25f,zz),dir<0?PI:0.f,2.f*tc,i);else wd.carriage(V(x,yd+.25f,zz),dir<0?PI:0.f,2.2f*tc,i);}
   }
   if(s.era==0){   // the road from the station to the bridge
    for(int i=0;i<120;i++){unsigned k=65000+i*9;float q=frac(H(k)+.018f*tc*mix(.8f,1.2f,H(k+1)));V a(-262,4.1f,-112),b(-238,4.1f,-72);V p=mix(a,b,q)+V(mix(-5.f,5.f,H(k+2)),0,mix(-3.f,3.f,H(k+3)));
     V d=b-a;wd.person(p,-atan2f(d.z,d.x),World::gait(1.2f*tc)+i,i+1500,.7f);}
    for(int i=0;i<4;i++){float q=frac(H(i+66000)+.012f*tc);V p=mix(V(-262,4.1f,-112),V(-238,4.1f,-72),q)+V(0,0,(i%2?2.5f:-2.5f));V d=V(24,0,40);wd.carriage(p,-atan2f(d.z,d.x),2.f*tc,i+30);}
   }
   if(s.era==0){   // platform crowd and the arriving train
    for(int i=0;i<160;i++){unsigned k=60000+i*11;float x=mix(-420.f,-262.f,H(k)),zp=-100-int(H(k+1)*4)*18+mix(1.f,6.5f,H(k+2));
     float sp=mix(.9f,1.3f,H(k+3));float xx=x+sp*tc*(H(k+4)<.8f?1:0);if(xx>-262)xx=-262-frac(xx)*3;
     wd.person(V(xx,4.9f,zp),0.f,World::gait(sp*tc)+i,i+900,H(k+4)<.8f?.7f:0);}
   }
  };
  // mirror pass for the river (half resolution)
  Stage M(w/2,h/2,1);setup(M,true);
  {World mw{M,V(0),Axes{},sc};mw.sc.mirror=true;mw.build();
   for(auto&sh:ships)mw.steamer(sh.p,sh.yaw,3,t);
   M.resolve([&](int k,V p,V N,V E,Film a){V cc=a.c;float n=sat(dot(N,LK.sun));V o=cc*(LK.key*n*M.shade(p,.08f,1.2f)+LK.fill);
    if(a.tag==GLOW||a.tag==GHOST)o=cc*1.8f;float d=M.z[k];return mix(o,LK.hazeC,(1-expf(-d*c.haze*LK.haze))*.9f);},[&](V d){return skyC(d);});}
  Frame refl=M.image;refl.blur(1,1);
  Stage S(w,h,2);setup(S,false);
  World wd{S,V(0),Axes{},sc};wd.build();populate(wd);
  for(auto&sh:ships)wd.steamer(sh.p,sh.yaw,3,t);
  S.resolve([&](int k,V p,V N,V E,Film a){
   V cc=a.c;float d=S.z[k];
   if(a.tag==WATER){
    V o=S.eye.p;if(p.y>.01f||p.y<-.01f){float s=(0-o.y)/min(-1e-4f,p.y-o.y);p=o+(p-o)*s;}
    float dd=length(p-o);
    float flow=.6f+1.4f*(1-sq(p.x/BANK));
    float r1=fbm(p.x*.18f,(p.z+t*flow)*.07f,4),r2=fbm(p.x*.6f+4.f,(p.z+t*flow*1.3f)*.25f,3);
    float wake=0,foam=0;
    for(auto&sh:ships){V f(cos(sh.yaw),0,-sin(sh.yaw));V q=p-sh.p;float al=dot(q,f),cr=dot(q,V(-f.z,0,f.x));float bh=-al-sh.len*.4f;
     if(bh>0){float arm=expf(-sq((abs(cr)-bh*.36f)/(1.5f+bh*.04f)))*expf(-bh/220.f);float mid=expf(-sq(cr/(3.f+bh*.05f)))*expf(-bh/110.f);
      wake+=arm*(.6f+.4f*sin(bh*.7f))+mid*.6f;foam+=mid*.8f+arm*.35f;}
     if(abs(al)<sh.len*.5f+2&&abs(cr)<6.5f)foam+=.5f*ss(6.5f,4.f,abs(cr));}
    float bankF=ss(8.f,0.f,World::bankX(p.z)-abs(p.x))*(.5f+.5f*fbm(p.z*.2f+t*.3f,p.x*.2f,2));
    V Nw=unit(V(.07f*r1+.04f*r2+.05f*wake*sin(p.z*.5f),1.f,.1f*r1-.05f*r2+.05f*wake*cos(p.x*.5f)));
    V sp=M.eye.scan(V(p.x,0,p.z));float k2=1.f/max(1.f,dd*.03f);float scl=M.w/540.f;
    V mir=sp.z>.01f?refl.sample(clip(sp.x+Nw.x*110.f*k2*scl,0,M.w-2),clip(sp.y+Nw.z*200.f*k2*scl,0,M.h-2)):skyC(reflect(-E,Nw));
    float F=.05f+.95f*powf(1-sat(dot(E,Nw)),5.f);
    V body=col(0x5a5238)*.55f;   // the Hooghly is silty
    V out=mix(body,mir,clip(.35f+F,0,.85f));
    out=mix(out,V(.85f,.83f,.78f),sat(foam*.6f+bankF*.12f));
    float gl=powf(sat(dot(reflect(-E,Nw),LK.sun)),260.f);out+=V(4.f,3.f,1.8f)*gl*S.shade(p,.12f,1.f)*(1-LK.night);
    return mix(out,LK.hazeC*.95f,(1-expf(-max(0.f,dd-40.f)*c.haze*LK.haze))*.9f);
   }
   float shade=S.shade(p,.06f,1.3f);
   V Rf=reflect(-E,N);
   if(a.tag==GLOW)return cc*2.2f;
   if(a.tag==GHOST)return cc*1.9f;
   if(a.tag==EARTH){cc=mix(earthC,col(0x6d6448),sat(.5f+.6f*fbm(p.x*.05f,p.z*.05f,3)));
    if(p.y<2.f)cc=mix(col(0x5c5038),cc,ss(-1.f,2.f,p.y));   // wet mud bank
    else cc=mix(cc,grassC,.35f*ss(.1f,.6f,fbm(p.x*.03f,p.z*.03f,3)));}
   if(a.tag==STEEL||a.tag==ST_T||a.tag==ST_A||a.tag==ST_C||a.tag==ST_S){cc*=.9f+.12f*fbm3(p*.6f,3);cc=mix(cc,col(0x7a6a58),.12f*ss(.5f,.9f,fbm3(p*.15f,3)));}
   if(a.tag==BLDG){cc*=.9f+.1f*fbm3(p*.3f,3);
    float wx=frac(p.x*.33f+p.z*.33f),wy=frac(p.y*.3f);if(abs(N.y)<.5f&&p.y>6&&wy>.35f&&wy<.75f&&wx>.25f&&wx<.6f)cc*=.45f;}
   if(a.tag==BRICK)cc*=.88f+.14f*fbm3(p*1.3f,3);
   if(a.tag==DECK){cc*=.9f+.15f*fbm(p.x*.5f,p.z*2.f,2);if(sc.era>=1&&abs(abs(p.z)-2.5f)<.08f)cc*=.6f;}
   if(a.tag==LEAF)cc*=.8f+.35f*fbm3(p*1.6f,3);
   float ao=1-.75f*S.occlusion(k,N,1.4f);
   float n=sat(dot(N,LK.sun));
   V key=LK.key*(n*shade),fill=LK.fill*(.65f+.35f*sat(N.y))+V(.12f,.09f,.06f)*sat(-N.y+.2f);
   V out=cc*(key+fill);
   if(a.tag==SMOKE)out=mix(cc*(.6f+.5f*(key.x+fill.x)),LK.hazeC,.25f);
   float shiny=(a.tag==STEEL||(a.tag>=ST_T&&a.tag<=ST_S))?.08f:a.tag==ENAMEL?.25f:a.tag==HULL?.15f:.01f;
   out+=V(1.f,.9f,.75f)*(shiny*shade*powf(sat(dot(Rf,LK.sun)),40.f));
   // x-ray: highlighted groups glow amber, the rest fades back
   float hl=a.tag==ST_A?sc.anchorGlow:a.tag==ST_C?sc.hlC:a.tag==ST_S?sc.hlS:a.tag==ST_T?sc.hlT:0;
   out=mix(out,amber*1.25f,.55f*hl);
   if(sc.xr>0&&hl<.1f)out=mix(out,V(lum(out))*.5f+LK.hazeC*.3f,.6f*sc.xr);
   out*=ao;
   float hz=1-expf(-max(0.f,d-30.f)*c.haze*LK.haze);
   return mix(out,LK.hazeC*.95f,hz*.92f);
  },[&](V d){return skyC(d);});
  S.print(0,c.ap,8.f,.10f,.007f,.32f,1.08f).write(.0039f,f0+fi);
 }
 return 0;
}
