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
#include <functional>
enum{WATER=40,EARTH,STEEL,ST_T,ST_A,ST_C,ST_S,GLOW,SMOKE,WOOD,LEAF,BRICK,BLDG,DECK,HULL,CONC,GHOST,MUD,CLOTH2,SILT,HOOD,FGLASS,SOIL,CHEV};
const V steelC=col(0x7e898d),steelDk=col(0x56606a),brickC=col(0xa4452f),stuccoW=col(0xe8dfcc),stuccoY=col(0xd9c49a),
 teakW=col(0x5a3a22),concC=col(0xb7b0a2),earthC=col(0x8c7a5e),grassC=col(0x6f7c45),hullC=col(0x1c1d1f),funnelC=col(0xc9a25a),
 amber=col(0xffb224),sack=col(0x9b7a52),oxW=col(0xd8d0c2),brassC=col(0xc99a45),cream2=col(0xf1e6cf);
const float BANK=215.f,OLDZ=-70.f,TOWX=228.5f,ANCX=327.5f,TIPX=86.5f,ENDX=352.f,PLANE=11.6f;
struct Look{V sun,key,fill,skyHor,skyZen,hazeC;float haze,night;};
static Look LK;
static bool gNoSmoke=false;static bool gCut=false,gHoodSkip=false,gSite=false,gSiding=false;static float gShipScale=1;   // foundation cutaway: a pit in front of the section plane z=13.5 on the Howrah bank
static bool inPit(float x,float z,float m=0){return gCut&&x>-300-m&&x<-213+m&&z>13.5f-m&&z<110+m;}
static V skyC(V d){V s=mix(LK.skyHor,LK.skyZen,ss(-.02f,.55f,d.y));
 if(d.y>.02f){float px=d.x/(d.y+.15f),pz=d.z/(d.y+.15f);float cl=ss(.15f,.75f,fbm(px*1.4f+3.f,pz*1.4f,4));s=mix(s,mix(LK.skyHor,V(1.f),.35f),.28f*cl*ss(.02f,.25f,d.y));}
 return s+LK.key*.22f*powf(sat(dot(d,LK.sun)),20.f)*(1-LK.night);}
static float H(unsigned a){return randf(a*2654435761u+97);}
struct ShipS{V p;float yaw,speed,len,scale=1;};
std::vector<ShipS> ships;
std::vector<V> lamps;
struct Scene{
 int era=3;
 float tow=1,anc=1,can=1,sus=1;   // construction progress
 float demo=0,anchorGlow=0,xr=0,hlC=0,hlS=0,hlT=0;
 float open=0;                     // pontoon centre section floated out (0..1)
 float t=0,tCrowd=0;
 V cam=V(0,100,0);
 float trainX=-9999,trainZ=-121.5f;
 bool noPontoon=false;
 float loadArrows=0,tipArrow=0,joint=0;
 bool mirror=false;
 float bob=0,offX=45,offZ=-40;        // pontoon heave; where the centre section is floated to
 bool noBridge=false,hoods=false,flat=false;
 float ghost=0,ghostX=0,ghostZ=120,ghostSink=0,silt=0,flowT=0,dim=0,footArrow=0,caisAmber=0;
 float cross=0,drop=0,dust=0,sway=0,rivetFill=1,hot=-1,tramX=-9999,rust=0,fglass=0;
 int hold=0;                          // 1: walkers wait at the opened gap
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
  if(inPit(x,z))return -45.f;
  if(ax<b)return -3.f;
  return mix(-1.f,4.f,ss(b,b+11.f,ax))+.15f*fbm(x*.05f,z*.05f,2);
 }
 // ---------- land and water
 void land(){
  S.cast=false;
  for(int side:{-1,1}){
   S.mesh(60,90,[&](float u,float v){float x=side*mix(BANK-12,1800.f,u),z=mix(-1800.f,1800.f,v);V p(x,inPit(x,z,60)?-60.f:ground(x,z),z);return Point{p,earthC,p,EARTH};});
   S.mesh(70,160,[&](float u,float v){float x=side*mix(BANK-12,BANK+60,u),z=mix(-500.f,500.f,v);V p(x,inPit(x,z,60)?-60.f:ground(x,z)+.01f,z);return Point{p,earthC,p,EARTH};});
  }
  // water: coarse plus a fine patch snapped to a world grid near a low camera (big triangles behind the lens are dropped)
  float wx0=gCut?-212.f:-BANK-8;
  if(!sc.mirror)S.mesh(40,120,[&](float u,float v){float x=mix(wx0,BANK+8,u),z=mix(-2400.f,2400.f,v);V p(x,0,z);return Point{p,V(.2f),p,WATER};});
  if(sc.cam.y<60&&!sc.mirror){float cx=floorf(sc.cam.x/20)*20,cz=floorf(sc.cam.z/20)*20;
   S.mesh(120,120,[&](float u,float v){float x=clip(cx+mix(-240.f,240.f,u),wx0,BANK+8),z=cz+mix(-240.f,240.f,v);V p(x,.001f,z);return Point{p,V(.2f),p,WATER};});
   {float fx=floorf(sc.cam.x/4)*4,fz=floorf(sc.cam.z/4)*4;S.mesh(100,100,[&](float u,float v){float x=clip(fx+mix(-40.f,40.f,u),wx0,BANK+8),z=fz+mix(-40.f,40.f,v);V p(x,.002f,z);return Point{p,V(.2f),p,WATER};});}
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
   if(abs(z-OLDZ)<14&&x>-450)continue;if(abs(z)<14&&x>-480)continue;if(inPit(x,z,20))continue;if(gSite&&length(V(x+TOWX,0,z))<110)continue;if(gSiding&&x<-250&&x>-720&&z>20&&z<130)continue;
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
  if(sc.flat){for(int c=0;c<7;c++){float cx=x-22-c*13.f;box(V(cx,5.4f,z),V(6.f,.25f,1.4f),col(0x3a2f26),WOOD);
    for(int l=0;l<5;l++)box(V(cx+H(c*9+l)*.3f,5.8f+l*.14f,z),V(5.4f,.06f,1.2f),mix(col(0x5f6668),col(0x7a5a46),.25f*H(c*7+l)),STEEL);
    for(float s:{-1.f,1.f})for(float dx:{-4.f,4.f})hoop(V(cx+dx,4.9f,z+s*1.3f),X*.45f,Y*.45f,.08f,coal,ENAMEL);}}
  else
  for(int c=0;c<6;c++){float cx=x-24-c*15.5f;box(V(cx,7.f,z),V(7.3f,2.f,1.45f),c%2?col(0x5a2a20):col(0x63301f),WOOD);
   box(V(cx,9.1f,z),V(7.4f,.25f,1.55f),col(0x3a3a38),ENAMEL);
   for(int k=0;k<8;k++)for(float s:{-1.f,1.f})rect(V(cx-6+k*1.7f,7.5f,z+s*1.46f),X*.5f,Y*.55f,col(0x2a2218),WOOD);
   for(float dx:{-6.9f,6.9f})for(float s:{-1.f,1.f}){rect(V(cx+dx,6.9f,z+s*1.47f),X*.35f,Y*1.25f,col(0x3a1a12),WOOD);rod(V(cx+dx+.25f,6.4f,z+s*1.5f),V(cx+dx+.25f,7.6f,z+s*1.5f),.03f,brassC,ENAMEL,4);}
   for(float s:{-1.f,1.f})for(float dx:{-5.f,5.f})hoop(V(cx+dx,4.9f,z+s*1.3f),X*.45f,Y*.45f,.08f,coal,ENAMEL);}
  if(!sc.mirror)for(int k=0;k<12;k++){float q=frac(k/12.f+sc.t*.3f+H(seed*30+k)*.04f);V sp=V(x-3-5*q,10+5*q,1.4f*sin(k*1.9f+sc.t));
   float r=(.5f+1.8f*q)*(1-q*.5f);at(V(0));ball(sp,V(r,r*.85f,r),mix(V(.85f),V(.6f),q),SMOKE,8);}
 }
 void station(){
  // Howrah terminus: tracks run east-west and end facing the river; platforms under iron train sheds
  float xb=-268;
  for(int k=0;k<8;k++){float z=-100-k*18;
   id();box(V(-480,4.45f,z+4.5f),V(212,.45f,2.6f),col(0x9a8e7a),PAVE);   // platform, stone-slab paving
   for(float e:{-1.f,1.f})box(V(-480,4.92f,z+4.5f+e*2.45f),V(212,.05f,.18f),col(0xc9bc9c),CONC);   // edge coping
   if(abs(z+118)<20&&sc.era==0)for(int q=0;q<9;q++){float bx=-290-q*19+H(q*7+int(-z))*4;
    box(V(bx,5.35f,z+4.5f+1.75f),V(1.1f,.06f,.32f),teakW,WOOD);box(V(bx,5.75f,z+4.5f+2.05f),V(1.1f,.3f,.04f),teakW,WOOD);   // bench
    for(float lx:{-.9f,.9f})box(V(bx+lx,5.1f,z+4.5f+1.75f),V(.05f,.22f,.28f),iron,IRON);
    rod(V(bx+8,4.9f,z+4.5f+2.1f),V(bx+8,9.2f,z+4.5f+2.1f),.07f,iron,IRON,6);at(V(bx+8,9.4f,z+4.5f+2.1f));ball(V(0),V(.22f,.3f,.22f),col(0xf3e2b0),GLOW,6);id();   // lamp
    for(int b=0;b<3;b++)box(V(bx+3.5f+b*.8f,5.1f,z+4.5f+1.6f+H(q*11+b)*.4f),V(.4f,.22f+.1f*H(q*5+b),.3f),b%2?col(0x6a3f24):col(0x3d4a5a),WOOD);}   // trunks

   for(float dz:{-1.f,1.f})box(V(-480,4.05f,z+dz*.75f-3.5f),V(212,.06f,.06f),iron,IRON);
   box(V(xb-1,4.6f,z-3.5f),V(.5f,.6f,1.2f),col(0x7a2a20),CONC);   // buffer stop
  }
  for(int b=0;b<4;b++){float z=-113-b*36;   // shed roofs: pitched iron on columns, a ridge skylight
   for(int k=0;k<22;k++){float x=xb-8-k*18;id();for(float dz:{-17.f,17.f}){rod(V(x,4.9f,z+dz),V(x,13,z+dz),.22f,iron,IRON,6);}
    rod(V(x,13,z-17),V(x,16.2f,z),.16f,iron,IRON,4);rod(V(x,13,z+17),V(x,16.2f,z),.16f,iron,IRON,4);rod(V(x,13,z-17),V(x,13,z+17),.12f,iron,IRON,4);
    for(float q:{.33f,.66f}){rod(V(x,13,z-17*(1-q)),V(x,13+3.2f*q,z-17*(1-q)),.06f,iron,IRON,4);rod(V(x,13,z+17*(1-q)),V(x,13+3.2f*q,z+17*(1-q)),.06f,iron,IRON,4);}
    for(float dx:{6.f,12.f}){rod(V(x-dx,13,z-17),V(x-dx,16.2f,z),.1f,iron,IRON,4);rod(V(x-dx,13,z+17),V(x-dx,16.2f,z),.1f,iron,IRON,4);}
    if(k%4==0){box(V(x,11.6f,z-17),V(.04f,.5f,1.4f),col(0x1d2e4a),ENAMEL);}}   // signboards
   for(float q:{.2f,.5f,.8f})for(float sd:{-1.f,1.f}){id();rod(V(xb-8,13+3.2f*q,z+sd*17*(1-q)),V(xb-8-21*18,13+3.2f*q,z+sd*17*(1-q)),.07f,iron,IRON,4);}   // purlins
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
 void pontoon(V p){p.y+=sc.bob*(abs(p.x)<200?1.f:0.f);id();box(p+Y*(-.4f),V(1.5f,1.3f,24.4f),col(0x2b2f31),HULL);box(p+Y*1.f,V(1.55f,.12f,24.4f),col(0x6e5034),WOOD);}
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
  float yd=2.6f+sc.bob;   // floating deck level above water (heaves with the tide and the swell)
  float gap=30.5f; // half of the 200 ft removable section
  float offx=sc.open*sc.offX,off=sc.open*sc.offZ;   // the centre section is floated out of the line, clear of the ship's channel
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
   for(float zz:{-halfW,halfW}){int n=max(1,int((b-a)/2.2f));
    for(int k=0;k<=n;k++){float x=mix(a,b,k/float(n));rod(V(x,yd,z+dz+zz),V(x,yd+1.25f,z+dz+zz),.06f,iron,IRON,4);}
    rod(V(a,yd+1.25f,z+dz+zz),V(b,yd+1.25f,z+dz+zz),.08f,iron,IRON,4);
    for(int k=0;k<n;k++){float x0=mix(a,b,k/float(n)),x1=mix(a,b,(k+1)/float(n));rod(V(x0,yd+.1f,z+dz+zz),V(x1,yd+1.2f,z+dz+zz),.03f,iron,IRON,4);}}
   for(float x=a+6;x<b-3;x+=24){for(float zz:{-halfW+.6f,halfW-.6f}){id();rod(V(x,yd,z+dz+zz),V(x,yd+5.5f,z+dz+zz),.1f,iron,IRON,6);
    at(V(x,yd+5.8f,z+dz+zz));ball(V(0),V(.35f,.45f,.35f),col(0xfff0c0),GLOW,6);}}
  };
  deck(xf0,-gap,0);deck(gap,xf1,0);
  for(int k=0;k<11;k++){float x=mix(xf0,-gap,(k+.5f)/11);pontoon(V(x,0,z));pontoon(V(-x,0,z));}
  deck(-gap+offx,gap+offx,off);
  for(int k=0;k<6;k++)pontoon(V(mix(-gap,gap,(k+.5f)/6)+offx,0,z+off));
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
    int nf=int(n*sc.rivetFill);for(int k=1;k<min(n,nf);k++){V q=a+dir*(k*.42f);for(float s:{-1.f,1.f}){V o=q+u*(r*.98f)+w*(s*r*.5f);
     S.oval(o,V(.05f*fade),steelC*.9f,tag,Axes{},4);}}}}
 }
 float prog(float p,int N,int k,int m){if(p>=.999f)return 1;return clip((p*N-k-m*.16f)/.36f,0,1);}   // member m of panel k appears in order
 void panel(float xa,float xb,float z,int tag,float p,int N,int k,bool ktype,bool towerSide){
  float ya=yb(xa),yb2=yb(xb),ta=yt(xa),tb=yt(xb);
  V A(xa,ya,z),B(xb,yb2,z),At(xa,ta,z),Bt(xb,tb,z);
  member(A,B,.95f,tag,prog(p,N,k,0),8);
  member(At,Bt,1.0f,tag,prog(p,N,k,1),8);
  if(!towerSide)member(B,Bt,.62f,tag,prog(p,N,k,2),6);
  if(sc.hoods&&!towerSide&&abs(xb)<TOWX&&!(gHoodSkip&&abs(xb+57.33f)<.1f&&z>0)){id();box(V(xb,yb2+.75f,z),V(.95f,.75f,.95f),col(0x6f7a78),HOOD);box(V(xb,yb2+1.52f,z),V(1.f,.04f,1.f),col(0x5d6664),HOOD);}   // steel protective hood at the hanger base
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
  if(sc.noBridge)return;
  for(int s:{-1,1}){
   float sx=float(s);
   id();if(gCut&&s<0)box(V(sx*TOWX,2.5f,-7.f),V(12.4f,3.5f,20.5f),concC,CONC);else box(V(sx*TOWX,2.5f,0),V(24,3.5f,15),concC,CONC);           // monolith (caisson top)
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
  // large load-path arrows (amber, readable): weight at the tip, carried down the tower, held by the anchor arm
  auto arrow=[&](V a,V b,float r){id();V d=unit(b-a);V hb=b-d*(r*4.f);rod(a,hb,r,amber,GLOW,8);V u=unit(cross(d,Z));if(norm2(cross(d,Z))<.01f)u=X;
   for(float sg:{-1.f,1.f})rod(b,hb+u*(sg*r*2.6f),r*.8f,amber,GLOW,6);};
  if(sc.tipArrow>0&&sc.era==1){for(int s:{-1,1}){float sx=s;float x=sx*(TOWX-sc.can*142.f);float L=16*sc.tipArrow;arrow(V(x,yt(x)+6+L,-PLANE-3),V(x,yt(x)+6,-PLANE-3),1.1f);}}
  if(sc.loadArrows>0&&sc.era==1){for(int s:{-1,1}){float sx=s;float k=sc.loadArrows;
    arrow(V(sx*(TOWX+6),yt(TOWX)-6,-PLANE-3),mix(V(sx*(TOWX+6),yt(TOWX)-6,-PLANE-3),V(sx*(ANCX-6),yt(ANCX)+3,-PLANE-3),k),1.1f);
    if(k>.6f)arrow(V(sx*ANCX,yb(ANCX)+12,-PLANE-3),V(sx*ANCX,yb(ANCX)+12-12*ss(.6f,1.f,k),-PLANE-3),1.2f);
    arrow(V(sx*(TOWX-4),yt(TOWX)-10,-PLANE-3),V(sx*(TOWX-4),mix(yt(TOWX)-10,10.f,k),-PLANE-3),1.1f);}}
  if(sc.joint>0&&sc.era==1){for(float z:{-PLANE,PLANE}){id();at(V(0,yb(0),z));ball(V(0),V(1.6f*sc.joint),amber,GLOW,8);at(V(0,yt(0),z));ball(V(0),V(1.6f*sc.joint),amber,GLOW,8);}}
  if(sc.anchorGlow>0){for(int s:{-1,1}){float sx=s;for(float z:{-PLANE,PLANE})for(int k=0;k<3;k++){float y=yb(ANCX)+16-k*5-4*frac(sc.t*.8f);
     id();V c(sx*ANCX,y,z);rod(c+V(-2.5f,2.5f,0),c,.35f,amber,GLOW,6);rod(c+V(2.5f,2.5f,0),c,.35f,amber,GLOW,6);}}}
 }
 // ---------- people, animals and vehicles (from the Hampi world)
 static float gait(float dist){return dist/1.1f*TAU;}
 void person(V p,float yaw,float phase,int i,float stride,float scale=1){
  if(getenv("TRACK")&&!sc.mirror){V q=S.eye.scan(p+Y*1.f);fprintf(stderr,"T %d %.1f %.1f %.2f\n",i,q.x,q.y,q.z);}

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
  at(p,yaw);R.x*=gShipScale;R.y*=gShipScale;R.z*=gShipScale;
  ball(V(0,.3f,0),V(23,2.1f,4.2f),hullC,HULL,18);box(V(0,1.6f,0),V(19,.6f,3.6f),hullC,HULL);
  box(V(0,2.3f,0),V(21,.15f,3.9f),col(0x8a7a62),WOOD);
  box(V(-2,3.6f,0),V(12,1.2f,3.2f),cream2,CONC);box(V(-3,5.0f,0),V(8,.2f,3.5f),cream2*.9f,CONC);
  rod(V(2,3,0),V(2,10.5f,0),1.1f,funnelC,ENAMEL,12);rod(V(2,9.6f,0),V(2,10.6f,0),1.15f,coal,ENAMEL,12);
  rod(V(12,2,0),V(12,14,0),.12f,teakW,WOOD,5);rod(V(-14,2,0),V(-14,12,0),.12f,teakW,WOOD,5);
  if(!sc.mirror&&!gNoSmoke)for(int k=0;k<14;k++){float q=frac(k/14.f+t*.25f+H(seed*30+k)*.04f);V sp=V(2-14*q-3*q*q,11+6*q,1.5f*sin(k*1.9f));
   float r=(.8f+2.8f*q)*(1-q*.5f);ball(sp,V(r,r*.8f,r),mix(V(.25f,.24f,.23f),V(.6f,.6f,.6f),q),SMOKE,8);}
 }
 void countryBoat(V p,float yaw,int seed){
  at(p,yaw);ball(V(0,.2f,0),V(5.f,.7f,1.1f),teakW*.8f,WOOD,12);
  at(p+V(0,.4f,0),yaw);S.pipe(6,8,[&](float u){return Point{world(V(mix(-1.6f,1.4f,u),.9f,0)),col(0x8a6a3e),1.f,CLOTH2};});
 }
 // ---------- explanation objects inside the world (x-ray)
 void ghostPier(float x,float z,float g,float sink){   // a pillar a "normal" bridge would need: amber outline standing in the river
  if(g<=0)return;float top=mix(0.f,14.f,g)-14.f*sink;if(top<=.2f)return;float hw=4.f,hz=7.f;id();
  for(float a:{-1.f,1.f})for(float b:{-1.f,1.f})rod(V(x+a*hw,-1,z+b*hz),V(x+a*hw,top,z+b*hz),.32f,amber,GHOST,6);
  for(float y:{top,top*.5f}){rod(V(x-hw,y,z-hz),V(x+hw,y,z-hz),.28f,amber,GHOST,6);rod(V(x-hw,y,z+hz),V(x+hw,y,z+hz),.28f,amber,GHOST,6);
   rod(V(x-hw,y,z-hz),V(x-hw,y,z+hz),.28f,amber,GHOST,6);rod(V(x+hw,y,z-hz),V(x+hw,y,z+hz),.28f,amber,GHOST,6);}
 }
 void crossOut(float x,float z,float k){   // amber strokes through a ghost pillar
  if(k<=0)return;id();V c(x,7,z-8.5f);float L=9.f*k;
  rod(c+V(-L,-L,0),c+V(L,L,0),.7f,col(0xff5a3a),GLOW,6);if(k>.5f){float L2=9.f*ss(.5f,1.f,k);rod(c+V(-L2,L2,0),c+V(L2,-L2,0),.7f,col(0xff5a3a),GLOW,6);}
 }
 void siltFX(){   // slow water and silt building up downstream of one pier (explanation, x-ray)
  float z0=sc.ghostZ,x0=sc.ghostX;
  if(sc.silt>0){float L=mix(10.f,170.f,sc.silt),Wd=mix(5.f,17.f,sc.silt);id();
   at(V(x0,.06f,z0-L*.5f));ball(V(0),V(Wd,.06f,L*.5f),col(0xd69a3a),SILT,24);
   at(V(x0,.08f,z0-L*.35f));ball(V(0),V(Wd*.6f,.07f,L*.32f),col(0xe8b04a),SILT,18);
   at(V(x0,.07f,z0+8.f));ball(V(0),V(Wd*.55f,.05f,10.f*sc.silt+2),col(0xd69a3a),SILT,14);}
  // flow chevrons drift south with the current; behind the pier they crawl (they shrink to nothing at the ends of their run)
  for(int i=0;i<84;i++){float lx=x0+mix(-130.f,130.f,(i%14)/13.f)+H(i+300)*6;float slow=ss(26.f,8.f,abs(lx-x0));
   float v=mix(7.f,1.4f,slow*ss(.0f,.4f,sc.silt+.2f));float L=360;float q=frac(H(i+301)+sc.flowT*v/L);float zc=z0+180-q*L;
   if(zc>z0-10&&zc<z0+10&&abs(lx-x0)<6)continue;float sz=sinf(PI*q);if(sz<.05f)continue;
   id();V c(lx,.3f,zc);float a=4.5f*sz;rod(c+V(-a,0,a),c,.5f*sz,col(0xd8eef6),CHEV,4);rod(c+V(a,0,a),c,.5f*sz,col(0xd8eef6),CHEV,4);}
 }
 void dimLine(float k){   // 457 m between the tower sites, drawn across the river
  if(k<=0)return;id();float y=9.f,z=-14.f;float a=-TOWX,b=mix(-TOWX,TOWX,k);
  rod(V(a,y,z),V(b,y,z),1.1f,amber,GLOW,8);for(float x:{a,b})rod(V(x,y-6,z),V(x,y+6,z),.9f,amber,GLOW,8);
  for(float x:{-TOWX,TOWX}){id();box(V(x,2.f,0),V(14,2.f,14),concC*.9f,CONC);}   // the two tower sites on the banks
 }
 void section(){   // cutaway through the Howrah bank and the tower caisson (plane z=13.5, facing north)
  const float z=13.5f,x0=-300,x1=-213,g=4;
  auto band=[&](float ya,float yb_,V c,float zz){id();rect(V((x0+x1)*.5f,(ya+yb_)*.5f,zz),X*((x1-x0)*.5f),Y*((ya-yb_)*.5f),c,SOIL);};
  band(g,g-4,col(0x7a6448),z);band(g-4,g-15,col(0x6e6a5e),z);band(g-15,g-24.5f,col(0x7d7560),z);band(g-24.5f,-45,col(0xa88a4e),z);   // made ground, soft clay, silty clay, stiff yellow clay
  // the caisson: a hollow concrete box sunk by digging out the ground inside its shafts (26.5 m below ground on the Howrah side)
  float cx0=-TOWX-12.4f,cx1=-TOWX+12.4f,bot=g-26.5f+sc.drop*0;V cc=mix(concC,amber*1.05f,.75f*sc.caisAmber);
  id();rect(V(-TOWX,(g+bot)*.5f,z+.03f),X*12.4f,Y*((g-bot)*.5f),cc,SOIL);
  for(int k=0;k<3;k++){float sx=cx0+1.6f+k*7.7f+3.05f;rect(V(sx,(g+bot+3)*.5f,z+.06f),X*3.05f,Y*((g-bot-3)*.5f),col(0x2d2a24),SOIL);}   // three of the 21 shafts
  rect(V(-TOWX,bot+.8f,z+.07f),X*12.4f,Y*.8f,mix(col(0x8a8478),amber,.5f*sc.caisAmber),SOIL);   // cutting edge and plug
  // the pit edges: a low parapet where the ground is cut
  for(float zz:{z})rect(V((x0+x1)*.5f,g+.02f,zz+.02f),X*((x1-x0)*.5f),Y*.04f,col(0xf3e9d2),GLOW);
  if(sc.footArrow>0){float k=sc.footArrow;auto arrow=[&](V a,V b,float r){V d=unit(b-a);V hb=b-d*(r*4.f);rod(a,hb,r,amber,GLOW,8);V u=unit(cross(d,Z));for(float sg:{-1.f,1.f})rod(b,hb+u*(sg*r*2.6f),r*.8f,amber,GLOW,6);};
   id();arrow(V(-TOWX,70,z+2),V(-TOWX,mix(70.f,bot+3,k),z+2),1.1f);
   if(k>.8f)for(int i=-2;i<=2;i++){float sx=-TOWX+i*5.5f;arrow(V(sx,bot-1,z+2),V(sx,bot-1-6*ss(.8f,1.f,k),z+2),.6f);}}
 }
 void nightSite(){   // 1930s: the Howrah caisson being sunk at night (walls above ground, cranes, work lamps)
  float x=-TOWX,top=4+7.5f-sc.drop;id();
  box(V(x,(top+0)*.5f,0),V(12.4f,(top-0)*.5f,27.6f),concC*.85f,CONC);
  for(int a=0;a<3;a++)for(int b=0;b<7;b++){float sx=x-7.7f+a*7.7f,sz=-23.7f+b*7.9f;rect(V(sx,top+.01f,sz),X*3.05f,Z*3.05f,col(0x161412),CONC);}   // open dredging shafts
  // timber staging and a hut
  for(int k=0;k<8;k++){float zz=-26+k*7.4f;for(float sx:{x-13.6f,x+13.6f}){rod(V(sx,4,zz),V(sx,top+2.5f,zz),.18f,teakW,WOOD,6);}}
  for(float sx:{x-13.6f,x+13.6f}){rod(V(sx,top+2.5f,-26),V(sx,top+2.5f,26),.15f,teakW,WOOD,6);box(V(sx,top+.6f,0),V(.8f,.08f,26.5f),col(0x5a4630),WOOD);}
  box(V(x-34,6,-18),V(5,2,3.5f),col(0x6a5a48),WOOD);box(V(x-34,8.3f,-18),V(5.4f,.3f,3.9f),col(0x4a3c30),WOOD);
  // derrick cranes (they sway after the drop)
  for(int c=0;c<3;c++){float cxp=x-18+c*18,czp=c==1?-36.f:32.f;float sw=sc.sway*sinf(sc.t*5.5f+c)*(c==1?.6f:1.f);V base(cxp,4,czp);V tip=base+V(sw*2.2f,28,sw*1.3f);
   rod(base,tip,.35f,col(0x2b2a28),IRON,6);rod(base+V(3,0,0),tip,.18f,col(0x2b2a28),IRON,4);rod(base+V(-3,0,0),tip,.18f,col(0x2b2a28),IRON,4);
   V boomEnd=base+V(sw*2.f+(c==1?10.f:-6.f),24,(c==1?14.f:-12.f)+sw);rod(base+Y*3,boomEnd,.25f,col(0x2b2a28),IRON,6);
   rod(boomEnd,boomEnd-Y*(10+2*sw),.05f,coal,IRON,4);}
  // work lamps on poles (they light the site)
  for(int k=0;k<6;k++){float zz=-30+k*12,sx=x+(k%2?16.f:-16.f);rod(V(sx,4,zz),V(sx,13,zz),.12f,col(0x2b2a28),IRON,6);
   at(V(sx,13.3f,zz));ball(V(0),V(.45f,.35f,.45f),col(0xffd890),GLOW,8);id();lamps.push_back(V(sx,13,zz));}
  for(int k=0;k<4;k++){float zz=-22+k*14;at(V(x+(k%2?-11.f:11.f),top+3.2f,zz));ball(V(0),V(.3f),col(0xffc870),GLOW,8);id();lamps.push_back(V(x+(k%2?-11.f:11.f),top+3,zz));}
  // dust when the ground gives way
  if(sc.dust>0&&!sc.mirror)for(int k=0;k<70;k++){float a=H(k+600)*TAU,r0=13+H(k+601)*6;float q=clip(sc.dust-H(k+602)*.25f,0,1);if(q<=0)continue;
   V c(x+cosf(a)*r0*1.2f,4+q*mix(3.f,12.f,H(k+603)),sinf(a)*r0*2.1f);float rr=(1.2f+4.5f*q)*(1-.45f*q);at(V(0));ball(c,V(rr,rr*.8f,rr),mix(col(0x9a8a72),col(0x5a5248),q),SMOKE,8);}
 }
 void flatcars(float xFront,float z){   // wagons of steel plates from Tata Steel (TISCROM), behind a locomotive
  train(xFront,z,11);
 }
 void tram(float x,float z){   // the first vehicle across: a single tram at night, lit inside (generic period tram, not a specific car)
  at(V(x,yb(x)+.35f,z));
  box(V(0,1.75f,0),V(6.6f,1.35f,1.1f),col(0x3f3a2c),ENAMEL);box(V(0,3.2f,0),V(6.8f,.14f,1.2f),col(0x2a2620),ENAMEL);
  for(int k=0;k<9;k++)for(float sd:{-1.f,1.f})rect(V(-5.6f+k*1.4f,2.05f,sd*1.12f),X*.55f,Y*.55f,col(0xffd27a),GLOW);
  for(float sd:{-1.f,1.f})rect(V(sd*6.62f,2.05f,0),Z*.75f,Y*.5f,col(0xffd27a),GLOW);
  at(V(x-5.f,yb(x)+.35f,z));ball(V(-1.8f,1.3f,0),V(.22f),col(0xfff0c8),GLOW,8);
  at(V(x,yb(x)+.35f,z));rod(V(1.5f,3.3f,0),V(5.5f,6.4f,0),.05f,coal,IRON,4);   // trolley pole
  for(float dx:{-4.5f,4.5f})for(float sd:{-1.f,1.f})hoop(V(dx,.45f,sd*.75f),X*.38f,Y*.38f,.06f,coal,IRON);
  id();lamps.push_back(V(x,yb(x)+2.f,z));lamps.push_back(V(x-5,yb(x)+2.f,z));lamps.push_back(V(x+5,yb(x)+2.f,z));
 }
 void hoodMacro(V p,float side){   // one hanger base, in section: 6 mm steel hood thinning, then a fibreglass cover
  // (the hood here is the same box as on the bridge; in section its wall is shown at true scale: 6 mm thinning to under 3 mm)
  float th=mix(.006f,.0028f,sc.rust);id();
  for(float sd:{-1.f,1.f}){box(V(p.x,p.y+.75f,p.z+sd*(.95f-th*.5f)),V(.95f,.75f,th*.5f),col(0x7c8784),HOOD);}
  box(V(p.x-.95f+th*.5f,p.y+.75f,p.z),V(th*.5f,.75f,.95f),col(0x6f7a78),HOOD);
  box(V(p.x,p.y+1.52f,p.z),V(1.f,.04f,1.f),col(0x5d6664),HOOD);
  if(sc.fglass>0){float y0=mix(p.y+4.f,p.y,ss(0.f,1.f,sc.fglass));box(V(p.x,y0+.62f,p.z),V(1.08f,.62f,1.08f),col(0x6e2a2c),FGLASS);box(V(p.x,y0+1.47f,p.z),V(1.09f,.23f,1.09f),col(0x8d9190),FGLASS);}
 }
 void build(){
  land();
  for(int side:{-1,1}){
   for(int i=0;i<12;i++){float z=-480+i*80+H(i*7+side)*30;if(abs(z-OLDZ)<20||abs(z)<20||inPit(side*bankX(z),z,8))continue;ghat(side*(bankX(z)-2),z,side,8);}
   for(int i=0;i<90;i++){unsigned k=3000+(side>0)*500+i;float z=mix(-900.f,900.f,H(k));if(abs(z)<22||abs(z-OLDZ)<18)continue;
    float x=side*(bankX(z)+mix(14.f,60.f,H(k+1)));if(side<0&&z<-80&&z>-260&&x>-700)continue;if(inPit(x,z,8))continue;
    if(gSite&&length(V(x+TOWX,0,z))<90)continue;if(gSiding&&x<-250&&x>-720&&z>20&&z<120)continue;
    if(i%3==0)palm(V(x,4,z),i);else tree(V(x,4,z),i+side*50,mix(.9f,1.4f,H(k+2)));}
  }
  calcutta();howrahSide();station();
  if(sc.era==3)for(int i=0;i<40;i++){float z=(i%2?1:-1)*(30+(i/2)*7.5f+H(i+7000)*4);float x=-bankX(z)-mix(6.f,22.f,H(i+7001));if(inPit(x,z,6))continue;tree(V(x,4,z),i+7100,mix(1.4f,2.1f,H(i+7002)));}
  if(sc.trainX>-9000){train(sc.trainX,sc.trainZ,7);if(gSiding){id();for(float dz:{-.75f,.75f})box(V(-420,4.05f,sc.trainZ+dz),V(200,.06f,.06f),iron,IRON);box(V(-420,4.01f,sc.trainZ),V(200,.03f,1.6f),col(0x4a4038),EARTH);}}
  if(sc.era==0){id();V a(-262,4.05f,-112),b(-244,4.05f,-70);V d=b-a;float L=length(d);at((a+b)*.5f,-atan2f(d.z,d.x));box(V(0),V(L*.5f+6,.06f,7.f),col(0x8a7c66),DECK);}
  if(sc.era==1){   // construction yard: steel stacks, sheds and stores near the anchorages
   for(int s:{-1,1})for(int q=0;q<10;q++){float x=s*(ANCX+14+H(q*3+s+40)*50),z=-60+H(q*5+s+41)*120;if(abs(z)<20)continue;id();
    if(q%3==0){box(V(x,6,z),V(6,2,4),col(0x8a7a62),WOOD);box(V(x,8.3f,z),V(6.4f,.3f,4.4f),col(0x6a5a48),WOOD);}
    else for(int l=0;l<3;l++)box(V(x,4.5f+l*.7f,z+(l%2)*.3f),V(7,.3f,1.2f+.3f*l),steelC*(.8f+.1f*l),STEEL);}}
  if(sc.era<=1&&!sc.noPontoon){oldBridge();
   for(int i=0;i<16;i++){float x=-bankX(OLDZ)+8+i*5.2f;float z=OLDZ+22+H(i+900)*6;id();box(V(x,.3f,z),V(1.8f,.7f,16.f+4*H(i+901)),teakW*(.8f+.3f*H(i+902)),WOOD);
    box(V(x,1.05f,z),V(1.9f,.08f,16.5f),col(0x8a6a44),WOOD);}
   for(int i=0;i<10;i++){float z=mix(-300.f,250.f,H(i+950));if(abs(z-OLDZ)<40)continue;if(length(V(-bankX(z)+14+H(i+951)*30,0,z)-sc.cam)<120)continue;countryBoat(V(-bankX(z)+14+H(i+951)*30,0,z),H(i+952)*PI,i);}}
  if(sc.era>=1)newBridge();
  for(int i=0;i<5;i++){float gx=-150+i*75.f;if((sc.silt>0||sc.flowT>0)&&abs(gx-sc.ghostX)>1)continue;ghostPier(gx,sc.ghostZ,sc.ghost,sc.ghostSink);crossOut(gx,sc.ghostZ,sc.cross*(1-sc.ghostSink));}
  if(sc.silt>0||sc.flowT>0)siltFX();
  if(sc.dim>0)dimLine(sc.dim);
  if(gCut)section();
  if(sc.tramX>-9000)tram(sc.tramX,-2.5f);
 }
};
Look lookToday(){return {unit(V(-.5f,.42f,-.75f)),V(1.f,.88f,.72f)*1.35f,V(.22f,.25f,.32f),col(0x8a99a9),col(0x4c6482),col(0x8794a1),.5f,0};}   // matched to the 2025 photo: blue-grey sky, olive water
Look look1900(){return {unit(V(.6f,.5f,-.6f)),V(1.f,.88f,.7f)*1.5f,V(.25f,.27f,.33f),col(0xe2d6bf),col(0x7f9cba),col(0xd9cfbd),.85f,0};}
Look lookBuild(){return {unit(V(.45f,.55f,.7f)),V(1.f,.9f,.75f)*1.5f,V(.24f,.27f,.33f),col(0xdcd6c8),col(0x7896b4),col(0xd3cdc2),.7f,0};}   // morning sun from the north-east (summer); construction cameras on the north side
Look lookNight(){return {unit(V(.35f,.75f,.45f)),V(.55f,.62f,.85f)*.33f,V(.05f,.06f,.09f),col(0x1c2638),col(0x070b16),col(0x121926),.55f,1};}   // moonlit, blacked-out
Look lookDusk(){return {unit(V(-.82f,.2f,.3f)),V(1.f,.72f,.48f)*1.45f,V(.2f,.2f,.28f),col(0xe0a878),col(0x4a5f86),col(0xc89a7c),.6f,0};}      // low sun from the west, over Howrah
Look lookWar(){return {unit(V(-.8f,.16f,-.35f)),V(1.f,.66f,.42f)*1.25f,V(.16f,.16f,.22f),col(0xc98d62),col(0x3a4566),col(0xa07a62),.7f,0};}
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
  V lightAt(0,0,0);float lightW=900;std::vector<V> camPath;std::function<void(World&)> special;gCut=false;gNoSmoke=false;gHoodSkip=false;gSite=false;gSiding=false;
  auto shake=[&](Cam q,float k){if(k<=0)return q;V o(fbm(t*9.f,1.3f,2)-.5f,fbm(t*9.f,7.1f,2)-.5f,fbm(t*9.f,3.7f,2)-.5f);q.from+=o*(k*.9f);q.at+=o*(k*.6f);return q;};
  auto platCam=[&](float uu){V p0(-306,4.9f+1.6f,-114.3f),p1(-266,4.9f+1.6f,-111.5f);float wk=ss(0.f,1.f,uu);V pos=mix(p0,p1,wk);pos.y+=.03f*sinf(World::gait(length(p1-p0)*wk));
   V look=mix(mix(V(-282,6.5f,-122),V(-240,6.f,-114),ss(0.f,.4f,uu)),V(-236,4.6f,-74),ss(.55f,1.f,uu));return cam(pos,look+V(0,1.f,0),length(look-pos)*.95f,.001f,0);};
  auto p1900Cam=[&](float uu){Cam c0=cam(V(A("CX",-222),A("CY",14.f),OLDZ+A("CZ",-12.f)),V(A("AX",-120),A("AY",-6.f),OLDZ+A("AZ",14.f)),A("CW",110));
   return lerpC(c0,cam(c0.from+V(A("MX",10),-1.f,0),c0.at+V(A("MX",10),0,0),c0.width),soft(uu));};
  if(shot=="o1"){         // hook: opens matched to the 2025 photo (telephoto from the river), then pushes in on the Howrah tower and the open river
   sc.era=3;float e=ss(A("E0",.12f),1.f,u);
   Cam m=cam(V(A("PX",-150),A("PY",4.3f),A("PZ",1150)),V(-228,A("AY",37.f),0),A("PW",269));
   c=lerpC(m,cam(V(-150,5,250),V(-185,36,0),150),e*e*(3-2*e));lightAt=V(-150,0,0);lightW=700;
  }else if(shot=="o2"){   // under the deck, along open water from bank to bank
   sc.era=3;float e=soft(u);
   c=lerpC(cam(V(-120,12,-40),V(230,12,0),300),cam(V(-100,2.6f,-4),V(230,9,0),330),e);lightAt=V(0,0,0);lightW=800;
  }else if(shot=="dbg"){sc.era=3;c=cam(V(A("X",-110),A("Y0",2.4f),A("Z",-3)),V(A("X",-110)+A("DX",1),A("UY",30),A("Z",-3)+A("DZ",0)),A("W",40));
  }else if(shot=="o3"){   // low from the water, up at the Howrah tower and its arm over the empty river
   sc.era=3;float e=soft(u);
   c=lerpC(cam(V(-150,3,-58),V(-215,55,2),95),cam(V(-142,3,-52),V(-212,58,2),92),e);lightAt=V(-200,0,0);lightW=300;
  }else if(shot=="p1900"){   // matched to the 1905 postcard (card band in the middle of the frame)
   sc.era=0;LK=look1900();c=p1900Cam(u);lightAt=V(-150,0,OLDZ);lightW=300;
   for(int q=0;q<=12;q++)camPath.push_back(p1900Cam(q/12.f).from);
  }else if(shot=="plat"){
   // 1900: off the train at Howrah, POV gliding along the platform and out toward the bridge
   sc.era=0;LK=look1900();c=platCam(u);lightAt=V(-290,0,-100);lightW=260;
   for(int q=0;q<=24;q++)camPath.push_back(platCam(q/24.f).from);
   sc.trainX=mix(-279.f,-268.f,1-sq(1-ss(0.f,.5f,u)));   // easing to a halt beside the platform
  }else if(shot=="c11"){   // construction: from behind the Howrah anchorage, along the bridge axis: foundations, the tower rising, the far tower across the river
   sc.era=1;LK=lookBuild();
   sc.tow=ss(A("TW0",1.f),A("TW1",2.6f),t);sc.anc=ss(A("AN0",2.4f),A("AN1",3.f),t);sc.can=0;sc.sus=0;
   c=lerpC(cam(V(-150,10,92),V(-226,38,0),125),cam(V(-128,14,118),V(-236,40,0),165),soft(u));lightAt=V(-150,0,0);lightW=700;
  }else if(shot=="c12"){   // cantilever arms advance panel by panel; load path; simplified balance demo; anchor arms hold the back
   sc.era=1;LK=lookBuild();sc.tow=1;sc.anc=1;
   sc.can=ss(A("CA0",.9f),A("CA1",6.3f),t)*.999f+(t>A("CA1",6.3f)?.001f:0);
   sc.demo=ss(A("DM0",3.4f),A("DM0",3.4f)+.6f,t)*(1-ss(A("BL",5.8f),A("BL",5.8f)+.8f,t));
   sc.tipArrow=ss(A("DM0",3.4f)-.2f,A("DM0",3.4f)+.4f,t);
   sc.anchorGlow=ss(A("BL",5.8f)-.2f,A("BL",5.8f)+.3f,t);sc.loadArrows=ss(A("BL",5.8f)-.1f,A("BL",5.8f)+.9f,t);
   sc.xr=.55f*ss(.2f,1.f,t);sc.hlC=ss(A("CA0",.9f),A("CA0",.9f)+.5f,t)*(1-.6f*sc.anchorGlow);sc.hlT=0;
   float e=ss(.05f,.6f,u);
   c=lerpC(cam(V(-140,36,62),V(-205,44,0),75),cam(V(-80,44,200),V(-220,40,0),205),e);lightAt=V(-200,0,0);lightW=500;
  }else if(shot=="c13"){   // close on the two halves of the suspended span as they meet, then the joint
   sc.era=1;LK=lookBuild();sc.tow=1;sc.anc=1;sc.can=1;sc.sus=ss(A("SU0",.6f),A("SU1",3.5f),t);sc.noPontoon=false;
   sc.joint=ss(A("SU1",3.5f)-.05f,A("SU1",3.5f)+.2f,t)*(1-ss(A("SU1",3.5f)+.4f,A("SU1",3.5f)+1.f,t));
   sc.xr=.45f;sc.hlS=1;
   c=lerpC(cam(V(-20,34,120),V(0,27,0),210),cam(V(-9,31,62),V(0,27,0),95),soft(ss(0.f,.85f,u)));lightAt=V(0,0,0);lightW=260;
  }else if(shot=="c14"){   // the reveal: completed bridge from upstream, river untouched, a ship passes under (pontoon gone, 1943)
   sc.era=1;LK=lookBuild();sc.tow=sc.anc=sc.can=sc.sus=1;sc.noPontoon=true;
   c=lerpC(cam(V(-9,31,62),V(0,27,0),95),cam(V(170,18,190),V(-110,42,0),210),soft(ss(0.f,.85f,u)));lightAt=V(0,0,0);lightW=900;
   shipX=0;
  }
  else if(shot=="fl6"){   // 1900, on the floating bridge: the pontoons rise and fall
   sc.era=0;LK=look1900();sc.bob=.2f*sinf(t*1.15f+.4f)+.06f*sinf(t*2.3f);
   auto pc=[&](float uu){float x=mix(-80.f,-71.f,uu);V pos(x,2.6f+.25f+1.6f,OLDZ-5.8f);float fl=ss(A("FL",1.f)-.3f,A("FL",1.f)+.9f,uu*D);
    V look=mix(V(x+45,3.4f,OLDZ-3.f),V(x+4.f,-.2f,OLDZ-16.5f),fl);return std::pair<V,V>(pos,look);};
   auto pr=pc(u);V pos=pr.first;pos.y+=sc.bob;c=cam(pos,pr.second,length(pr.second-pos)*.95f,.001f,0);lightAt=V(-150,0,OLDZ);lightW=200;
   for(int q=0;q<=20;q++)camPath.push_back(pc(q/20.f).first);
  }else if(shot=="sh7"){  // the steamer comes; the centre section is floated out; the crowd waits
   sc.era=0;LK=look1900();sc.hold=1;float op=A("OP",2.f);sc.open=ss(op-.2f,op+2.2f,t);sc.bob=.12f*sinf(t*1.15f);
   Cam c0=cam(V(-56,6.8f,OLDZ+4.5f),V(10,2.2f,OLDZ-22),78),c1=cam(V(-58,6.6f,OLDZ+4.f),V(6,2.5f,OLDZ-18),70);c=lerpC(c0,c1,soft(u));lightAt=V(-20,0,OLDZ-30);lightW=240;
   float zs=OLDZ-24.f+A("SV",7.f)*(t-(op+2.6f));ships.push_back({V(-12,0,zs),-PI/2,0,46,.85f});
   for(int q=0;q<=8;q++)camPath.push_back(mix(c0.from,c1.from,q/8.f));
  }else if(shot=="gp8"){  // why not pillars? crane up from the waiting crowd; ghost pillars rise upstream
   sc.era=0;LK=look1900();sc.hold=1;sc.open=1;sc.ghostZ=-10;sc.ghost=ss(A("GP",1.f)-.4f,A("GP",1.f)+1.2f,t);sc.xr=.0f;
   Cam g0=cam(V(-60,5.2f,OLDZ-8),V(-20,7,OLDZ+40),60),g1=cam(V(-130,24,OLDZ-26),V(-10,5,-10),140);
   c=lerpC(g0,g1,soft(u));lightAt=V(-40,0,-30);lightW=320;
   for(int q=0;q<=8;q++)camPath.push_back(lerpC(g0,g1,soft(q/8.f)).from);
   float zs=OLDZ-24.f+7.f*(t+A("SHT",6.f));ships.push_back({V(-12,0,zs),-PI/2,0,46,.85f});
  }else if(shot=="sl9"){  // x-ray: ships need the channel; one pier slows the water and silt builds up behind it
   sc.era=0;LK=look1900();sc.open=1;sc.hold=1;sc.ghostZ=-10;sc.ghostX=0;sc.ghost=1;sc.flowT=t+20;sc.silt=ss(A("MUD",3.f)-1.5f,A("MUD",3.f)+2.5f,t);sc.xr=.45f;
   c=lerpC(cam(V(95,85,180),V(0,0,-40),175),cam(V(80,105,170),V(0,0,-50),200),soft(u));lightAt=V(0,0,-30);lightW=320;
   for(int i=0;i<3;i++){float z=330-8.f*t-170*i;float dz=z+10;float sw=52.f*expf(-sq(dz/85.f))*(i==0?1.f:.0f);float dx=-34.f*(-2*dz/6400.f)*expf(-sq(dz/80.f))*(i==0?1.f:0.f);
    float yaw=PI/2+atan2f(dx*8.f,8.f)*0.f;ships.push_back({V(-8+sw+i*0.f,0,z),PI/2-atan2f(-dx,1.f),0,46,.85f});}
  }else if(shot=="en10"){ // today, no bridge: you are the engineer; 457 m to cross without pillars
   sc.era=3;sc.noBridge=true;sc.ghostZ=0;sc.ghost=1-ss(A("XO",1.5f)+1.6f,A("XO",1.5f)+2.4f,t)*0;sc.cross=ss(A("XO",1.5f),A("XO",1.5f)+.8f,t);
   sc.ghostSink=ss(A("XO",1.5f)+1.4f,A("XO",1.5f)+2.4f,t);sc.dim=ss(A("DIM",4.f)-.3f,A("DIM",4.f)+1.1f,t);
   c=lerpC(cam(V(-196,30,-112),V(80,6,10),150),cam(V(-188,27,-104),V(80,7,10),135),soft(u));lightAt=V(0,0,0);lightW=700;
  }else if(shot=="lk15"){ // the finished bridge, slow orbit (like prompt over it)
   sc.era=1;LK=lookBuild();sc.tow=sc.anc=sc.can=sc.sus=1;sc.noPontoon=true;
   c=lerpC(cam(V(170,18,190),V(-110,42,0),210),cam(V(60,24,280),V(-90,40,0),235),soft(u));lightAt=V(0,0,0);lightW=900;
   float zs=-150.f+11.f*(t+A("SH0",5.f));ships.push_back({V(40,0,zs),-PI/2,0,46});
  }else if(shot=="fd16"){ // x-ray: down from the tower into the ground: the caisson, 26.5 m deep on the Howrah side
   sc.era=3;gCut=true;sc.footArrow=ss(A("FA",1.f),A("FA",1.f)+1.6f,t);sc.caisAmber=ss(A("TH",3.f)-.3f,A("TH",3.f)+.6f,t);sc.xr=.35f*ss(0.f,1.5f,t);
   c=lerpC(cam(V(-268,24,92),V(-232,50,0),78),cam(V(-258,-4,82),V(-236,-6,0),74),soft(ss(0.f,.8f,u)));lightAt=V(-240,0,0);lightW=260;
  }else if(shot=="dr17"){ // night, 1930s: the caisson sinking; the ground gives way and it drops two feet
   sc.era=1;sc.noBridge=true;gSite=true;LK=lookNight();float dr=A("DR",3.f);sc.drop=.6f*ss(dr-.05f,dr+.3f,t);sc.dust=ss(A("GV",1.5f)-.2f,dr+2.5f,t)*.35f+ss(dr-.05f,dr+2.2f,t)*.65f;
   sc.sway=ss(dr,dr+.25f,t)*(1-ss(dr+.4f,dr+3.f,t));
   c=lerpC(cam(V(-270,26,-34),V(-229,6,0),70),cam(V(-266,24,-31),V(-229,6.5f,0),62),soft(u));c=shake(c,.9f*ss(dr-.05f,dr+.1f,t)*(1-ss(dr+.2f,dr+1.6f,t)));lightAt=V(-228,0,0);lightW=160;
   special=[=](World&w){w.nightSite();for(int i=0;i<16;i++){float a=H(i+800)*TAU;float r=mix(15.f,24.f,H(i+801));V p(-TOWX+cosf(a)*r,4.f,sinf(a)*r*1.6f);
     if(abs(p.x+TOWX)<13.8f&&abs(p.z)<28)continue;float wk=H(i+802)<.4f?1.f:0.f;V d(cosf(H(i+803)*TAU),0,sinf(H(i+803)*TAU));p+=d*(wk*.9f*(t+A("T0",0)-A("T0",0)));
     float yaw=wk>0?-atan2f(d.z,d.x):H(i+804)*TAU+(t>dr?.6f*ss(dr,dr+.6f,t):0.f);w.person(p,yaw,World::gait(.9f*t)*wk+i,i+3000,wk*.6f);}};
  }else if(shot=="war20"){// wartime dusk: steel plates arrive by train; a cargo ship turns back
   sc.era=1;LK=lookWar();sc.tow=1;sc.anc=1;sc.can=.62f;sc.sus=0;sc.flat=true;sc.noPontoon=false;
   sc.trainX=mix(-400.f,-300.f,1-sq(1-ss(0.f,.85f,u)));sc.trainZ=52;gSiding=true;
   c=lerpC(cam(V(-372,8.f,108),V(-262,24,8),112),cam(V(-368,8.5f,104),V(-258,25,8),116),soft(u));lightAt=V(-290,0,40);lightW=330;
   float a=PI*.95f*ss(0.f,1.f,u);V sp(70+60*cosf(PI-a),0,-330+60*sinf(PI-a)*0+60*sinf(a));ships.push_back({sp,-PI/2+a,0,46});
  }else if(shot=="rv21"){ // rivets: a red-hot rivet is driven home at a node; rows of rivets fill in along the members
   sc.era=1;LK=lookBuild();sc.tow=sc.anc=sc.can=1;sc.sus=.5f;float rv=A("RV",1.f);sc.rivetFill=ss(rv+.3f,D,t)*.92f+.08f;
   float nx=-(ANCX-3*99.f/7);V node(nx,yt(nx),-PLANE-1.05f);
   c=lerpC(cam(node+V(1.6f,.4f,-5.2f),node+V(-.2f,-.1f,0),4.4f),cam(node+V(1.1f,.3f,-3.9f),node+V(-.1f,-.1f,0),3.3f),soft(u));lightAt=node;lightW=40;
   special=[=](World&w){float h=ss(rv-.9f,rv-.6f,t);float cool=ss(rv-.2f,rv+1.4f,t);if(h>0){V hc=mix(col(0xfff2b0)*1.3f,col(0xff5a1a),ss(0.f,.5f,cool));hc=mix(hc,steelC*.6f,ss(.45f,1.f,cool));
     w.id();w.at(node+V(.0f,.15f,-.04f));w.ball(V(0),V(.11f,.11f,.06f),hc,cool<.6f?GLOW:STEEL,10);
     if(cool<.6f)lamps.push_back(node+V(0,.15f,-.5f));}
    float hm=sinf(t*38.f)*.035f*ss(rv-.7f,rv-.5f,t)*(1-ss(rv+.2f,rv+.5f,t));V gp=node+V(.0f,.15f,-.55f-hm);w.id();w.rod(gp,gp+V(-.4f,.35f,-1.1f),.12f,col(0x2a2a28),IRON,10);
    for(int g=0;g<5;g++)for(int r=0;r<4;r++){if(g*4+r>=int(20*sc.rivetFill))continue;w.at(node+V(-.6f+g*.3f,-.45f+r*.3f,-.02f));w.ball(V(0),V(.07f,.07f,.045f),steelC*.72f,STEEL,8);}};
  }else if(shot=="tr22"){ // 3 Feb 1943, at night: one lit tram crosses the dark bridge alone
   sc.era=1;LK=lookNight();sc.tow=sc.anc=sc.can=sc.sus=1;sc.noPontoon=true;sc.tramX=A("TX0",48.f)-8.f*t;
   c=lerpC(cam(V(70,7,72),V(22,13.5f,0),80),cam(V(52,7.5f,66),V(6,13.5f,0),74),soft(u));lightAt=V(0,0,0);lightW=500;
  }else if(shot=="cb23"){ // today, the same crossing on the steel deck; the steamer slides right underneath us
   sc.era=3;sc.hoods=true;float un=A("UN",3.f);
   auto pc=[&](float uu){float x=mix(-150.f,-141.f,uu);V pos(x,yb(x)+.2f+1.6f,-14.6f);float dn=ss(un-3.f,un-1.4f,uu*D);
    V look=mix(V(x+40,yb(x)+1.f,-14.f),V(x+8.f,0.f,-46.f),dn);return std::pair<V,V>(pos,look);};
   auto pr=pc(u);c=cam(pr.first,pr.second,length(pr.second-pr.first)*.95f,.001f,0);lightAt=V(-140,0,-15);lightW=220;
   for(int q=0;q<=20;q++)camPath.push_back(pc(q/20.f).first);
   float zs=-38.f+7.f*(t-un);ships.push_back({V(-133,0,zs),-PI/2,0,46,.8f});gNoSmoke=true;
  }else if(shot=="dk24"){ // dusk: along the footway to a hanger base
   sc.era=3;sc.hoods=true;LK=lookDusk();
   auto pc=[&](float uu){V p0(-22,yb(22)+1.75f,14.7f),p1(-50.5f,yb(50)+1.65f,15.2f);float e=soft(uu);V pos=mix(p0,p1,e);
    V look=mix(V(-80,yb(80)+1.6f,14.3f),V(-57.33f,yb(57)+1.2f,11.6f),ss(.35f,1.f,uu));return std::pair<V,V>(pos,look);};
   auto pr=pc(u);c=cam(pr.first,pr.second,length(pr.second-pr.first)*.95f,.001f,0);lightAt=V(-45,0,10);lightW=160;
   for(int q=0;q<=20;q++)camPath.push_back(pc(q/20.f).first);
  }else if(shot=="hd25"){ // x-ray macro: the steel hood at the hanger base thins; a fibreglass cover slides over it
   sc.era=3;sc.hoods=true;LK=lookDusk();sc.rust=ss(.2f,A("HF",3.f),t);sc.fglass=ss(A("FG",5.f)-.2f,A("FG",5.f)+1.3f,t);
   float hx=-57.33f;V hp(hx,yb(hx),11.6f);
   Cam h0=cam(hp+V(5.8f,2.4f,5.9f),hp+V(0,.9f,0),4.6f),h1=cam(hp+V(4.3f,1.9f,4.2f),hp+V(0,.85f,0),3.2f);c=lerpC(h0,h1,soft(u));lightAt=hp;lightW=14;
   for(int q=0;q<=4;q++)camPath.push_back(lerpC(h0,h1,q/4.f).from);
   gHoodSkip=true;special=[=](World&w){w.hoodMacro(hp+V(0,0,0),1);};
  }else if(shot=="en26"){ // the bridge today pulls back into the 2025 photograph's frame (it then dissolves into the photo)
   sc.era=3;float e=ss(0.f,A("E1",.85f),u);e=e*e*(3-2*e);
   Cam m=cam(V(-150,4.3f,1150),V(-228,37,0),269);
   c=lerpC(cam(V(-150,5,250),V(-185,36,0),150),m,e);lightAt=V(-150,0,0);lightW=700;
  }
  if(sc.era<=1){   // pontoon era: crowd and traffic on the old bridge
  }
  if(shot=="o1"||shot=="o2"||shot=="o3"){float zs=-260.f+11.f*(t+A("SH0",21));ships.push_back({V(A("SHIPXX",60),0,zs),-PI/2,0,46});}
  if(shot=="c14"){float zs=-150.f+11.f*(t+A("SH0",0));ships.push_back({V(40,0,zs),-PI/2,0,46});}
  bool photoBoat=shot=="o1"||shot=="en26";
  sc.cam=c.from;
  auto setup=[&](Stage&S,bool mir){Cam q=c;if(mir){q.from.y=-q.from.y;q.at.y=-q.at.y;S.clipOn=true;S.clipY=0;}
   S.aim(q.from,q.at,q.width);V ls=LK.sun;if(ls.y<.1f)ls=unit(V(ls.x,.1f,ls.z));S.light(ls,lightAt,lightW,mir?2048:6144);S.focusP=c.fP;S.focusN=c.fN;};
  // camera path of this shot (sampled) so that no character's path ever comes closer than ~3 m to the lens:
  // characters are kept or excluded for the WHOLE shot (persistent), never culled per frame
  auto populate=[&](World&wd){
   Scene&s=wd.sc;float tc=s.tCrowd;if(getenv("TRACK"))fprintf(stderr,"F %.4f\n",t);
   auto nearCam=[&](auto posAt){for(V cp:camPath){for(float q=0;q<=1.001f;q+=.1f){(void)q;}}return false;};(void)nearCam;
   auto clearOfCam=[&](auto posAt){for(size_t i=0;i<camPath.size();i++){float tt=D*i/max(1.f,float(camPath.size()-1));V p=posAt(tt+A("T0",0));if(length(V(p.x-camPath[i].x,0,p.z-camPath[i].z))<2.2f)return false;}return true;};
   auto deckY=[&](float x){float ax=abs(x);return ax>238?4.1f:ax>87?mix(2.6f,5.f,ss(87.f,233.f,ax)):2.6f;};
   if(s.era<=1&&!s.noPontoon){float z=OLDZ;
    for(int i=0;i<420;i++){unsigned k=40000+i*13;float dir=H(k)<.5f?-1:1,sp=mix(.9f,1.4f,H(k+1));float x0=mix(-262.f,262.f,H(k+2));float zz=z+mix(-8.4f,8.4f,H(k+3));
     float gate=33.f+H(k+6)*9.f;bool waits=false;
     float xs0=x0+dir*sp*A("T0",0);bool app=xs0*dir<0;
     auto posAt=[&](float tt){float x=x0+dir*sp*tt;if(s.hold&&app){float xs=-dir*gate;if((x-xs)*dir>0)x=xs;}return V(x,deckY(x)+.25f,zz);};
     if(s.hold&&(abs(xs0)<36||(app&&abs(xs0)<gate+.5f)))continue;   // nobody on the centre section once it is being opened (decided for the whole shot)
     if(!clearOfCam(posAt))continue;V p=posAt(tc);waits=s.hold&&abs(abs(p.x)-gate)<.01f;
     wd.person(p,dir<0?PI:0.f,waits?0.f:World::gait(sp*tc)+i,i,waits?0.f:.7f,H(k+4)<.1f?.75f:1);}
    for(int i=0;i<22;i++){unsigned k=50000+i*7;float dir=i%2?1:-1;float x0=mix(-250.f,250.f,H(k));float zz=z+dir*2.6f;
     float gate=40.f+H(k+3)*14.f;
     float xs0=x0+dir*2.2f*A("T0",0);bool app=xs0*dir<0;
     auto posAt=[&](float tt){float x=x0+dir*2.2f*tt;if(s.hold&&app){float xs=-dir*gate;if((x-xs)*dir>0)x=xs;}return V(x,deckY(x)+.25f,zz);};
     if(s.hold&&(abs(xs0)<42||(app&&abs(xs0)<gate+.5f)))continue;if(!clearOfCam(posAt))continue;V p=posAt(tc);
     if(i%3==0)wd.handcart(p,dir<0?PI:0.f,2.f*tc,i);else wd.carriage(p,dir<0?PI:0.f,2.2f*tc,i);}
   }
   if(s.era==3&&!s.noBridge){
    auto roadY=[&](float x){float ax=abs(x);return ax>ENDX?mix(yb(ENDX),4.f,ss(ENDX,ENDX+80,ax)):yb(x);};
    for(int i=0;i<170;i++){unsigned k=70000+i*7;float dir=i%2?1:-1;float lane=dir*mix(1.8f,9.f,H(k));float sp=mix(6.f,11.f,H(k+1));
     float x0=mix(-1700.f,1700.f,H(k+2));auto posAt=[&](float tt){float x=x0+dir*sp*tt;return V(x,roadY(x)+.35f,lane);};
     V p=posAt(tc);if(abs(p.x)>440)continue;   // beyond the approach ramps the road runs into the city streets
     if(!clearOfCam(posAt))continue;
     float r=H(k+3);V cl=r<.45f?col(0xf2c21a):r<.65f?col(0x2f6db0):r<.8f?col(0xd9d4c8):col(0xb8442c);V hs=r>=.45f&&r<.65f?V(5.5f,1.6f,1.25f):V(2.2f,.75f,.9f);
     wd.id();wd.box(V(p.x,p.y+hs.y,lane),hs,cl,ENAMEL);}
    for(int i=0;i<300;i++){unsigned k=80000+i*5;float dir=i%2?1:-1;float sp=mix(1.1f,1.45f,H(k+2));float x0=mix(-800.f,800.f,H(k));float z=dir*mix(12.8f,15.6f,H(k+1));
     auto posAt=[&](float tt){float x=x0+dir*sp*tt;return V(x,roadY(x)+.2f,z);};V p=posAt(tc);if(abs(p.x)>380)continue;
     if(!clearOfCam(posAt))continue;
     wd.person(p,dir<0?PI:0.f,World::gait(sp*tc)+i,i+1200,.7f);}
   }
   if(s.era==0){
    // one route network: platform -> platform end -> road -> bridge deck; every walker has a fixed id, look and start offset
    auto route=[&](float zp,float sdist,float side)->V{
     V pts[6]={V(-470,4.9f,zp),V(-268,4.9f,zp),V(-260,4.1f,-108+side),V(-242,4.1f,-76+side*.6f),V(-232,5.f,OLDZ-2+side*.5f),V(120,2.85f,OLDZ-2+side*.5f)};
     float d=sdist;for(int q=0;q<5;q++){float L=length(pts[q+1]-pts[q]);if(d<=L||q==4){V p=mix(pts[q],pts[q+1],min(1.f,d/L));if(q>=4)p.y=deckY(p.x)+.25f;return p;}d-=L;}return pts[5];};
    for(int i=0;i<260;i++){unsigned k=60000+i*11;int kp=int(H(k+1)*3);float zp=-95.5f-18*kp+mix(-1.8f,1.8f,H(k+2));float side=mix(-3.5f,3.5f,H(k+5));
     float sp=mix(.95f,1.35f,H(k+3));float s0=mix(0.f,330.f,H(k));bool standing=H(k+4)<.18f&&s0<200;
     auto posAt=[&](float tt){return route(zp,s0+(standing?0:sp*tt),side);};
     if(!clearOfCam(posAt))continue;
     V p=posAt(tc),pn=posAt(tc+.2f);V d=pn-p;float yaw=standing?(H(k+6)*2-1)*1.2f:-atan2f(d.z,d.x);
     wd.person(p,yaw,World::gait(sp*tc)+i,i+900,standing?0:.7f,H(k+7)<.1f?.75f:1);
     if(H(k+8)<.25f&&!standing){wd.at(p,yaw);wd.box(V(0,1.92f,0),V(.35f,.18f,.25f),H(k+9)<.5f?col(0x6a3f24):col(0x3d4a5a),WOOD);}}   // porters' head loads
    for(int i=0;i<70;i++){unsigned k=67000+i*5;int kp=int(H(k)*3);float zc=-95.5f-18*kp;float x=mix(-330.f,-268.f,H(k+1));float side=(H(k+2)<.5f?-1:1)*mix(1.5f,2.3f,H(k+3));
     V p(x,4.9f,zc+side);bool ok=true;for(V cp:camPath)if(length(V(p.x-cp.x,0,p.z-cp.z))<1.6f)ok=false;if(!ok)continue;
     wd.person(p,(H(k+4)*2-1)*2.5f+.4f*sinf(tc*.5f+i),0,i+1900,0,H(k+5)<.12f?.75f:1);}
    for(int i=0;i<5;i++){float s0=mix(200.f,320.f,H(i+66000));auto posAt=[&](float tt){return route(-110,s0+2.f*tt,i%2?2.5f:-2.5f);};if(!clearOfCam(posAt))continue;
     V p=posAt(tc),pn=posAt(tc+.2f);V d=pn-p;wd.carriage(p,-atan2f(d.z,d.x),2.f*tc,i+30);}
   }
  };
  // mirror pass for the river (half resolution)
  Stage M(w/2,h/2,1);setup(M,true);
  {World mw{M,V(0),Axes{},sc};mw.sc.mirror=true;mw.build();
   for(auto&sh:ships){gShipScale=sh.scale;mw.steamer(sh.p,sh.yaw,3,t);}gShipScale=1;lamps.clear();
   M.resolve([&](int k,V p,V N,V E,Film a){V cc=a.c;float n=sat(dot(N,LK.sun));V o=cc*(LK.key*n*M.shade(p,.08f,1.2f)+LK.fill);
    if(a.tag==GLOW||a.tag==GHOST)o=cc*1.8f;float d=M.z[k];return mix(o,LK.hazeC,(1-expf(-d*c.haze*LK.haze))*.9f);},[&](V d){return skyC(d);});}
  Frame refl=M.image;refl.blur(1,1);
  Stage S(w,h,2);setup(S,false);
  if(getenv("LABELS")){   // label anchors for leader lines (screen px at this stage's resolution)
   auto P=[&](const char*n,V q){V e=S.eye.scan(q);fprintf(stderr,"L %s %.1f %.1f %.2f %d %d\n",n,e.x,e.y,e.z,S.eye.w,S.eye.h);};
   fprintf(stderr,"F %.4f\n",t);
   P("tower",V(-TOWX,yt(TOWX)*sc.tow,-PLANE));
   P("arm",V(-(TOWX-max(sc.can,.05f)*71.f),yt(TOWX-max(sc.can,.05f)*71.f)*.8f,-PLANE));
   P("anchor",V(-(TOWX+50),yt(TOWX+50)*.75f,-PLANE));
   P("span",V(-43,yt(43)*.9f,-PLANE));
  }
  World wd{S,V(0),Axes{},sc};wd.build();populate(wd);
  if(photoBoat){wd.countryBoat(V(A("BX",-149),0,A("BZ",1064)),A("BY",.15f),1);wd.at(V(A("BX",-149),0,A("BZ",1064)),A("BY",.15f));wd.person(wd.world(V(-2.6f,.45f,0)),PI*.5f,0,4243,0);}
  for(auto&sh:ships){gShipScale=sh.scale;wd.steamer(sh.p,sh.yaw,3,t);}gShipScale=1;
  if(special)special(wd);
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
    float r3=fbm(p.x*1.6f+9.f,(p.z+t*flow*1.6f)*.9f,2);
    V Nw=unit(V(.09f*r1+.05f*r2+.03f*r3+.07f*wake*sin(p.z*.5f),1.f,.13f*r1-.06f*r2+.04f*r3+.07f*wake*cos(p.x*.5f)));
    V sp=M.eye.scan(V(p.x,0,p.z));float k2=1.f/max(1.f,dd*.03f);float scl=M.w/540.f;
    V mir=sp.z>.01f?refl.sample(clip(sp.x+Nw.x*110.f*k2*scl,0,M.w-2),clip(sp.y+Nw.z*200.f*k2*scl,0,M.h-2)):skyC(reflect(-E,Nw));
    float F=.05f+.95f*powf(1-sat(dot(E,Nw)),5.f);
    V body=sc.era==3?col(0x6a7556)*.8f:col(0x5d5a44)*.62f;   // the Hooghly is silty: more body colour, less mirror
    float refl_=clip(.08f+.5f*F,0,.3f)*(1-.8f*ss(120.f,500.f,dd));
    V out=mix(body,mir,refl_);
    out=mix(out,V(.85f,.83f,.78f),sat(foam*.6f+bankF*.12f));
    float gl=powf(sat(dot(reflect(-E,Nw),LK.sun)),260.f);out+=V(2.f,1.6f,1.1f)*gl*S.shade(p,.12f,1.f)*(1-LK.night);
    return mix(out,LK.hazeC*.95f,(1-expf(-max(0.f,dd-40.f)*c.haze*LK.haze))*.9f);
   }
   float shade=S.shade(p,.06f,1.3f);
   V Rf=reflect(-E,N);
   if(a.tag==GLOW)return cc*2.2f;
   if(a.tag==CHEV)return mix(cc*1.1f,LK.hazeC,.15f);
   if(a.tag==SILT){V o=cc*(.75f+.35f*fbm(p.x*.08f,p.z*.05f,3));float hz=1-expf(-max(0.f,d-30.f)*c.haze*LK.haze);return mix(o,LK.hazeC,hz*.6f);}
   if(a.tag==SOIL){V o=cc*(.82f+.3f*fbm(p.x*.35f,p.y*.9f,3))*(LK.fill*1.6f+LK.key*.45f);if(cc.x>.5f&&cc.y>.5f&&cc.z<.4f)o=cc*1.25f;return o;}
   if(a.tag==GHOST)return cc*1.9f;
   if(a.tag==EARTH){cc=mix(earthC,col(0x6d6448),sat(.5f+.6f*fbm(p.x*.05f,p.z*.05f,3)));
    if(p.y<2.f)cc=mix(col(0x5c5038),cc,ss(-1.f,2.f,p.y));   // wet mud bank
    else{cc=mix(cc,grassC,.45f*ss(.1f,.6f,fbm(p.x*.03f,p.z*.03f,3)));cc=mix(cc,col(0x5a6a38),.35f*ss(.55f,.8f,fbm(p.x*.12f,p.z*.12f,3)));
     cc*=.85f+.25f*fbm(p.x*.6f,p.z*.6f,2);}}
   if(a.tag==STEEL||a.tag==ST_T||a.tag==ST_A||a.tag==ST_C||a.tag==ST_S){cc*=.9f+.12f*fbm3(p*.6f,3);cc=mix(cc,col(0x7a6a58),.12f*ss(.5f,.9f,fbm3(p*.15f,3)));}
   if(a.tag==BLDG){cc*=.9f+.1f*fbm3(p*.3f,3);
    float wx=frac(p.x*.33f+p.z*.33f),wy=frac(p.y*.3f);if(abs(N.y)<.5f&&p.y>6&&wy>.35f&&wy<.75f&&wx>.25f&&wx<.6f)cc*=.45f;}
   if(a.tag==BRICK)cc*=.88f+.14f*fbm3(p*1.3f,3);
   if(a.tag==PAVE){float gx=frac(p.x*.5f),gz=frac(p.z*.5f+.5f*floorf(p.x*.5f));cc*=.9f+.12f*fbm(p.x*.4f,p.z*.4f,2);if(gx<.04f||gz<.04f)cc*=.72f;}
   if(a.tag==DECK){cc*=.9f+.15f*fbm(p.x*.5f,p.z*2.f,2);if(sc.era==0&&abs(N.y)>.7f){float pl=frac(p.x*3.3f);cc*=pl<.08f?.62f:(.94f+.1f*H(unsigned(floorf(p.x*3.3f))+77));}if(sc.era>=1&&abs(abs(p.z)-2.5f)<.08f)cc*=.6f;}
   if(a.tag==LEAF)cc*=.8f+.35f*fbm3(p*1.6f,3);
   if(a.tag==HOOD){float r=fbm3(p*7.f,4),r2=fbm3(p*23.f,3);float k=ss(.62f-.5f*sc.rust,.66f-.5f*sc.rust,r*.7f+r2*.3f)*sat(sc.rust*1.6f+.15f)*(1-ss(.92f,1.f,sc.fglass));
    cc=mix(cc*(.92f+.1f*r2),mix(col(0xb0561e),col(0x6a3014),r2),k);}
   if(a.tag==FGLASS)cc*=.92f+.08f*fbm3(p*9.f,2);
   float ao=1-.85f*S.occlusion(k,N,1.6f);auto ao0=[&](int,Stage&,V){return ao;};
   float n=sat(dot(N,LK.sun));
   V key=LK.key*(n*shade),fill=LK.fill*(.65f+.35f*sat(N.y))+V(.12f,.09f,.06f)*sat(-N.y+.2f);
   V out=cc*(key+fill);
   if(!lamps.empty()){V lw(0);for(V lp:lamps){V dl=lp-p;float r2=norm2(dl);float k=sat(dot(N,dl*(1/sqrtf(r2+1e-4f)))*.7f+.3f)*32.f/(r2+30.f);lw+=V(1.f,.78f,.48f)*k;}out+=cc*lw*(.4f+.6f*ao0(k,S,N));}
   if(a.tag==SMOKE)out=mix(cc*(.6f+.5f*(key.x+fill.x)),LK.hazeC,.25f);
   float shiny=(a.tag==STEEL||(a.tag>=ST_T&&a.tag<=ST_S))?.22f:a.tag==ENAMEL?.25f:a.tag==HULL?.15f:.01f;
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
