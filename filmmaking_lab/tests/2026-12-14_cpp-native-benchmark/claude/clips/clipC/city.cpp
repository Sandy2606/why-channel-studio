// WHY? Filmmaking Lab · Clip C · "A miniature historical Indian city"
// Built on the C++ 3D Styles engine of #612 "Tilt-shift time-lapse photography" (lens.hpp rasteriser,
// shadow map, occlusion, the Kit figure/box/rod/ball builders and the tilted-focal-plane print) with
// the canopy idea of #615. Original work Copyright (c) 2026 petergpt and contributors, MIT (see LICENSE).
// WHY? changes: a new subject — a 17th-century-style Indian bazaar town in sandstone: havelis with
// jharokha balconies, chhatris and shop awnings, a temple shikhara, a city gate, a hill fort in haze,
// spice stalls, walking townspeople in turbans and saris, an elephant with a howdah, a bullock cart,
// kites; afternoon sun; a parameterised focal plane that travels with a continuous crane move; 9:16.
// Illustrative reconstruction, not a specific real city.
// Usage: ./city W H FIRST COUNT > rgb24 frames (24 fps; 192 frames = 8 s)
#include "town.hpp"
const V sand=col(0xd9a46c),rose=col(0xd98c6f),ochre=col(0xe3b260),lime=col(0xefe2c4),indigo=col(0x2b3f7a),
 magenta=col(0xc0306a),turmeric=col(0xf0b21c),chilli=col(0xb8231a),leaf=col(0x4f7a2c),dust=col(0xc9a77c),
 teak=col(0x5a3a22),stone=col(0xb9a083),elephant=col(0x6f6a66),marigold=col(0xff9a1a);
enum{DOME=40,TERRAIN,CLOTH};
struct City:Kit{
 float t;
 void at(V c,float yaw=0){center=c;R=Axes{}.turn(Y,yaw);}
 void dome(V p,float r,V c){ball(p,V(r,r*.95f,r),c,DOME,16);ball(p+Y*r*.98f,V(r*.12f,r*.28f,r*.12f),brass,ENAMEL,8);}
 void chhatri(V p,float s,V c){
  box(p+Y*(.08f*s),V(.62f*s,.08f*s,.62f*s),c);
  for(float a:{-1.f,1.f})for(float b:{-1.f,1.f})rod(p+V(a,0,b)*(.5f*s),p+V(a*.5f*s,1.05f*s,b*.5f*s),.06f*s,lime,PLASTER);
  box(p+Y*(1.12f*s),V(.7f*s,.07f*s,.7f*s),c);
  dome(p+Y*(1.2f*s),.52f*s,lime);
 }
 void haveli(int id,float w,float h,float d){
  RNG r{unsigned(id*31+7)};
  V walls[]={sand,rose,ochre,lime,col(0xc98b5a),col(0xe6c08a)};
  V wall=walls[(id+12)%6],trim=lime;
  box(Y*(h*.5f),V(w,h*.5f,d),wall);
  for(float y=3.f;y<h-.4f;y+=3.f)box(V(0,y,d+.03f),V(w+.02f,.1f,.08f),trim);
  // parapet with crenellations
  box(V(0,h+.3f,d-.12f),V(w,.3f,.12f),wall);
  for(float x=-w+.3f;x<w;x+=.7f)box(V(x,h+.68f,d-.12f),V(.18f,.12f,.14f),trim);
  // ground-floor shop: dark opening, cusped arch, striped awning, goods
  box(V(0,1.15f,d+.01f),V(w*.72f,1.1f,.03f),col(0x2a1a12),GLASS);
  V aw=colors[(id+3)%9];
  for(int i=0;i<10;i++){
   V c=i%2?lime:aw;float x=(i-4.5f)*w*.15f;
   rect(V(x,2.55f,d+.75f),X*(w*.075f),V(0,-.32f,.7f),c,CANVAS);
  }
  for(int i=0;i<5;i++){
   float x=(i-2)*w*.28f;
   box(V(x,.35f,d+1.05f),V(.32f,.35f,.32f),teak);
   V goods[]={turmeric,chilli,leaf,marigold,col(0x8a5a2b)};
   ball(V(x,.78f,d+1.05f),V(.34f,.2f,.34f),goods[(i+id)%5],ENAMEL,9);
  }
  // upper floors: arched windows and jharokhas
  for(float y=3.6f;y<h-1.f;y+=3.f){
   int n=max(2,int(w/1.3f));
   for(int i=0;i<n;i++){
    float x=(i-(n-1)*.5f)*(2*w/n);
    if((i+id+int(y))%3==0){
     box(V(x,y+.7f,d+.5f),V(.62f,.55f,.5f),wall);
     box(V(x,y+.75f,d+1.f),V(.5f,.42f,.02f),col(0x3a2416),GLASS);
     box(V(x,y+.1f,d+.55f),V(.7f,.08f,.55f),trim);
     ball(V(x,y+1.35f,d+.5f),V(.72f,.42f,.58f),trim,DOME,12);
     for(float s:{-1.f,1.f})rod(V(x+.5f*s,y-.35f,d+.05f),V(x+.5f*s,y+.1f,d+.9f),.05f,trim,PLASTER);
    }else{
     box(V(x,y+.75f,d+.02f),V(.36f,.62f,.03f),col(0x2c1c14),GLASS);
     ball(V(x,y+1.37f,d+.02f),V(.36f,.25f,.05f),col(0x2c1c14),GLASS,8);
     box(V(x,y+.75f,d+.06f),V(.46f,.72f,.02f),trim);
    }
   }
  }
  if(id%3==0)chhatri(V(w*.55f,h,0),1.2f,wall);
  if(id%4==1){rod(V(-w*.6f,h,0),V(-w*.6f,h+3.f,0),.04f,teak);rect(V(-w*.6f+.6f,h+2.6f,0),X*.6f,Y*.35f,saffron,CANVAS);}
  // a few pots and a charpai on the roof
  for(float sx:{-1.f,1.f})box(V(sx*(w-.1f),h+.3f,0),V(.1f,.3f,d),wall);
  box(V(0,h+.3f,-d+.1f),V(w,.3f,.1f),wall);
  if(id%3!=0){box(V(-w*.45f,h+.9f,-d*.45f),V(.9f,.9f,.8f),wall);box(V(-w*.45f,h+1.85f,-d*.45f),V(1.f,.06f,.9f),trim);}
  if(id%2)box(V(w*.2f,h+.25f,d*.1f),V(.9f,.08f,.45f),teak);
  RNG q{unsigned(id+99)};
  for(int k=0;k<4;k++)ball(V(q.span(-w*.7f,w*.7f),h+.25f,q.span(-d*.6f,d*.4f)),V(.22f,.25f,.22f),k%2?col(0xa0522d):brass,ENAMEL,8);
  if(id%3==1){V a(-w*.8f,h+1.4f,d*.2f),b(w*.8f,h+1.4f,-d*.3f);rod(a,b,.012f,lime);
   for(int k=1;k<6;k++){V m=mix(a,b,k/6.f)-Y*.05f;rect(m-Y*.35f,X*.22f,Y*.33f,colors[(id+k)%9],CANVAS);}}
 }
 void temple(){
  at(V(-78,0,-2));
  box(Y*1.2f,V(9,1.2f,9),stone,STONE);
  for(int k=0;k<4;k++)box(Y*(2.6f+k*.25f),V(8.2f-k*.4f,.13f,8.2f-k*.4f),lime);
  // mandapa: pillared hall
  for(int i=-2;i<=2;i++)for(int j=-1;j<=1;j++)rod(V(i*1.6f+3,3.4f,j*2.f),V(i*1.6f+3,7.2f,j*2.f),.22f,stone,STONE);
  box(V(3,7.4f,0),V(4.4f,.25f,2.8f),stone,STONE);
  dome(V(3,7.7f,0),2.f,lime);
  // shikhara: stacked, tapering, ribbed
  for(int k=0;k<14;k++){
   float y=3.6f+k*1.05f,r=4.f*(1.f-k/16.f)*(1.f-.25f*sq(k/14.f));
   ball(V(-3.4f,y,0),V(r,.7f,r),k%2?stone:lime,DOME,18);
  }
  ball(V(-3.4f,18.6f,0),V(1.1f,.45f,1.1f),stone,DOME,16);
  ball(V(-3.4f,19.3f,0),V(.35f,.6f,.35f),brass,ENAMEL,10);
  rod(V(-3.4f,19.6f,0),V(-3.4f,22.5f,0),.05f,teak);
  rect(V(-2.4f,22.f,0),X*1.f,Y*.45f,saffron,CANVAS);
 }
 void gate(){
  at(V(30,0,0));
  for(float s:{-1.f,1.f}){
   for(int k=0;k<12;k++)ball(V(0,k*.9f+.4f,s*6.f),V(2.4f-.05f*k,.6f,2.4f-.05f*k),sand,STONE,16);
   dome(V(0,11.4f,s*6.f),2.f,lime);
   for(int a=0;a<8;a++)box(V(2.2f*cos(a*TAU/8),11.f,s*6.f+2.2f*sin(a*TAU/8)),V(.25f,.35f,.25f),sand);
  }
  box(V(0,9.f,0),V(1.6f,1.6f,4.f),sand,STONE);
  box(V(0,10.8f,0),V(1.7f,.2f,4.f),lime);
  for(float z=-3.6f;z<3.7f;z+=.9f)box(V(0,11.2f,z),V(1.6f,.22f,.25f),sand);
  for(int a=0;a<9;a++){float an=PI*a/8;box(V(1.62f,7.4f*0+5.2f+3.2f*sin(an),3.2f*cos(an)),V(.1f,.25f,.35f),lime);}
  box(V(1.6f,3.f,-3.8f),V(.2f,3.f,.25f),sand);box(V(1.6f,3.f,3.8f),V(.2f,3.f,.25f),sand);
 }
 void walker(V p,float yaw,float phase,int i,float stride){
  center=p;R=Axes{}.turn(Y,yaw);
  figure(phase,i,stride,0);
  if(i%4==1){ // a sari drape and a head pot for some townspeople
   V c=i%8==1?magenta:i%8==5?indigo:marigold;
   ball(V(0,.75f,0),V(.29f,.5f,.3f),c,CLOTH,10);
   if(i%8==5)ball(V(.03f,1.95f,0),V(.17f,.15f,.17f),brass,ENAMEL,8);
  }
 }
 void elephantWalk(V p,float yaw,float ph){
  at(p,yaw);
  float sw=sin(ph);
  ball(V(0,3.3f,0),V(2.4f,1.65f,1.5f),elephant,ENAMEL,16);
  ball(V(2.3f,3.75f,0),V(1.f,1.05f,.95f),elephant,ENAMEL,14);
  for(float s:{-1.f,1.f})ball(V(1.95f,3.75f,s*.95f),V(.85f,1.f,.12f),elephant*.92f,ENAMEL,10);
  S.pipe(12,7,[&](float u){V q=bez(V(3.1f,3.5f,0),V(3.6f,2.3f,0),V(3.4f,1.1f,0),V(3.8f+.3f*sw,.6f,.2f*sw),u);return Point{world(q),elephant,.32f-.2f*u,ENAMEL};});
  for(float s:{-1.f,1.f})rod(V(3.f,3.1f,s*.35f),V(3.7f,2.7f,s*.45f),.07f,lime,ENAMEL);
  for(int k=0;k<4;k++){
   float x=k<2?1.4f:-1.4f,z=(k%2?-.75f:.75f),a=(k==0||k==3?sw:-sw)*.35f;
   rod(V(x,2.6f,z),V(x+a,0,z),.42f,elephant,ENAMEL,10);
  }
  // caparison and howdah
  box(V(-.1f,4.35f,0),V(1.1f,.5f,1.58f),chilli,CLOTH);
  box(V(0,3.f,0),V(1.45f,.08f,1.6f),turmeric,CLOTH);
  box(V(-.2f,5.2f,0),V(.75f,.35f,.6f),brass,ENAMEL);
  for(float a:{-1.f,1.f})for(float b:{-1.f,1.f})rod(V(-.2f+a*.65f,5.5f,b*.5f),V(-.2f+a*.65f,6.4f,b*.5f),.04f,brass,ENAMEL);
  box(V(-.2f,6.45f,0),V(.8f,.06f,.65f),lime);
  dome(V(-.2f,6.5f,0),.6f,brass);
  {V base=center;center=world(V(-.2f,5.55f,0));figure(0,3,0,0);center=base;}
  center=world(V(2.f,5.f,0));figure(0,5,0,0);
 }
 void cart(V p,float ph){
  at(p,PI);
  for(float s:{-1.f,1.f}){
   ball(V(2.6f,1.2f,s*.55f),V(.9f,.55f,.38f),col(0xe8e0d0),ENAMEL,12);
   ball(V(3.45f,1.35f,s*.55f),V(.32f,.3f,.26f),col(0xe8e0d0),ENAMEL,10);
   for(int k=0;k<2;k++){float a=sin(ph+k*PI+s)*.3f;rod(V(2.6f+(k?.6f:-.6f),1.f,s*.55f),V(2.6f+(k?.6f:-.6f)+a,0,s*.55f),.1f,col(0xd8d0c0),ENAMEL);}
  }
  rod(V(1.f,1.1f,0),V(3.2f,1.6f,0),.08f,teak);
  box(V(-.2f,1.3f,0),V(1.3f,.12f,.85f),teak);
  for(float s:{-1.f,1.f}){
   hoop(V(-.2f,.95f,s*.95f),X*.95f,Y*.95f,.07f,teak);
   for(int k=0;k<8;k++){float a=k*PI/4-ph*.9f;rod(V(-.2f,.95f,s*.95f),V(-.2f+.9f*cos(a),.95f+.9f*sin(a),s*.95f),.04f,teak);}
  }
  for(int k=0;k<5;k++)ball(V(-.9f+k*.4f,1.6f,0),V(.35f,.28f,.6f),k%2?col(0xe7d7b0):col(0xc9b48a),CLOTH,9);
 }
 void tree(V p,int i){
  at(p);RNG r{unsigned(91+i)};
  rod(V(0),Y*3.f,.22f,teak,STONE);
  for(int j=0;j<16;j++){V b=r.v();V c=mix(col(0x2e5a2a),col(0x8aa83a),sat(.45f+.5f*b.y+.25f*r.s()));
   ball(Y*3.3f+b*V(1.7f,1.f,1.7f),V(r.span(.7f,1.15f)),c,PINE,10);}
 }
 void palm(V p,int i){
  at(p,i*1.3f);
  S.pipe(10,6,[&](float u){return Point{world(V(.4f*u*u,6.5f*u,0)),teak,.18f-.06f*u,STONE};});
  for(int k=0;k<9;k++){
   float a=k*TAU/9;V dir(cos(a),0,sin(a));
   S.pipe(8,4,[&](float u){return Point{world(V(.4f,6.5f,0)+dir*(2.2f*u)+Y*(.6f*u-1.6f*u*u)),col(0x4f7f30),.13f*(1-u)+.02f,PINE};});
  }
 }
 void ground(){
  S.cast=false;
  // street, plaza and packed earth: tessellated so that no triangle crosses behind the lens
  S.mesh(160,40,[&](float u,float v){V p(mix(-95.f,50.f,u),0,mix(-4.2f,4.2f,v));return Point{p,col(0xcfa978),p,PAVE};});
  S.mesh(160,60,[&](float u,float v){float z=mix(-90.f,90.f,v);V p(mix(-95.f,60.f,u),-.05f,z);
   if(abs(z)<4.3f)p.y=-.3f;return Point{p,dust,p,TERRAIN};});
  S.cast=true;
  // distant hill with a fort along its ridge
  S.mesh(120,30,[&](float u,float v){float x=mix(-240.f,120.f,u),z=mix(-200.f,-110.f,v);
   float y=34.f*exp(-sq((x+60.f)/90.f))*(1-v*.2f)+6.f*fbm(x*.03f,z*.03f,4)-8.f*v;return Point{V(x,y,z),col(0x9f8a6a),V(x,y,z),TERRAIN};});
  for(int i=0;i<26;i++){
   float x=-150+i*7.f,y=34.f*exp(-sq((x+60.f)/90.f))+5.f;
   at(V(x,y-2,-112));box(Y*2.f,V(3.6f,2.6f,1.2f),sand,STONE);
   if(i%4==0){for(int k=0;k<4;k++)ball(V(0,4.f+k*.8f,0),V(2.1f-.1f*k,.5f,2.1f-.1f*k),sand,STONE,12);dome(V(0,7.4f,0),1.5f,lime);}
  }
 }
 void build(){
  ground();
  // two rows of havelis along the bazaar, a second row behind, and blocks receding
  for(int side=-1;side<=1;side+=2){
   for(int i=0;i<16;i++){
    float x=-72+i*6.4f;
    if(x>24.f&&x<36.f)continue;   // leave the gate clear
    RNG r{unsigned(i*13+side*101+500)};
    float h=6.f+3.f*float((i*7+side*3+20)%3)+r.span(-.4f,.8f);
    at(V(x,0,side*(4.2f+2.6f)),side<0?0.f:PI);
    haveli(i*2+(side>0),3.05f,h,2.6f);
    float hb=h*r.span(.75f,1.05f);
    at(V(x+1.f,0,side*(14.5f+r.span(0,2))),side<0?0.f:PI);
    haveli(i*2+60+(side>0),3.0f,hb,2.6f);
    if(i%2){at(V(x+3.2f,0,side*(25.f+r.span(0,6))));box(Y*(h*.5f),V(3.4f,h*.5f,3.4f),r.r()<.5f?rose:ochre);}
   }
  }
  for(int i=0;i<40;i++){RNG r{unsigned(777+i)};float x=r.span(-90,40),z=(r.r()<.5f?-1:1)*r.span(32,70);
   at(V(x,0,z));float h=r.span(4,8);box(Y*(h*.5f),V(r.span(2.5f,4),h*.5f,r.span(2.5f,4)),r.r()<.5f?sand:lime);
   if(i%5==0)dome(V(0,h,0),1.5f,lime);}
  for(int i=0;i<14;i++)tree(V(-80+i*9.f+3.f*sin(i*1.7f),0,(i%2?-1:1)*(12.5f+2*sin(i*.7f))),i);
  for(int i=0;i<10;i++)palm(V(-85+i*13.f,0,(i%2?-1:1)*(20.f+3*cos(i*.9f))),i);
  temple();gate();
  // townspeople
  for(int i=0;i<70;i++){
   RNG r{unsigned(4000+i)};
   float dir=r.r()<.5f?-1.f:1.f,speed=r.span(.9f,1.5f);
   float z=dir*r.span(.6f,3.2f);
   float x=r.span(-75.f,30.f)+dir*speed*(t-4.f);
   walker(V(x,.02f,z),dir<0?PI:0.f,t*speed*.83f*1.4f,i,.9f);
  }
  for(int i=0;i<10;i++){RNG r{unsigned(8100+i)};center=V(r.span(-70,25),.02f,(i%2?-1:1)*3.6f);R=Axes{}.turn(Y,i%2?-PI/2:PI/2);figure(0,i+90,0,0);}  // shopkeepers
  elephantWalk(V(-8.f-1.25f*t,.0f,-1.4f),PI,t*2.6f);
  cart(V(-30.f+1.7f*t,0,1.9f),t*2.4f);
  // kites over the rooftops
  for(int i=0;i<6;i++){
   V k(-60+i*15.f+2*sin(t+i),22+3*sin(.7f*t+i*2),-12+i*4.f*((i%2)?1:-1));
   at(k,.3f*sin(t*1.3f+i));
   V c=colors[(i*3)%9];
   S.face(Point{world(Y*.7f),c,0,CANVAS},Point{world(X*.5f),c,0,CANVAS},Point{world(-Y*.7f),c,0,CANVAS},Point{world(-X*.5f),c,0,CANVAS});
  }
 }
};
static V sky(V d){return mix(col(0xf3d9b0),col(0x7fa9cf),ss(-.05f,.45f,d.y));}
int main(int argc,char**argv){
 if(argc!=5)return 1;
 initNoise();
 int w=atoi(argv[1]),h=atoi(argv[2]),f0=atoi(argv[3]),count=atoi(argv[4]);
 for(int fi=0;fi<count;++fi){
  float t=(f0+fi)/24.f,u=ss(0.f,8.f,t);
  Stage S(w,h,2);
  City c{S,V(0),Axes{},t};
  float fx=mix(14.f,-40.f,u);
  V at(fx,1.2f,-.5f);
  V from=at+V(mix(30.f,26.f,u),mix(27.f,21.f,u),mix(2.f,7.f,u));
  S.aim(from,at,mix(24.f,21.f,u));
  V sun=unit(V(.55f,.62f,.55f));
  S.light(sun,V(fx,0,0),110.f,2600);
  S.focusP=at;
  {V hz=S.eye.n;hz.y=0;S.focusN=unit(-hz*1.f+Y*.18f);}
  c.build();
  S.resolve([&](int k,V p,V N,V E,Film a){
   V cc=a.c;
   float shade=S.shade(p,.06f,1.6f);
   V Rf=reflect(-E,N);
   if(a.tag==PAVE){float uu=p.x*1.1f,vv=p.z*1.7f;float e=min(frac(uu+.5f*floorf(vv)),frac(vv));cc*=.9f-.22f*ss(.06f,.015f,e)+.08f*noise3(p*9);}
   if(a.tag==TERRAIN)cc*=.85f+.25f*fbm(p.x*.3f,p.z*.3f,3);
   if(a.tag==PLASTER||a.tag==STONE||a.tag==DOME)cc*=.9f+.14f*fbm3(p*2.3f,3)-.08f*ss(.2f,.9f,fbm(p.x*.5f,p.y*1.3f+p.z*.5f,3))*ss(3.f,0.f,p.y);
   if(a.tag==PINE)cc*=.85f+.25f*fbm3(p*3.f,3);
   float ao=1-.75f*S.occlusion(k,N,1.2f);
   float n=sat(dot(N,S.sun));
   V key=V(1.f,.86f,.64f)*(n*shade*1.25f);
   V fill=V(.30f,.32f,.38f)*(.7f+.3f*sat(N.y));
   V out=cc*(key+fill);
   float shiny=a.tag==ENAMEL?.25f:a.tag==GLASS?.4f:a.tag==DOME?.08f:.01f;
   out+=V(1.f,.88f,.7f)*(shiny*shade*powf(sat(dot(Rf,S.sun)),60.f));
   out*=ao;
   float d=S.z[k];
   float haze=1-expf(-max(0.f,d-35.f)*.0085f);
   return mix(out,col(0xe9d2b0)*.9f,haze*.85f);
  },[&](V d){return sky(d);});
  S.print(0,26.f,13.f,.10f,.008f,.42f,1.06f).write(.0039f,f0+fi);
 }
 return 0;
}
