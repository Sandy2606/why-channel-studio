// WHY? "Why is Hampi in ruins?" · the Hampi world (RECONSTRUCTION)
// Built on the C++ 3D Styles engine of #612 "Tilt-shift time-lapse photography" (lens.hpp rasteriser, shadow map,
// occlusion, Kit builders, tilted-focal-plane print). Original engine Copyright (c) 2026 petergpt and contributors,
// MIT (see LICENSE). WHY? work: a new world modelled on Hampi's real layout (Virupaksha/Hampi Bazaar):
// the 9-tier Virupaksha east gopuram at the west end of a broad chariot street, two-storey pillared granite
// pavilions on both sides, Hemakuta Hill to the south-west, Matanga Hill and the Nandi at the east end,
// the Tungabhadra to the north, granite boulder country all round. Eras are parameters of the same world.
// Usage: ./hampi SHOT W H FIRST COUNT FPS [shot args...]  > rgb24 frames
#include "town.hpp"
enum{ROCK=40,GEM,WATER,EARTH,GRANITE,TOWER,CLOTH2,DARK,LEAF};
const V granite=col(0xad9a80),graniteDk=col(0x857260),plasterW=col(0xe9dcc0),ochreP=col(0xd8b27a),redBand=col(0xa8452c),
 earth=col(0xbc9a74),earthDk=col(0x9d7f60),rockC=col(0xb39a84),teakW=col(0x5a3a22),cream2=col(0xf1e6cf),
 turmeric=col(0xf0b21c),chilli=col(0xb8231a),indigo=col(0x2b3f7a),maroon=col(0x7d1f2a),magenta=col(0xc0306a),
 leafG=col(0x4d6e2a),marigold=col(0xff9a1a),oxW=col(0xd8d0c2),sack=col(0x9b7a52),brassC=col(0xc99a45);
struct World:Kit{
 float t; int era;     // era 0 = 1520 market
 void at(V c,float yaw=0){center=c;R=Axes{}.turn(Y,yaw);}
 // ---------- terrain and rocks ----------
 static float hillH(float x,float z){
  // Hemakuta (SW, low sheet rock), Matanga (E, tall), northern ridge before the river, southern ranges
  float h=0;
  h+=22.f*gauss(len((x+70)/70.f,(z-95)/55.f));
  h+=70.f*gauss(len((x-470)/55.f,(z+40)/45.f));
  h+=30.f*gauss(len((x-200)/160.f,(z+95)/22.f));
  h+=45.f*gauss(len((x+150)/120.f,(z+120)/30.f));
  h+=55.f*gauss(len((x-150)/300.f,(z-230)/50.f));
  h+=60.f*gauss(len((x+300)/90.f,(z-60)/80.f));
  h+=40.f*gauss(len((x-120)/400.f,(z+290)/40.f)); // hills north of the river (Anegundi side)
  return h;
 }
 static float riverD(float x,float z){float c=-165+14*sin(x*.012f)+6*sin(x*.031f+1);return abs(z-c);}
 static float ground(float x,float z){
  float h=hillH(x,z)+1.2f*fbm(x*.02f,z*.02f,3);
  float street=ss(14.f,24.f,abs(z))*ss(-30.f,10.f,x);
  if(x>-30&&x<400)h*=mix(0.f,1.f,max(street,ss(20.f,60.f,abs(z))));
  float r=riverD(x,z);h=mix(-2.2f,h,ss(16.f,40.f,r));
  return h;
 }
 void rock(V p,V r,int seed,float yaw=0){
  RNG q{unsigned(seed*7919+13)};
  V c=mix(rockC,col(0x9c8270),q.r())*(.88f+.22f*q.r());
  at(p,yaw);ball(V(0),r,c,ROCK,14);
 }
 void boulderPile(V p,float size,int n,int seed){
  RNG q{unsigned(seed*331+5)};
  float y=0;
  for(int i=0;i<n;i++){
   float s=size*q.span(.35f,1.f)*(1-.5f*i/float(n));
   V o(q.s()*size*(1.2f-.8f*i/n),y+s*.55f,q.s()*size*(1.2f-.8f*i/n));
   rock(p+o,V(s*q.span(.9f,1.4f),s*q.span(.6f,.9f),s*q.span(.85f,1.3f)),seed*31+i,q.r()*TAU);
   if(q.r()<.55f)y+=s*.8f;
  }
 }
 void terrain(float span,V focus){
  S.cast=false;
  // land: tessellated so no large triangle crosses behind the lens
  S.mesh(220,160,[&](float u,float v){
   float x=mix(focus.x-span,focus.x+span,u),z=mix(focus.z-span,focus.z+span,v);
   V p(x,ground(x,z),z);return Point{p,earth,p,EARTH};});
  // river surface
  S.mesh(120,8,[&](float u,float v){float x=mix(focus.x-span,focus.x+span,u);float c=-165+14*sin(x*.012f)+6*sin(x*.031f+1);
   V p(x,-.6f,c+mix(-30.f,30.f,v));return Point{p,col(0x2e6f73),p,WATER};});
  S.cast=true;
  // Hampi's boulder country: hills are heaps of rounded granite boulders
  RNG q{9001};
  for(int i=0;i<3200;i++){
   float x=q.span(focus.x-span*.95f,focus.x+span*.95f),z=q.span(focus.z-span*.95f,focus.z+span*.95f);
   float h=hillH(x,z);float pr=q.r();
   if(abs(z)<30&&x>-30&&x<400)continue;
   if(riverD(x,z)<26)continue;
   if(pr>sat(h/18.f)*.95f+.015f)continue;
   float s=q.span(2.f,6.5f)*(1+h/35.f);
   boulderPile(V(x,ground(x,z)-s*.35f,z),s,2+int(q.r()*5),i);
  }
  for(int i=0;i<40;i++){float x=q.span(-20,390),z=(q.r()<.5f?-1:1)*q.span(55,90);   // big lone boulders near the town
   boulderPile(V(x,ground(x,z)-2,z),q.span(3,7),2+int(q.r()*3),5000+i);}
 }
 // ---------- trees ----------
 void tree(V p,int i,float s=1){
  at(p);RNG r{unsigned(91+i)};
  rod(V(0),Y*(3.f*s),.25f*s,teakW,STONE);
  for(int j=0;j<12;j++){V b=r.v();V c=mix(col(0x2f4a26),col(0x6f8a3a),sat(.45f+.5f*b.y+.25f*r.s()));
   ball(Y*(3.6f*s)+b*V(2.2f,1.2f,2.2f)*s,V(r.span(.9f,1.4f)*s),c,LEAF,9);}
 }
 void palm(V p,int i){
  at(p,i*1.3f);
  S.pipe(10,6,[&](float u){return Point{world(V(.5f*u*u,9.f*u,0)),teakW,.22f-.08f*u,STONE};});
  for(int k=0;k<9;k++){float a=k*TAU/9;V dir(cos(a),0,sin(a));
   S.pipe(8,4,[&](float u){return Point{world(V(.5f,9.f,0)+dir*(2.8f*u)+Y*(.7f*u-2.f*u*u)),col(0x4f7f30),.16f*(1-u)+.02f,LEAF};});}
 }
 // ---------- the Virupaksha east gopuram ----------
 void gopuram(V base){
  at(base);
  // granite base: two storeys, doorway, pilasters, cornices
  float W0=12.5f,D0=8.5f;          // half width (N-S face), half depth (E-W): ~25 m face
  box(V(0,.5f,0),V(D0+1,.5f,W0+1),granite,GRANITE);
  box(V(0,5.6f,0),V(D0,4.6f,W0),granite,GRANITE);
  box(V(0,10.5f,0),V(D0+.45f,.35f,W0+.45f),granite,GRANITE);
  box(V(0,13.5f,0),V(D0-.25f,2.7f,W0-.25f),granite,GRANITE);
  box(V(0,16.4f,0),V(D0+.3f,.3f,W0+.3f),granite,GRANITE);
  for(int k=-5;k<=5;k++){ if(abs(k)<=1)continue;
   box(V(D0+.12f,5.6f,k*2.2f),V(.16f,4.2f,.32f),graniteDk,GRANITE);
   box(V(D0+.06f,5.6f,k*2.2f+1.1f),V(.1f,2.2f,.55f),col(0x5d4f40),GRANITE);   // recessed panels
   box(V(D0-.1f,13.5f,k*2.2f),V(.14f,2.3f,.3f),graniteDk,GRANITE);}
  for(float s2:{-1.f,1.f})for(int k=-3;k<=3;k++)box(V(k*2.2f,5.6f,s2*(W0+.1f)),V(.3f,4.2f,.16f),graniteDk,GRANITE);
  box(V(D0+.05f,5.2f,0),V(.12f,4.8f,2.2f),col(0x1a120c),DARK);
  box(V(D0+.2f,5.2f,0),V(.1f,5.1f,2.8f),graniteDk,GRANITE);
  box(V(D0+.28f,5.2f,0),V(.06f,4.6f,2.0f),col(0x140d09),DARK);
  box(V(D0-.3f,13.6f,0),V(.12f,1.8f,1.1f),col(0x1a120c),DARK);
  // nine plastered tiers with a straight taper (top ≈ 45 % of the base)
  float y=16.7f,h=3.7f;
  for(int k=0;k<9;k++){
   float f0=1-.6f*k/9.f,f1=1-.6f*(k+1)/9.f;
   float w=(W0-.6f)*f0,d=(D0-.6f)*(.55f+.45f*f0),w1=(W0-.6f)*f1;
   V tone=mix(col(0xdcc69c),col(0xcdb488),k/8.f);
   box(V(0,y+h*.42f,0),V(d,h*.42f,w),tone,TOWER);
   box(V(0,y+h*.88f,0),V(d*.96f+.1f,h*.06f,(w+w1)*.5f+.1f),tone*.8f,TOWER);   // recessed neck (deep shadow line)
   box(V(0,y+h-.1f,0),V(d+.55f,.16f,w+.5f),tone*1.06f,TOWER);              // projecting cornice
   int n=max(4,int(w/1.15f));
   for(int i=0;i<n;i++){
    float z=(i-(n-1)*.5f)*(2*w/n);
    bool mid=abs(z)<w*.18f;
    box(V(d+.12f,y+h*.42f,z),V(mid?.45f:.18f,h*.36f,.3f),tone*.93f,TOWER);   // pilaster / central projection
    if(i%2) box(V(d+.16f,y+h*.38f,z),V(.08f,h*.22f,.2f),col(0x2d2219),DARK);  // niche
    if(i%2==0){box(V(d+.25f,y+h+.25f,z),V(.36f,.3f,.4f),tone,TOWER);ball(V(d+.25f,y+h+.62f,z),V(.3f,.24f,.3f),tone*1.03f,TOWER,8);ball(V(d+.25f,y+h+.9f,z),V(.07f,.12f,.07f),tone,TOWER,6);}
   }
   int m=max(2,int(d/1.2f));
   for(int i=0;i<m;i++){float x=(i-(m-1)*.5f)*(2*d/m);
    for(float s2:{-1.f,1.f}){box(V(x,y+h*.42f,s2*(w+.1f)),V(.26f,h*.36f,.16f),tone*.93f,TOWER);
     if(i%2==0){box(V(x,y+h+.25f,s2*(w+.25f)),V(.38f,.32f,.38f),tone,TOWER);}}}
   for(float s2:{-1.f,1.f}){box(V(d+.1f,y+h+.3f,s2*(w+.05f)),V(.5f,.35f,.5f),tone,TOWER);S.pipe(1,8,[&](float u){return Point{world(V(d+.1f,y+h+.8f,s2*(w+.05f)+mix(-.5f,.5f,u))),tone*1.03f,V(.38f,0,0),TOWER};});}   // corner shala pavilions
   y+=h;h*=.965f;
  }
  // wagon-vault crown (shala) with kalashas and large horn-like ends
  float vl=(W0-.6f)*.4f+.4f;
  box(V(0,y+.35f,0),V(2.6f,.4f,vl+.6f),col(0xcdb48a),TOWER);
  S.pipe(1,20,[&](float u){return Point{world(V(0,y+1.6f,mix(-vl,vl,u))),col(0xd9c79f),V(2.1f,0,0),TOWER};});
  box(V(0,y+3.75f,0),V(.35f,.12f,vl),col(0xcdb48a),TOWER);
  for(float s2:{-1.f,1.f}){
   S.pipe(10,8,[&](float u){return Point{world(V(0,y+1.f+2.6f*u,s2*(vl+.3f+1.2f*sin(u*2.4f)))),col(0xcdb48a),V(1.3f-.75f*u,0,0),TOWER};});
   box(V(0,y+1.6f,s2*(vl+.05f)),V(2.2f,1.3f,.15f),col(0x3a2c20),DARK);}
  for(int i=0;i<11;i++){float z=mix(-vl+.3f,vl-.3f,i/10.f);
   ball(V(0,y+4.15f,z),V(.28f,.36f,.28f),brassC,ENAMEL,8);rod(V(0,y+4.4f,z),V(0,y+5.0f,z),.05f,brassC,ENAMEL);}
  rod(V(0,y+3.8f,-1.6f),V(0,y+9.f,-1.6f),.06f,teakW);
  rect(V(0,y+8.4f,-.8f),Z*.8f,Y*.45f,col(0xff6a1a),CANVAS);
 }
 // temple complex behind the gopuram (seen in the aerials)
 void templeComplex(){
  at(V(-60,0,0));
  for(float s:{-1.f,1.f})box(V(0,3.f,s*42),V(48,3.f,1.f),granite,GRANITE);
  box(V(-48,3.f,0),V(1.f,3.f,42),granite,GRANITE);
  // inner (Raya) gopuram: base + three tiers
  at(V(-40,0,0));
  box(V(0,4.f,0),V(6,4.f,11),granite,GRANITE);
  float y=8.f,w=10.f,d=5.f;for(int k=0;k<3;k++){box(V(0,y+1.5f,0),V(d,1.5f,w),col(0xd5be93),TOWER);y+=3;w*=.82f;d*=.8f;}
  S.pipe(1,14,[&](float u){return Point{world(V(0,y+.8f,mix(-w,w,u))),col(0xd6c095),V(1.4f,0,0),TOWER};});
  // main shrine: pillared hall + stepped dravida tower
  at(V(-80,0,0));
  box(V(14,2.5f,0),V(12,2.5f,12),granite,GRANITE);
  for(int i=-3;i<=3;i++)for(int j=-3;j<=3;j++)if(abs(i)==3||abs(j)==3)rod(V(14+i*3.6f,5,j*3.6f),V(14+i*3.6f,9,j*3.6f),.35f,granite,GRANITE,4);
  box(V(14,9.4f,0),V(12.5f,.4f,12.5f),granite,GRANITE);
  box(V(0,4.f,0),V(7,4.f,7),granite,GRANITE);
  float yy=8.f,r=6.5f;for(int k=0;k<5;k++){box(V(0,yy+1.1f,0),V(r,1.1f,r),col(0xd5be93),TOWER);yy+=2.2f;r*=.8f;}
  ball(V(0,yy+1.2f,0),V(2.2f,1.6f,2.2f),col(0xd6c095),TOWER,12);
  ball(V(0,yy+3.f,0),V(.4f,.6f,.4f),brassC,ENAMEL,8);
  // Hemakuta temples: triple shrines with stepped pyramidal roofs on the sheet rock
  for(int i=0;i<7;i++){RNG q{unsigned(300+i)};float x=-90+i*14+q.s()*5,z=70+q.s()*18;float g=ground(x,z);
   at(V(x,g,z),q.r());box(V(0,1.5f,0),V(3,1.5f,3),granite,GRANITE);
   float yy2=3.f,rr=3.2f;for(int k=0;k<4;k++){box(V(0,yy2+.45f,0),V(rr,.45f,rr),granite,GRANITE);yy2+=.9f;rr*=.72f;}
   ball(V(0,yy2+.3f,0),V(.6f,.5f,.6f),granite,GRANITE,8);}
 }
 // ---------- the bazaar pavilions (two storeys, pillared, flat granite slabs) ----------
 void pavilionRow(int side,float x0,float x1){
  float zf=side*14.5f,zb=side*22.5f,zm=side*18.5f;
  int bay=0;
  for(float x=x0;x<x1;x+=3.6f,bay++){
   RNG q{unsigned(bay*17+side*1000+7)};
   if(q.r()<.06f||bay%14==13)continue;              // lanes between pavilions
   at(V(0,0,0));
   float ph=1.3f;
   box(V(x+1.8f,ph*.5f,zm),V(1.8f,ph*.5f,4.2f),granite,GRANITE);          // plinth
   box(V(x+1.8f,ph+.04f,zm),V(1.82f,.05f,4.22f),graniteDk,GRANITE);
   for(float z:{zf,zm,zb})
    {box(V(x+.25f,ph+1.6f,z),V(.24f,1.6f,.24f),granite,GRANITE);
     box(V(x+.25f,ph+3.05f,z),V(.36f,.15f,.36f),granite,GRANITE);}        // pillars + capitals
   box(V(x+1.8f,ph+3.3f,zf),V(1.85f,.12f,.25f),granite,GRANITE);          // beam
   box(V(x+1.8f,ph+3.55f,zm),V(1.9f,.13f,4.6f),granite,GRANITE);         // roof slab with eave
   box(V(x+1.8f,ph+3.3f,zb),V(1.85f,.35f,.12f),granite,GRANITE);         // back wall top
   box(V(x+1.8f,ph+1.6f,zb+side*.05f),V(1.8f,1.6f,.1f),graniteDk,GRANITE); // back wall
   bool upper=((bay/3+side)%4)!=0&&q.r()<.85f;
   if(upper){
    float y2=ph+3.7f,zu=side*16.8f;
    for(float z:{zu,zb}){box(V(x+.25f,y2+1.25f,z),V(.2f,1.25f,.2f),granite,GRANITE);}
    box(V(x+1.8f,y2+.35f,zu),V(1.8f,.35f,.1f),granite,GRANITE);         // parapet
    box(V(x+1.8f,y2+2.6f,side*19.5f),V(1.9f,.12f,3.6f),granite,GRANITE);
    if(era==0){box(V(x+1.8f,y2+2.85f,side*19.5f),V(1.9f,.16f,3.6f),col(0xd6c3a0),PLASTER);
     box(V(x+1.8f,y2+2.6f,zu-side*.02f),V(1.9f,.13f,.04f),redBand,PLASTER);}
   }
   if(era==0){
    // 1520: plastered and painted fronts, cloth awnings over the street edge, goods on the plinth
    box(V(x+1.8f,ph+3.55f,zf-side*.05f),V(1.9f,.13f,.04f),redBand,PLASTER);
    V awn[]={col(0xe8dcc0),col(0xb5532d),col(0xd9a441),col(0x8f3a2e),col(0x4f6b4a),col(0xece3cf)};V aw=awn[(bay*3+side+12)%6];
    V awc=q.r()<.5f?cream2:aw;
    float zo=side*12.2f;
    rect(V(x+1.8f,ph+2.85f,(zf+zo)*.5f),X*1.75f,V(0,.45f,side*1.15f),awc,CANVAS);
    rod(V(x+.2f,0,zo),V(x+.2f,ph+2.45f,zo),.05f,teakW);
    // goods: piles, sacks, cloth bolts, brass pots
    for(int k=0;k<3;k++){
     float gx=x+.7f+k*1.1f; int kind=(bay+k+side)%5;
     V gp(gx,ph+.25f,zf+side*1.f);
     if(kind==0)ball(gp+Y*.1f,V(.45f,.3f,.45f),k%2?turmeric:chilli,CLOTH2,9);
     else if(kind==1)box(gp,V(.35f,.25f,.35f),sack,CLOTH2);
     else if(kind==2){box(gp+Y*.0f,V(.45f,.12f,.3f),awn[(bay+k)%6],CLOTH2);box(gp+Y*.24f,V(.4f,.12f,.27f),awn[(bay+k+3)%6],CLOTH2);}
     else if(kind==3){for(int j=0;j<3;j++)ball(gp+V(j*.3f-.3f,.1f,0),V(.16f,.2f,.16f),brassC,ENAMEL,8);}
     else ball(gp+Y*.1f,V(.42f,.26f,.42f),marigold,CLOTH2,9);
    }
    if(q.r()<.5f){center=V(x+1.8f,ph,zf+side*1.8f);R=Axes{}.turn(Y,side<0?PI/2:-PI/2);person(V(x+1.8f,ph,zf+side*1.8f),side<0?PI/2:-PI/2,1.57f,bay+side*7+40,0);}   // shopkeeper
   }
  }
 }
 void backTown(int side){
  // houses and gardens behind the pavilions (lower, plastered)
  RNG q{unsigned(4242+side)};
  for(int i=0;i<260;i++){float x=q.span(-10,400),z=side*q.span(27,140);if(ground(x,z)>2.5f||riverD(x,z)<45)continue;
   at(V(x,0,z),q.r()*.2f);float h=q.span(2.5f,4.5f);V c=q.r()<.5f?plasterW:ochreP;
   box(Y*(h*.5f),V(q.span(2.5f,4.f),h*.5f,q.span(2.5f,4.f)),c,PLASTER);
   box(Y*(h+.1f),V(4.2f,.1f,4.2f),graniteDk,GRANITE);}
  for(int i=0;i<70;i++){float x=q.span(0,400),z=side*q.span(26,130);if(ground(x,z)>2.5f)continue;
   if(i%3==0)palm(V(x,0,z),i);else tree(V(x,0,z),i+side*50,q.span(.8f,1.2f));}
 }
 // ---------- people and animals ----------
 void person(V p,float yaw,float phase,int i,float stride,float scale=1){
  at(p,yaw);RNG q{unsigned(i*977+31)};
  float hs=scale*q.span(.92f,1.06f);R.x*=hs;R.y*=hs;R.z*=hs;
  bool woman=q.r()<.38f;
  V skins[]={col(0x8a5636),col(0x6e4128),col(0x9c6440),col(0x5a3420)};V skin=skins[i%4];
  V whites[]={col(0xefe7d6),col(0xe4d8c0),col(0xf3eee2),col(0xd9cbb0)};V white=whites[(i/3)%4];
  V saris[]={col(0x9e2b25),col(0x2e3f6e),col(0xc98a2a),col(0x3f6b3a),col(0x6b1f28),col(0xb5532d),col(0x7a5c8a)};
  V sari=saris[(i*5)%7];
  float a=sin(phase*1.0f)*stride;
  float bob=.03f*sq(a);
  V hip(0,.86f+bob,0);
  for(float s2:{-1.f,1.f}){
   V root=hip+Z*(.09f*s2);V knee=V(.16f*a*s2+.04f,.46f,.1f*s2);V foot=V(.3f*a*s2,.05f+.06f*max(0.f,s2*a),.1f*s2);
   rod(root,knee,.075f,skin,PERSON,5);rod(knee,foot,.06f,skin,PERSON,5);
  }
  V shoulder(0,1.38f+bob,0);
  if(woman){
   ball(V(0,.62f+bob,0),V(.26f,.6f,.27f),sari,CLOTH2,10);                       // sari skirt to the ankles
   ball(V(0,1.17f+bob,0),V(.17f,.25f,.2f),sari*.92f,CLOTH2,9);                   // bodice / pallu
   rod(V(.02f,1.42f+bob,.16f),V(-.08f,.9f+bob,-.2f),.08f,sari*1.1f,CLOTH2,5);   // pallu across the chest
  }else{
   ball(V(0,.74f+bob,0),V(.17f,.27f,.19f),white,CLOTH2,9);                         // dhoti
   bool bare=q.r()<.45f;
   ball(V(0,1.16f+bob,0),V(.14f,.26f,.18f),bare?skin:white,bare?PERSON:CLOTH2,9);
   if(bare)rod(V(.03f,1.4f+bob,.15f),V(-.05f,.95f+bob,-.17f),.045f,white,CLOTH2,5); // shoulder cloth
  }
  for(float s2:{-1.f,1.f}){V up=shoulder+Z*(.19f*s2);V el=up+V(-.16f*a*s2,-.28f,.04f*s2);V hd=el+V(.05f-.1f*a*s2,-.25f,0);
   rod(up,el,.055f,skin,PERSON,5);rod(el,hd,.045f,skin,PERSON,5);}
  V head=shoulder+V(.02f,.2f,0);
  ball(head,V(.11f,.13f,.105f),skin,PERSON,9);
  if(woman){ball(head+V(-.05f,.04f,0),V(.12f,.11f,.11f),col(0x1b1512),PERSON,8);ball(head+V(-.12f,-.02f,0),V(.06f),col(0x1b1512),PERSON,6);
   if(q.r()<.25f)ball(head+Y*.17f,V(.14f,.12f,.14f),brassC,ENAMEL,8);}
  else{V tc=q.r()<.6f?white:(q.r()<.5f?col(0xa3342a):col(0xd59a3a));
   if(q.r()<.75f)ball(head+V(-.01f,.08f,0),V(.135f,.09f,.13f),tc,CLOTH2,9);else ball(head+V(-.03f,.05f,0),V(.115f,.09f,.11f),col(0x1b1512),PERSON,8);}
 }
 void ox(V p,float yaw,float ph,bool laden,int i){
  at(p,yaw);float sw=sin(ph);
  V c=i%3?oxW:col(0xb8ad9c);
  ball(V(0,1.3f,0),V(1.15f,.55f,.42f),c,ENAMEL,12);
  ball(V(.75f,1.82f,0),V(.32f,.3f,.28f),c,ENAMEL,9);                 // hump
  ball(V(.72f,1.05f,0),V(.35f,.32f,.18f),c*.95f,ENAMEL,8);           // dewlap
  ball(V(1.45f,1.45f,0),V(.38f,.24f,.22f),c,ENAMEL,9);               // head
  for(float s:{-1.f,1.f})rod(V(1.4f,1.65f,s*.15f),V(1.3f,2.05f,s*.32f),.05f,col(0x3a2e24));
  for(int k=0;k<4;k++){float x=k<2?.75f:-.8f,z=(k%2?-.25f:.25f),a=(k==0||k==3?sw:-sw)*.25f;
   rod(V(x,1.05f,z),V(x+a,0,z),.13f,c,ENAMEL,6);}
  rod(V(-1.1f,1.4f,0),V(-1.3f,.7f,0),.04f,c);
  if(laden){for(float s:{-1.f,1.f})ball(V(-.1f,1.45f,s*.55f),V(.6f,.38f,.25f),sack,CLOTH2,9);
   box(V(-.1f,1.88f,0),V(.62f,.08f,.5f),i%2?col(0x8f3a2e):col(0x2e3f6e),CLOTH2);}
 }
 void cart(V p,float yaw,float ph,int i){
  at(p,yaw);
  {V b=center;Axes r0=R;ox(world(V(2.6f,0,.55f)),yaw,ph,false,i);center=b;R=r0;ox(world(V(2.6f,0,-.55f)),yaw,ph+1,false,i+1);center=b;R=r0;}
  rod(V(.8f,1.1f,0),V(2.4f,1.4f,0),.08f,teakW);
  box(V(-.2f,1.3f,0),V(1.2f,.1f,.8f),teakW);
  for(float s:{-1.f,1.f}){hoop(V(-.2f,.95f,s*.9f),X*.95f,Y*.95f,.07f,teakW);
   for(int k=0;k<6;k++){float a=k*PI/3-ph*.9f;rod(V(-.2f,.95f,s*.9f),V(-.2f+.9f*cos(a),.95f+.9f*sin(a),s*.9f),.04f,teakW);}}
  for(int k=0;k<4;k++)ball(V(-.8f+k*.45f,1.6f,0),V(.35f,.28f,.55f),k%2?col(0xe7d7b0):sack,CLOTH2,9);
 }
 void gemStall(V p){
  at(p,0);
  box(V(0,.35f,0),V(1.3f,.35f,.8f),teakW);
  rect(V(0,.72f,0),X*1.32f,Z*.82f,col(0x8e1b1f),CLOTH2);
  rect(V(1.33f,.5f,0),Y*.22f,Z*.82f,col(0x8e1b1f),CLOTH2);
  for(int tr=0;tr<3;tr++){V c(-.75f+tr*.75f,.76f,.05f);
   hoop(c,X*.3f,Z*.3f,.035f,brassC,ENAMEL);
   rect(c+Y*.01f,X*.3f,Z*.3f,brassC*.8f,ENAMEL);
   RNG q{unsigned(77+tr)};
   V gc=tr==0?col(0xd0102a):tr==1?col(0xf4f6ff):col(0xf3ead8);
   for(int g=0;g<46;g++){float a=q.r()*TAU,r=sqrt(q.r())*.26f;float gs=tr==2?.02f:.017f;ball(c+V(r*cos(a),.025f,r*sin(a)),V(gs,gs*.8f,gs),gc*(.8f+.3f*q.r()),tr==2?ENAMEL:GEM,tr==2?8:4);}}
  // canopy
  for(float a:{-1.f,1.f})for(float b:{-1.f,1.f})rod(V(a*1.35f,0,b*.85f),V(a*1.35f,2.3f,b*.85f),.035f,teakW);
  rect(V(0,2.35f,0),X*1.45f,Z*.95f,col(0xe8c169),CANVAS);
  V m=world(V(0,0,-1.25f)),b2=world(V(.4f,0,1.35f)),b3=world(V(-.7f,0,1.4f));
  person(m,PI/2,1.57f,3,0);person(b2,-PI/2,1.57f,12,0);(void)b3;
 }
 void crowd(float x0,float x1,int n,int seed){
  for(int i=0;i<n;i++){
   RNG r{unsigned(seed+i*13)};
   float kind=r.r();
   float z=r.span(-12.f,12.f);
   if(kind<.22f){                                    // standing groups near stalls / talking
    float x=r.span(x0,x1);float side=z<0?-1:1;z=side*r.span(9.5f,12.5f);
    person(V(x,.02f,z),(z<0?1:-1)*PI/2+r.s()*1.2f,1.57f,i,0,r.r()<.15f?.72f:1);continue;}
   float dir=kind<.6f?-1:1,speed=r.span(.7f,1.4f);
   float x=x0+frac((r.r()*(x1-x0)+dir*speed*t)/(x1-x0))*(x1-x0);
   float wob=.6f*sin(t*.4f+i);
   if(x>60&&x<84&&z<-2)continue;
   person(V(x,.02f,z+wob),(dir<0?PI:0.f)+.15f*cos(t*.4f+i),t*speed*5.2f+i,i,.75f,r.r()<.12f?.72f:1);
  }
 }
 void caravan(float x0,int n,float speed,float zc,int seed){
  for(int i=0;i<n;i++){float x=x0-speed*t+i*3.2f;ox(V(x,0,zc+.4f*sin(i*1.7f)),PI,t*3.f+i*1.3f,true,seed+i);
   if(i%3==0)person(V(x+1.2f,.02f,zc+1.3f),PI,t*5.f+i,seed+i+3,.7f);}
 }
 void nandi(){
  at(V(392,0,0));box(V(0,1.f,0),V(6,1,6),granite,GRANITE);
  for(float a:{-1.f,1.f})for(float b:{-1.f,1.f})box(V(a*4.5f,4.f,b*4.5f),V(.35f,2.f,.35f),granite,GRANITE);
  box(V(0,6.2f,0),V(6,.3f,6),granite,GRANITE);
  ball(V(0,3.f,0),V(2.8f,1.4f,1.4f),graniteDk,GRANITE,12);ball(V(-2.2f,4.f,0),V(.9f,.8f,.7f),graniteDk,GRANITE,10);
 }
 void build(V focus,float span){
  terrain(span,focus);
  gopuram(V(0,0,0));templeComplex();
  for(int side:{-1,1}){pavilionRow(side,14.f,370.f);backTown(side);}
  nandi();
  if(era==0){
   crowd(16,300,520,700);
   caravan(150,6,1.1f,-3.5f,30);caravan(230,5,1.0f,4.f,60);
   cart(V(95+1.3f*t,0,6.f),0,t*2.4f,5);cart(V(180-1.2f*t,0,-6.f),PI,t*2.4f,9);
   for(int k=0;k<4;k++)gemStall(V(40+k*38,0,(k%2?1:-1)*10.8f));
   gemStall(V(72.5f,0,-8.6f));
  }
 }
};
static V skyC(V d){V hor=col(0xf0d9b5),zen=col(0x8fadc6);return mix(hor,zen,ss(-.02f,.6f,d.y))+col(0xfff0c8)*.35f*powf(sat(dot(d,unit(V(.75f,.42f,.5f)))),24.f);}
struct Shot{V from,at;float width;V focus;float span,haze;};
// ----- shot cameras (times in seconds of the shot) -----
Shot shotS1(float t,float dur){   // frame 1 on the gem trays, crane up to reveal the street and the gopuram by the cut
 float u=clip(t/max(.1f,dur),0,1);float e=.25f*u+.75f*soft(u);
 V p0(74.6f,1.55f,-8.1f),p1(77.5f,4.4f,-5.4f);
 V t0(72.4f,.8f,-8.55f),t1(0,17.5f,-1.f);
 float d0=length(t0-p0),d1=length(t1-p1),w0=1.9f,w1=58.f;
 V from=mix(p0,p1,e);
 V dir=unit(mix(unit(t0-p0),unit(t1-p1),soft(clip((e-.08f)/.8f,0,1))));
 float dist=expf(mix(logf(d0),logf(d1),e));
 float wr=expf(mix(logf(w0/d0),logf(w1/d1),e));
 return {from,from+dir*dist,dist*wr,V(120,0,0),340,.0028f};
}
Shot shotS4(float t,float dur,float land){  // high crane over the boulder hills down into the street
 float u=ss(0.f,land,t),v=ss(land,dur,t);
 V a0(360,105,125),a1(150,22,9),a2(98,5.0f,6.5f);
 V from=bez(a0,V(300,85,100),V(220,50,55),a1,u);from=mix(from,a2,soft(v)*.999f);
 V at=mix(mix(V(92,2,0),V(15,12,0),soft(u)),V(0,21,0),soft(v));
 float w=mix(mix(210.f,110.f,soft(u)),66.f,soft(v));
 return {from,at,w,V(mix(200.f,110.f,u),0,0),mix(480.f,360.f,u),mix(.00025f,.0018f,u)};
}
int main(int argc,char**argv){
 if(argc<7)return 1;
 initNoise();
 std::string shot=argv[1];int w=atoi(argv[2]),h=atoi(argv[3]),f0=atoi(argv[4]),count=atoi(argv[5]);float fps=atof(argv[6]);
 float A=argc>7?atof(argv[7]):3.f,B=argc>8?atof(argv[8]):0.f,Toff=argc>9?atof(argv[9]):0.f;
 for(int fi=0;fi<count;++fi){
  float t=(f0+fi)/fps;
  Stage S(w,h,2);
  Shot c=shot=="s1"?shotS1(t,A):shotS4(t,A,B);
  World wd{S,V(0),Axes{},t+Toff,0};
  S.aim(c.from,c.at,c.width);
  V sun=unit(V(.55f,.34f,.76f));
  S.light(sun,c.focus,c.span*1.1f,4096);
  S.focusP=c.at; {V hz=S.eye.n;hz.y=0;S.focusN=unit(-unit(hz)+Y*.12f);}
  // focal plane through the subject along the view (tilt-shift only on the aerial)
  if(shot=="s1"){S.focusP=c.at;S.focusN=unit(c.from-c.at);}
  wd.build(c.focus,c.span);
  S.resolve([&](int k,V p,V N,V E,Film a){
   V cc=a.c;
   float shade=S.shade(p,.05f,1.4f);
   V Rf=reflect(-E,N);
   if(a.tag==EARTH){float hgt=p.y;cc=mix(earth,earthDk,sat(.5f+.6f*fbm(p.x*.08f,p.z*.08f,3)));
    cc=mix(cc,col(0x8f8461),ss(2.f,12.f,hgt)*.55f);cc=mix(cc,col(0x77864a),ss(70.f,35.f,World::riverD(p.x,p.z))*.75f*(.7f+.3f*fbm(p.x*.1f,p.z*.1f,2)));cc=mix(cc,col(0x6f7a46),.25f*ss(.2f,.6f,fbm(p.x*.05f,p.z*.05f,3))*ss(1.f,6.f,hgt));                                   // scrub on the hills
    if(abs(p.z)<14&&p.x>12&&p.x<380){float e=min(frac(p.x*.45f+.5f*floorf(p.z*.6f)),frac(p.z*.6f));cc*=.95f-.1f*ss(.07f,.02f,e);} }
   if(a.tag==ROCK){cc*=.82f+.3f*fbm3(p*.35f,4);cc*=1-.25f*ss(.3f,.8f,fbm(p.x*.7f+p.y*.2f,p.y*1.6f,3))*sat(.6f-N.y);}
   if(a.tag==GRANITE){cc*=.88f+.18f*fbm3(p*1.1f,4)+.06f*(randf(unsigned(p.x*40)*7+unsigned(p.y*40)*13+unsigned(p.z*40))-.5f);
    cc*=1-.18f*ss(2.f,0.f,p.y);}
   if(a.tag==TOWER){cc*=.86f+.2f*fbm3(p*.8f,4);cc*=1-.22f*ss(.4f,.9f,fbm(p.x*.4f+p.z*.4f,p.y*.9f,3));}
   if(a.tag==PLASTER)cc*=.92f+.1f*fbm3(p*2.f,3);
   if(a.tag==LEAF)cc*=.8f+.35f*fbm3(p*1.6f,3);
   if(a.tag==WATER){V sk=skyC(V(Rf.x,abs(Rf.y),Rf.z));float fr=.08f+.9f*powf(1-sat(dot(N,E)),5.f);
    float rip=.04f*fbm(p.x*.3f+t*.2f,p.z*.9f,3);return mix(col(0x3c5a4e)*.6f,sk*V(.85f,.9f,.9f),sat(fr+.3f+rip));}
   float ao=1-.8f*S.occlusion(k,N,1.2f);
   float n=sat(dot(N,S.sun));
   V key=V(1.f,.84f,.6f)*(n*shade*1.35f);
   V fill=V(.30f,.33f,.40f)*(.65f+.35f*sat(N.y))+V(.12f,.09f,.06f)*sat(-N.y+.2f);   // sky fill + warm bounce
   V out=cc*(key+fill);
   float shiny=a.tag==ENAMEL?.3f:a.tag==GEM?2.5f:a.tag==DARK?0.f:.012f;
   float gl=a.tag==GEM?20.f:60.f;
   out+=V(1.f,.9f,.75f)*(shiny*shade*powf(sat(dot(Rf,S.sun)),gl));
   if(a.tag==GEM){out+=cc*.25f;float g=noise3(p*260.f+V(t*2.3f,t*1.7f,0));out+=V(1.4f,1.35f,1.25f)*(2.2f*ss(.42f,.75f,g));}
   out*=ao;
   float d=S.z[k];
   float haze=1-expf(-max(0.f,d-25.f)*c.haze);
   return mix(out,col(0xe6d6bd)*.95f,haze*.9f);
  },[&](V d){return skyC(d);});
  float ap=shot=="s1"?9.f:mix(9.f,15.f,ss(0.f,B>0?B:1.f,t));
  S.print(0,ap,11.f,.12f,.008f,.38f,1.1f).write(.0039f,f0+fi);
 }
 return 0;
}
