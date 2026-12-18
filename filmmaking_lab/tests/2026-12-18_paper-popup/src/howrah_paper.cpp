// WHY? lab benchmark: Howrah Bridge as a paper pop-up book. Every moving part turns about a real hinge line.
// Profile from the previous Howrah film (towers, anchor arms 99 m, cantilever arms 142 m, suspended span 172 m), height exaggerated ~1.9x for a vertical frame.
#include "paper.hpp"
const float SX=1/68.f,TX=228.5f*SX,AX=327.5f*SX,TIP=86.5f*SX,PL=.36f,YB0=.38f,YMID=1.62f;
static float ybd(float x){return .80f+.05f*(1-sq(x/AX));}
static float depthM(float m){if(m<=86.5f)return 22+3.5f*(1-sq(m/86.5f));if(m<=228.5f)return mix(22.f,75.5f,pow((m-86.5f)/142.f,1.35f));return mix(75.5f,15.f,pow(min(1.f,(m-228.5f)/99.f),.8f));}
static float ytd(float x){return ybd(x)+depthM(abs(x)/SX)/36.f;}
static float H(int i){return randf(unsigned(i)*7919u+13);}
static float ease(float a,float b,float t){t=sat((t-a)/(b-a));return t*t*t*(t*(6*t-15)+10);}
// paper settling at the end of a fold: a small, quickly damped overshoot
static float spring(float a,float b,float t,float k=.05f){float e=ease(a,b,t);if(t>b-.12f*(b-a)){float u=(t-(b-.12f*(b-a)));e+=k*sin(u*13.f)*expf(-u*5.5f);}return e;}
static V rz(V p,float a){return V(p.x*cos(a)-p.y*sin(a),p.x*sin(a)+p.y*cos(a),p.z);}
const float D90=PI*.5f;
struct Book{
 Mesh&m;float t;
 int steel,steel2,steelD,deckM,amber,cream,core,brick,brick2,ochre,terr,olive,olive2,leaf,leaf2,leaf3,sand,sand2,stone,dark,winM,sun1,sun2,sun3,cloud1,cloud2,wat[6],foam,sky[6],cover,page,wood,red,teal,crease,white,far1,far2,far3,navy;
 void mats(){
  steel=m.mat(col(0x8c9ca6));steel2=m.mat(col(0x66788a));steelD=m.mat(col(0x53636f));deckM=m.mat(col(0x4b5459));amber=m.mat(col(0xffb224));cream=m.mat(col(0xf1e6cf));core=m.mat(col(0xf4efe2));
  brick=m.mat(col(0xb5482f));brick2=m.mat(col(0x8f3726));ochre=m.mat(col(0xdd9a45));terr=m.mat(col(0xcf6b45));olive=m.mat(col(0x7c7f3f));olive2=m.mat(col(0x5c6a38));
  leaf=m.mat(col(0x4f7340));leaf2=m.mat(col(0x6d8f47));leaf3=m.mat(col(0x345a3c));sand=m.mat(col(0xd9b98a));sand2=m.mat(col(0xc19a69));stone=m.mat(col(0xb9ab95));dark=m.mat(col(0x3c2a24));
  winM=m.mat(col(0xffb04a),.9f);sun1=m.mat(col(0xffc24a),.10f);sun2=m.mat(col(0xf79a35));sun3=m.mat(col(0xec7a35));cloud1=m.mat(col(0xf7efe0));cloud2=m.mat(col(0xe9d3bb));
  const unsigned w[6]={0x0c4252,0x125a6b,0x187080,0x238894,0x3f9fa2,0x6bb8b2};for(int i=0;i<6;i++)wat[i]=m.mat(col(w[i]));foam=m.mat(col(0xeaf4ec));
  const unsigned s[6]={0x1d4f63,0x2b6a79,0x45858b,0x74a39b,0xb3bd9f,0xe9c893};for(int i=0;i<6;i++)sky[i]=m.mat(col(s[i]));
  cover=m.mat(col(0x7d2a22));page=m.mat(col(0xefe4cc));wood=m.mat(col(0x6b4229),0,1);red=m.mat(col(0xc8402c));teal=m.mat(col(0x1d6f76));crease=m.mat(col(0xb9ab93));white=m.mat(col(0xc3ccd0));
  far1=m.mat(col(0xa8b59a));far2=m.mat(col(0x8aa394));far3=m.mat(col(0x6d8f8c));navy=m.mat(col(0x24384a));
 }
 static Map at(V o){return [=](V p){return p+o;};}
 static Map flat(float y){return [=](V p){return V(p.x,y+p.z,p.y);};}      // local xy -> page
 // a sheet hinged on the page along x at depth z: a=0 upright, a=90 deg lying back
 static Map hinge(float x,float y,float z,float a){float c=cos(a),s=sin(a);return [=](V p){return V(x+p.x,y+p.y*c+p.z*s,z-p.y*s+p.z*c);};}
 // ---------------- table, book, sky
 void book(){
  m.card([](V p){return V(p.x,-.36f+p.z,p.y);},{{{-30,-24},{-30,30}},{{30,-24},{30,30}}},.05f,wood);
  const float W=7.7f,F=3.6f,B=-3.3f;
  m.rect(flat(-.27f),-W-.22f,B-.1f,W+.22f,F+.22f,.10f,cover);
  for(int i=0;i<6;i++){float e=.05f*H(i+5);m.rect(flat(-.20f+i*.028f),-W+e*.6f,B,W-e,F-e,.018f,i%2?page:core);}
  m.rect(flat(-.015f),-W,B,W,F,.03f,page);
  m.rect(flat(.004f),-W+.14f,F-.22f,W-.14f,F-.18f,.006f,amber);   // printed border line
  // the sky page: hinged on the back edge, swings up and settles
  float a=(1-spring(-.55f,1.15f,t,.02f))*1.05f;Map h=hinge(0,0,B,a);auto on=[&](float z){return Map([=](V p){return h(V(p.x,p.y,p.z+z));});};
  m.rect(on(-.10f),-W-.22f,-.05f,W+.22f,10.6f,.08f,cover);
  m.rect(on(-.03f),-W,.0f,W,10.4f,.03f,sky[0]);
  const float lev[5]={7.9f,6.45f,5.2f,4.1f,3.05f};
  for(int i=0;i<5;i++)m.strip(on(.03f+i*.055f),140,-W+.02f,W-.02f,[](float){return .02f;},[&](float x){return lev[i]+.16f*sin(x*(.9f+.13f*i)+i*2.1f)+.09f*sin(x*2.3f+i*1.3f)+.05f*noise(x*2.f,i*7.f);},.022f,sky[i+1]);
  // layered sun, on stand-offs, rays turning slowly
  float so=ease(.35f,1.5f,t);V C(1.75f,3.45f,.30f);auto son=[&](float z,float r){return Map([=](V p){V q=rz(p,r);return h(V(C.x+q.x,C.y+q.y,C.z+z*(.42f+.58f*so)+p.z));});};
  m.blob(son(.02f,.05f*t),240,.5f,[](float a){float k=frac(a/TAU*20);return 1.78f+.36f*(1-abs(2*k-1));},.02f,sun3);
  m.blob(son(.10f,-.04f*t),240,.4f,[](float a){float k=frac(a/TAU*20+.5f);return 1.55f+.24f*(1-abs(2*k-1));},.02f,sun2);
  m.blob(son(.18f,0),120,0,[](float){return 1.38f;},.022f,sun1);m.blob(son(.23f,0),120,.82f,[](float){return 1.02f;},.015f,sun2);
 }
 void cloud(V o,float w,float hh,int seed,int mt,float pop){
  float dr=.10f*sin(t*.5f+seed)+.05f*t*(seed%2?1:-1);Map sky_=hinge(0,0,-3.3f,(1-spring(-.55f,1.15f,t,.02f))*1.05f);Map M=[=](V p){return sky_(V(o.x+p.x+dr,o.y+p.y+.03f*sin(t*.9f+seed*2.f),.29f+(o.z+3.3f-.29f)*pop+p.z*(.3f+.7f*pop)));};
  auto top=[=](float x){float y=.02f;for(int i=0;i<6;i++){float cx=mix(-.40f,.40f,i/5.f)*w,r=w*(.12f+.09f*H(seed*9+i))*(1-.35f*abs(i-2.5f)/2.5f),d=r*r-sq(x-cx);if(d>0)y=max(y,hh*.12f+sqrt(d)*hh/w*2.1f);}return (y+.045f*w)*sqrt(max(0.f,1-pow(abs(2*x/w),5.f)))-.045f*w*ss(.5f*w,.35f*w,abs(x));};
  m.strip(M,96,-w*.5f,w*.5f,[=](float x){return -.045f*w*ss(.5f*w,.35f*w,abs(x));},top,.025f,mt);
  Map M2=[=](V p){return M(V(p.x*.72f+w*.08f,p.y*.66f-.02f*w,p.z+.07f));};m.strip(M2,96,-w*.5f,w*.5f,[=](float x){return -.045f*w*ss(.5f*w,.35f*w,abs(x));},top,.025f,mt==cloud1?cloud2:cloud1);
 }
 void clouds(){
  float p=.02f+.98f*spring(.25f,1.3f,t,.05f),q=.02f+.98f*spring(.45f,1.5f,t,.05f);
  cloud(V(-2.2f,6.1f,-2.9f),2.6f,1.5f,1,cloud1,p);cloud(V(4.6f,6.2f,-2.88f),2.5f,1.4f,2,cloud2,q);cloud(V(3.6f,3.0f,-2.6f),2.1f,1.15f,3,cloud1,q);cloud(V(-.75f,4.2f,-2.75f),1.9f,1.0f,4,cloud2,p);cloud(V(1.3f,7.35f,-2.9f),2.2f,1.2f,6,cloud1,p);cloud(V(6.2f,4.4f,-2.8f),2.0f,1.1f,5,cloud1,q);
 }
 // ---------------- river and banks
 static float shore(float z,int s,int l){return 2.98f+.10f*sin(z*1.3f+s)+.05f*sin(z*3.1f+l*1.7f+s)+l*(.085f+.02f*sin(z*2+l));}
 void banks(){
  int c[2][6]={{sand2,sand,terr,olive2,olive,sand},{sand2,sand,stone,terr,olive2,stone}};
  for(int s:{-1,1})for(int l=0;l<6;l++)
   m.strip([=](V p){return V(s*p.y,.02f+l*.058f+p.z,p.x);},110,-3.15f,3.35f-.05f*l,[=](float z){return shore(z,s,l);},[](float){return 7.55f;},.046f,c[s>0][l]);
  // ghat steps in front of each tower
  for(int s:{-1,1})for(int k=0;k<5;k++)m.rect([=](V p){return V(s*p.x,.05f+k*.066f+p.z,p.y);},2.80f+k*.085f,1.15f,3.5f,2.25f,.05f,k%2?cream:sand);
 }
 void river(){
  m.rect(flat(.022f),-3.2f,-3.2f,3.2f,3.55f,.012f,wat[1]);
  const int N=16;for(int i=0;i<N;i++){
   float u=i/float(N-1),z=mix(-2.75f,3.42f,u);float start=-.75f+.95f*(1-u)*.9f+.1f*H(i);float a=(1-spring(start,start+.95f,t,.05f))*1.35f;
   float amp=mix(.075f,.165f,u*u),wl=mix(.42f,.86f,u)*(.9f+.2f*H(i+40)),sp=(i%2?1:-1)*(.17f+.05f*H(i+60)),w=1.75f+.6f*H(i+20),ph=TAU*H(i+80);
   float dx=sp*sin(t*w+ph)+ (i%2?.05f:-.05f)*t,dy=.03f*sin(t*w*1.13f+ph*2);
   float xl=-3.12f,xr=3.12f,c0=lane(z)-.46f,c1=lane(z)+.46f;int mt=wat[min(5,1+int(u*2.6f+H(i+9)*1.5f))];
   for(int side=0;side<2;side++)for(int lay=0;lay<2;lay++){
    float A0=side?c1:xl,B0=side?xr:c0;Map h=hinge(0,.03f,z-lay*.045f,a);Map M=[=](V p){return h(p);};
    auto crest=[=](float x){float xx=x-dx+side*.3f;float th=xx/wl*TAU+.55f*sin(xx*1.7f+ph)+.45f*sin(xx/wl*TAU);float c=.5f+.5f*cos(th);float var=.62f+.38f*sin(xx*1.15f+ph*3);float sharp=pow(c,2.2f)*.75f+.25f*c;float en=sqrt(sat((side?x-A0:B0-x)/.34f));return (.05f+(amp*1.45f*sharp*var+amp*.5f+dy)*en)+lay*.034f*(.4f+.6f*sharp);};
    m.strip(M,150,A0,B0,[](float){return 0.f;},crest,.02f,lay?foam:mt);
   }}
  for(int i=0;i<9;i++){float z=mix(-2.6f,3.2f,i/8.f);float x=lane(z)+.10f*sin(t*1.5f+i*1.9f);   // low ripples cut into the open channel
   m.strip(flat(.034f),24,x-.28f,x+.28f,[=](float q){return z+.045f*sin((q-x)*16)-.02f;},[=](float q){return z+.045f*sin((q-x)*16)+.02f*(1-sq((q-x)/.29f));},.008f,wat[3+i%2]);}
 }
 static float lane(float z){return .62f-.10f*z;}
 // ---------------- buildings: facade hinged on the ground, then side wall and roof fold back
 void house(float x,float z,float w,float h,float d,int wall,int trim,int cols,int rows,float t0,int roof=0,int seed=0){
  float g=.36f,a=(1-spring(t0,t0+.75f,t,.06f))*D90,b=ease(t0+.35f,t0+1.0f,t);Map H0=hinge(x,g,z,a);
  auto L=[=](float dz){return Map([=](V p){return H0(V(p.x,p.y,p.z+dz));});};
  m.rect(L(-.05f),-w*.5f+.01f,0,w*.5f-.01f,h-.02f,.012f,winM);
  float rh=h/rows,cw=w/cols;for(int r=0;r<rows;r++){float y=r*rh;m.rect(L(0),-w*.5f,y,w*.5f,y+rh*.34f,.026f,wall);m.rect(L(0),-w*.5f,y+rh*.82f,w*.5f,y+rh,.026f,wall);
   for(int c=0;c<=cols;c++){float xc=-w*.5f+c*cw;m.rect(L(0),max(-w*.5f,xc-cw*.24f),y+rh*.34f,min(w*.5f,xc+cw*.24f),y+rh*.82f,.026f,wall);}
   m.rect(L(.022f),-w*.5f-.015f,y+rh*.93f,w*.5f+.015f,y+rh*1.0f,.02f,trim);}
  // side wall: hinged on the facade's left edge; roof: hinged on its top edge
  float sb=(1-b)*D90*.98f;m.rect([=](V p){return H0(V(-w*.5f+p.x*sin(sb)+p.z*cos(sb),p.y,-.013f-p.x*cos(sb)));},0,0,d,h-.01f,.018f,trim);
  for(int r=0;r<rows;r++)m.rect([=](V p){return H0(V(-w*.5f-.012f+p.x*sin(sb)+p.z,p.y,-.013f-p.x*cos(sb)));},d*.3f,r*rh+rh*.36f,d*.7f,r*rh+rh*.8f,.012f,dark);
  m.rect([=](V p){return H0(V(p.x,h-p.y*cos(sb*.0f+D90*b)*.98f+p.z*sin(D90*b),-.02f-p.y*sin(D90*b)));},-w*.5f,0,w*.5f,min(d,h*.96f),.018f,roof==3?wall:cream);
  if(roof==1){m.strip(L(.012f),40,-w*.3f,w*.3f,[=](float){return h-.02f;},[=](float q){float r=w*.3f;return h+sqrt(max(0.f,r*r-q*q))*1.15f+.10f*w*expf(-sq(q/(.04f*w)));},.022f,teal);}       // dome
  if(roof==2){m.strip(L(.012f),2,-w*.56f,w*.56f,[=](float){return h-.01f;},[=](float q){return h+.02f+w*.30f*(1-abs(q)/(w*.56f));},.024f,trim);}  // gable
  if(roof==3)for(int k=0;k<cols*2;k++){float xc=mix(-w*.5f,w*.5f,(k+.5f)/(cols*2));m.rect(L(0),xc-w*.12f/cols,h-.01f,xc+w*.12f/cols,h+.05f,.026f,trim);}  // parapet
 }
 void tree(float x,float z,float s,int seed,float t0){
  float a=(1-spring(t0,t0+.7f,t,.08f))*D90;float sw=.025f*sin(t*1.7f+seed);Map h0=hinge(x,.36f,z,a);Map h=[=](V p){return h0(V(p.x+sw*p.y,p.y,p.z));};
  m.rect(h,-.02f*s,0,.02f*s,.42f*s,.03f,dark);int lf[3]={leaf3,leaf,leaf2};
  for(int k=0;k<3;k++){float r=.27f*s*(1-.17f*k);V o(.05f*s*(k-1),(.52f+.05f*k)*s,.045f*k-.02f);m.blob([=](V p){return h(p+o);},56,0,[=](float q){return r*(1+.10f*abs(sin(q*4+seed+k))+.05f*sin(q*7+k));},.018f,lf[(k+seed)%3]);}
 }
 void skyline(float z,float x0,float x1,int mt,int seed,float t0,float hs){
  float a=(1-spring(t0,t0+.8f,t,.05f))*D90;Map h=hinge(0,.10f,z,a);int n=int((x1-x0)/.17f);vector<std::pair<P2,P2>> s;
  for(int i=0;i<n;i++){float q0=mix(x0,x1,i/float(n)),q1=mix(x0,x1,(i+1)/float(n));float y=hs*(.45f+.75f*H(seed*50+i));if(H(seed*70+i)>.86f)y+=hs*.35f;s.push_back({{q0+.001f,0},{q0+.001f,y}});s.push_back({{q1,0},{q1,y}});}
  m.card(h,s,.022f,mt);
 }
 void town(){
  skyline(-2.95f,-6.5f,-1.75f,far1,1,.10f,.62f);skyline(-2.95f,1.95f,7.5f,far1,2,.15f,.92f);
  skyline(-2.6f,-6.5f,-2.55f,far2,3,.2f,.55f);skyline(-2.6f,2.55f,7.5f,far2,4,.25f,.80f);
  // Howrah side: red-brick station with clock towers
  float z=-1.55f;house(-4.02f,z,1.25f,.72f,.5f,brick,cream,6,2,.45f,3);house(-4.72f,z+.06f,.34f,1.18f,.34f,brick,cream,1,4,.6f,2);house(-3.34f,z+.06f,.30f,1.12f,.3f,brick,cream,1,4,.7f,2);house(-4.02f,z+.10f,.34f,1.02f,.3f,brick2,cream,1,3,.65f,1);
  house(-4.45f,-2.25f,.7f,.9f,.3f,ochre,brick2,4,3,.3f,3);house(-3.5f,-2.3f,.6f,.7f,.3f,terr,cream,3,2,.35f,3);
  house(-4.55f,1.55f,.72f,.62f,.4f,ochre,cream,3,2,.75f,3);house(-4.35f,2.65f,.85f,.46f,.4f,terr,cream,4,1,.95f,2);
  // Kolkata side: taller, cream and ochre
  house(3.62f,-1.35f,.62f,1.02f,.4f,cream,ochre,4,3,.5f,3);house(4.3f,-1.2f,.66f,1.28f,.4f,terr,cream,4,4,.6f,1);house(4.86f,-1.5f,.44f,1.7f,.3f,ochre,cream,3,6,.4f,3);
  house(3.75f,-2.15f,.5f,1.75f,.3f,teal,cream,3,7,.3f,3);house(4.4f,-2.2f,.55f,1.45f,.3f,cream,brick2,4,5,.35f,3);
  house(4.15f,1.7f,.8f,.72f,.4f,cream,terr,4,2,.8f,3);house(4.7f,2.7f,.7f,.5f,.35f,ochre,cream,3,1,1.0f,2);
  house(5.55f,-1.45f,.62f,1.15f,.4f,cream,brick2,4,4,.55f,3);house(5.2f,-2.25f,.55f,2.0f,.3f,terr,cream,3,8,.3f,3);house(6.05f,-2.3f,.5f,1.5f,.3f,teal,cream,3,6,.35f,3);house(5.7f,1.75f,.8f,.6f,.4f,terr,cream,4,2,.9f,3);house(5.6f,2.8f,.8f,.5f,.35f,cream,terr,4,1,1.0f,2);
  house(6.75f,-1.6f,.7f,1.3f,.4f,ochre,cream,4,4,.5f,1);house(7.0f,-2.4f,.6f,2.1f,.3f,cream,teal,3,8,.3f,3);house(6.9f,1.8f,.9f,.6f,.4f,cream,terr,4,2,.9f,3);
  house(-5.5f,-1.75f,.7f,.8f,.4f,cream,brick,4,3,.5f,3);house(-5.35f,1.8f,.7f,.55f,.4f,cream,terr,3,2,.8f,3);house(-5.9f,-2.4f,.7f,1.1f,.3f,terr,cream,4,4,.3f,3);
  const float tr[][3]={{5.35f,1.1f,1.0f},{6.2f,-1.f,1.0f},{5.1f,2.4f,1.0f},{-5.8f,1.0f,1.0f},{-5.6f,2.8f,1.1f},{-3.35f,-.95f,.9f},{-3.5f,2.55f,1.05f},{-3.95f,1.95f,.9f},{-3.62f,3.0f,1.15f},{-4.9f,2.2f,1.1f},{3.45f,-.85f,.85f},{3.6f,2.6f,1.0f},{3.5f,2.15f,.85f},{4.05f,3.0f,1.1f},{4.8f,1.35f,.9f},{-3.2f,-2.2f,.8f},{3.3f,-1.85f,.8f},{-4.85f,1.2f,.8f}};
  int i=0;for(auto&q:tr){tree(q[0],q[1],q[2],i,.5f+.06f*i);i++;}
 }
 // ---------------- the bridge
 // tower fold: lower half hinged at the caisson (turns 90 deg up from the bank), upper half folded back on it (turns 180 deg)
 struct Fold{float s,a0,a1;V operator()(V p)const{V B(s*TX,YB0,0),Q(s*TX-s*.05f,YMID,0);if(p.y>YMID){V q=p-Q;p=Q+rz(q,s*a1);}V q=p-B;return B+rz(q,-s*a0);}};
 Fold fold(int s){float d=s>0?.10f:0;return {float(s),(1-spring(1.40f+d,2.55f+d,t,.018f))*D90,(1-spring(1.85f+d,3.15f+d,t,.02f))*PI*.985f};}
 void tower(int s){
  Fold F=fold(s);float x0=s*TX,top=ytd(TX)+.10f;
  for(int l=0;l<4;l++)m.rect([=](V p){return V(p.x,.33f+l*.026f+p.z,p.y);},x0-.34f+l*.05f,-.62f+l*.05f,x0+.34f-l*.05f,.62f-l*.05f,.024f,l%2?stone:cream);  // caisson on the bank: no support in the water
  auto P=[=](float off){return Map([=](V p){return F(V(x0+p.z+off,p.y,-p.x));});};   // portal sheet in the y-z plane
  for(float off:{-.035f,.035f}){
   for(int q:{-1,1})m.rect(P(off),q*PL-.075f,YB0,q*PL+.075f,top,.024f,steel,YMID);
   const float ys[6]={.70f,1.12f,1.55f,2.02f,2.45f,top-.07f};for(float y:ys)m.rect(P(off),-PL,y-.035f,PL,y+.035f,.022f,steel);
   for(int k=0;k<5;k++){m.bar(P(off),{-PL,ys[k]},{PL,ys[k+1]},.045f,.018f,steel2,YMID);m.bar(P(off),{PL,ys[k]},{-PL,ys[k+1]},.045f,.018f,steel2,YMID);}}
  m.rect(P(0),-PL-.13f,top-.04f,PL+.13f,top+.05f,.13f,steel);
  // flanges: flaps on the leg edges that open 90 deg and stiffen the leg
  float b=(1-ease(2.75f,3.4f,t))*D90;
  for(int q:{-1,1})for(int e:{-1,1}){Map M=[=](V p){float w=p.x;return F(V(x0+e*(.04f+w*cos(b)),p.y,q*(PL+.02f)+q*w*sin(b)+p.z));};
   m.rect(M,0,YB0,.085f,top-.05f,.022f,steel,YMID);
   for(int k=0;k<11;k++){float y=.55f+k*.22f;if(abs(y+.1f-YMID)<.13f)continue;m.bar(M,{.0f,y},{.085f,y+.2f},.018f,.034f,steelD);}}
  m.rect([=](V p){return F(V(x0-s*.052f,YMID+p.y,p.x));},-PL-.07f,-.008f,PL+.07f,.008f,.004f,crease);
 }
 // an arm: a concertina of truss bays, hinged on each vertical, unfolding outward from the tower leg
 void arm(int s,bool sea){
  Fold F=fold(s);const int nC=6,nS=4,nA=4;int n=sea?nC+nS:nA;float lead=s<0?0:.09f;
  auto node=[&](int k){if(!sea)return TX+(AX-TX)*k/nA;return k<=nC?TX-(TX-TIP)*k/nC:TIP*(1-(k-nC)/float(nS));};
  float t0=sea?3.42f+lead:2.95f+lead,t1=sea?5.72f+lead*.6f:4.0f+lead;
  for(int zs:{-1,1}){
   V P(s*TX,0,zs*PL);float o=sea?-s:s;float run=0,full=sea?TX:AX-TX;
   for(int k=0;k<n;k++){
    int pr=k/2;float np=(n+1)/2;float ta=mix(t0,t1-.95f,pr/max(1.f,np-1)*.85f),e=ease(ta,ta+(sea?1.15f:.8f),t);
    float al=(1-e)*D90*.975f,th=(k%2?-1:1)*al;float x0=node(k),x1=node(k+1),Lb=abs(x1-x0);V d(o*cos(th),0,zs*sin(th)),nn(0);nn=V(-zs*o*sin(th)*1.f,0,cos(th));   // nn: outward normal (times zs)
    V A=P;float yb0=ybd(x0),yb1=ybd(x1),yt0=ytd(x0),yt1=ytd(x1);run+=Lb;
    float join=sea?ease(5.45f,6.0f,t):1;float sag0=0,sag1=0;if(sea){auto sg=[&](float q){return -.075f*sq(q/full)*(1-join)*ease(t0+.4f,t1,t)+.014f*sq(q/full)*sin((t-5.9f)*15)*expf(-max(0.f,t-5.9f)*3.4f)*ease(5.75f,5.95f,t);};sag0=sg(run-Lb);sag1=sg(run);}
    Map M=[=](V p){float u=p.x/Lb;V w=A+d*p.x+V(nn.x*zs*p.z,0,nn.z*zs*p.z);w.y=p.y+mix(sag0,sag1,u);return F(w);};
    auto bar=[&](P2 a,P2 b,float w,float th_,int mt,float off){m.bar([=](V p){return M(V(p.x,p.y,p.z+off));},a,b,w,th_,mt,YMID);};
    int mt=zs>0?steel:steel2;bool tie=k>=nC&&sea;
    bar({0,yb0+.03f},{Lb,yb1+.03f},.075f,.026f,mt,0);bar({0,yt0-.03f},{Lb,yt1-.03f},.080f,.026f,mt,0);
    bar({0,yb0+.03f},{Lb,yb1+.03f},.038f,.016f,zs>0?white:steel,.02f);bar({0,yt0-.03f},{Lb,yt1-.03f},.040f,.016f,zs>0?white:steel,.02f);
    bar({.022f,yb0},{.022f,yt0},.044f,.022f,mt,0);bar({Lb-.022f,yb1},{Lb-.022f,yt1},.044f,.022f,mt,0);
    float ym=(yb1+yt1)*.5f;
    if(!tie){bar({.03f,yt0-.05f},{Lb-.03f,ym},.038f,.016f,mt,-.012f);bar({.03f,yb0+.05f},{Lb-.03f,ym},.038f,.016f,mt,-.012f);}   // K-truss
    else{bar({.03f,yt0-.05f},{Lb-.03f,yb1+.05f},.038f,.016f,mt,-.012f);}                                                     // N-truss in the suspended span
    for(float y:{yb1+.03f,yt1-.03f})m.blob([=](V p){return M(V(Lb-.02f+min(p.x,.02f),y+p.y,p.z+.03f));},6,0,[](float){return .058f;},.012f,steelD);            // gussets
    // roadway and top bracing: flaps hinged on the chords, folded flat against the truss until the bay is straight
    float fb=(1-ease(ta+(sea?.75f:.5f),ta+(sea?1.45f:1.05f),t))*D90;
    auto flap=[&](float y0,float y1,float lift,float up){return Map([=](V p){float u=p.x/Lb,w=p.y;V q=A+d*p.x;float c=cos(fb),si=sin(fb);float in=-(.016f+w*c);q+=V(nn.x*zs*in,0,nn.z*zs*in);q.y=mix(y0+sag0,y1+sag1,u)+lift+up*w*si+p.z*c;return F(q);});};
    m.rect(flap(yb0,yb1,-.005f,1),0,0,Lb,PL-.017f,.022f,deckM);
    m.rect(flap(yb0,yb1,.010f,1),Lb*.2f,PL-.034f,Lb*.8f,PL-.018f,.006f,cream);
    m.rect(flap(yb0,yb1,.012f,1),0,.03f,Lb,.085f,.014f,stone);
    if(yt1-yb1>.55f||tie){Map T=flap(yt0,yt1,-.03f,-1);m.bar(T,{.02f,0},{.02f,PL-.017f},.036f,.016f,mt);m.bar(T,{.02f,0},{Lb-.02f,PL-.017f},.028f,.014f,steel2);}
    P=P+d*Lb;
   }
   if(sea&&s<0){   // the joint: an amber tab hinged on the Howrah tip folds 180 deg over the seam
    float c=(1-spring(5.75f,6.25f,t,.05f))*PI;for(int tp:{0,1}){float y=tp?ytd(0)-.03f:ybd(0)+.03f;V B=P;float vis=1;
     m.rect([=](V p){float w=p.x;return F(V(B.x-.07f+w*cos(c)*vis,y+p.y+B.y,B.z+zs*(.048f+w*sin(c)*.9f)+p.z));},0,-.062f,.15f,.062f,.016f,amber);}
   }
  }
 }
 void abut(){
  for(int s:{-1,1}){float e=spring(2.15f,3.0f,t,.03f);float x=s*(AX+.16f);float a=(1-e)*D90;   // box fold: walls lean flat, roof stays level
   auto M=[=](float zz){return Map([=](V p){return V(x+p.x,.37f+p.y*cos(a),zz+s*0.f-p.y*sin(a)*.95f+p.z);});};
   float h=ybd(AX)-.39f;for(float zz:{-.44f,.44f}){m.rect(M(zz),-.16f,0,.16f,h,.03f,stone);for(int k=0;k<3;k++)m.rect(M(zz+.02f),-.16f,k*h/3,.16f,k*h/3+.02f,.02f,cream);}
   m.rect([=](V p){return V(x+p.x,.375f+h*cos(a)+p.z,p.y-h*sin(a)*.95f);},-.17f,-.46f,.17f,.46f,.026f,deckM);
   if(s<0){taxi(x+.0f,.40f+h*cos(a),-h*sin(a)*.95f);}
  }}
 void taxi(float x,float y,float z){   // a yellow Kolkata taxi waits on the Howrah side, then crosses
  float go=sat((t-6.15f)/5.2f);go=go*go*(3-2*go)*1.0f;float X1=mix(x,2.6f,go);float yy=go>0?max(y,ybd(X1)+.012f):y;Map M=[=](V p){return V(X1+p.x,yy+p.y,z+.14f+p.z);};
  m.box(M,V(-.10f,.025f,-.045f),V(.10f,.075f,.045f),amber);m.box(M,V(-.055f,.075f,-.04f),V(.045f,.12f,.04f),amber);m.box(M,V(-.05f,.08f,-.043f),V(.04f,.108f,.043f),navy);
  for(float wx:{-.06f,.06f})m.blob([=](V p){return M(V(wx+p.x,.025f+p.y,.052f+p.z));},16,0,[](float){return .024f;},.012f,dark);
 }
 // ---------------- folded-card cargo boat, riding a slot in the page along the open channel
 void boat(){
  float k=ease(-3.f,11.5f,t);float z=-2.35f+.32f*sat(t/5)+ 0.f;float g=sat((t-4.6f)/5.8f);z=mix(-2.45f,-2.05f,sat(t/4.6f))+ (g<1?4.55f*(g*g*(3-2*g)*.55f+g*.45f):4.55f);(void)k;
  float x=lane(z);float ro=.05f*sin(t*2.1f),pi=.035f*sin(t*1.7f+1),bob=.018f*sin(t*2.4f);float yaw=.10f;
  Map M=[=](V p){p=rz(p,ro);p=V(p.x,p.y*cos(pi)-p.z*sin(pi),p.y*sin(pi)+p.z*cos(pi));return V(x+p.x*cos(yaw)+p.z*sin(yaw)*-1.f,.05f+bob+p.y,z+p.z*cos(yaw)+p.x*sin(yaw));};
  const float L=.62f;auto half=[=](float u){return .17f*(u>.55f?sqrt(max(0.f,1-sq((u-.55f)/.45f))):(u<.08f?.78f+.22f*u/.08f:1.f));};   // u=0 stern, 1 bow (+z)
  for(int q:{-1,1}){m.strip([=](V p){float u=p.x,h=p.y;float w=half(u)*mix(.70f,1.f,h/.2f);return M(V(q*(w+p.z),h,mix(-L*.9f,L*1.0f+h*.25f*u,u)));},30,0,1,[](float){return 0.f;},[](float u){return .17f+.07f*u*u*u;},.016f,navy);
   m.strip([=](V p){float u=p.x,h=p.y;float w=half(u)*mix(.70f,1.f,h/.2f)+.008f;return M(V(q*(w+p.z),h,mix(-L*.9f,L*1.0f+h*.25f*u,u)));},30,0,1,[](float u){return .135f+.07f*u*u*u;},[](float u){return .165f+.07f*u*u*u;},.012f,cream);
   m.strip([=](V p){float u=p.x,h=p.y;float w=half(u)*mix(.70f,1.f,h/.2f)+.006f;return M(V(q*(w+p.z),h,mix(-L*.9f,L*1.0f+h*.25f*u,u)));},30,0,1,[](float){return 0.f;},[](float){return .05f;},.012f,red);}
  m.rect(M,-.13f,0,.13f,.17f,.016f,navy);   // (inner bulkhead)
  m.strip([=](V p){return M(V(p.y,.135f+p.z,mix(-L*.9f,L*.97f,p.x)));},30,0,1,[=](float u){return -half(u)*.93f;},[=](float u){return half(u)*.93f;},.012f,sand);
  m.box(M,V(-.095f,.14f,-.46f),V(.095f,.27f,-.18f),cream);m.box(M,V(-.07f,.27f,-.42f),V(.07f,.345f,-.22f),cloud1);m.box(M,V(-.072f,.295f,-.424f),V(.072f,.325f,-.216f),navy);
  m.box(M,V(-.035f,.345f,-.36f),V(.035f,.475f,-.29f),red);m.box(M,V(-.038f,.43f,-.363f),V(.038f,.455f,-.287f),cream);
  m.box(M,V(-.09f,.14f,-.12f),V(.02f,.235f,.03f),terr);m.box(M,V(.0f,.14f,-.07f),V(.10f,.215f,.08f),ochre);m.box(M,V(-.08f,.14f,.07f),V(.06f,.225f,.23f),teal);
  m.rect([=](V p){return M(V(p.x,p.y,.40f+p.z));},-.008f,.14f,.008f,.50f,.016f,dark);
  m.strip([=](V p){return M(V(p.z+.02f*sin(p.x*20-t*7)*p.x*6,p.y,.40f-p.x));},10,0,.16f,[](float q){return .40f+q*.28f;},[](float q){return .49f-q*.28f;},.008f,amber);
  for(int q:{-1,1})m.strip([=](V p){return V(x+q*(.15f+p.x*.35f)+p.z,.05f+p.y,z+.42f-p.x*1.15f);},24,0,.75f,[](float){return 0.f;},[=](float u){return .015f+.055f*(1-u/.75f)*(1+.5f*sin(u*22-t*6));},.012f,foam);
 }
 void build(){mats();book();clouds();banks();river();town();tower(-1);tower(1);for(int s:{-1,1}){arm(s,false);arm(s,true);}abut();boat();}
};
static Camera view(float t,int W){
 struct K{float t;V from,at;float w;};
 static const K k[]={{0,V(-7.2f,6.0f,12.3f),V(-.25f,2.05f,-.2f),6.95f},{1.5f,V(-7.6f,5.5f,12.0f),V(-.34f,2.05f,-.1f),6.85f},{3.5f,V(-8.1f,4.3f,11.3f),V(-.42f,2.0f,0),6.75f},{5.95f,V(-7.3f,3.1f,11.2f),V(.05f,1.68f,0),5.35f},{7.7f,V(-6.5f,3.3f,11.7f),V(.18f,1.62f,.25f),5.5f},{10.0f,V(-5.7f,6.0f,14.0f),V(-.10f,2.55f,-.1f),8.1f}};
 const int n=6;int i=0;while(i<n-2&&t>k[i+1].t)i++;
 auto cr=[&](auto f){float u=sat((t-k[i].t)/(k[i+1].t-k[i].t)),h=k[i+1].t-k[i].t;auto a=f(k[i]),b=f(k[i+1]);auto ma=(i>0?(b-f(k[i-1]))*(h/(k[i+1].t-k[i-1].t)):(b-a)*.6f),mb=(i<n-2?(f(k[i+2])-a)*(h/(k[i+2].t-k[i].t)):(b-a)*0.f);
  float u2=u*u,u3=u2*u;return a*(2*u3-3*u2+1)+ma*(u3-2*u2+u)+b*(-2*u3+3*u2)+mb*(u3-u2);};
 V f=cr([](const K&q){return q.from;}),a=cr([](const K&q){return q.at;});float w=cr([](const K&q){return q.w;});
 Camera c;V n0=unit(a-f);float fd=dot(V(-.4f,1.2f,.1f)-f,n0);c.aim(f,a,w,.055f,fd);return c;
}
int main(int argc,char**argv){
 if(argc<6){fprintf(stderr,"howrah_paper W H SPP FIRST COUNT [STEP] > rgb24\n");return 1;}
 initNoise();int W=atoi(argv[1]),Hh=atoi(argv[2]),spp=atoi(argv[3]),f0=atoi(argv[4]),n=atoi(argv[5]),st=argc>6?atoi(argv[6]):1;
 Tracer T(W,Hh,spp);V ld=unit(V(-.62f,.80f,.60f));T.L.dir=ld;T.L.u=unit(cross(ld,Y));T.L.v=cross(T.L.u,ld);T.L.key=V(1.f,.83f,.62f)*3.35f;T.L.soft=.06f;T.L.at=V(0,2.2f,0);T.L.pool=8.5f;
 T.env=[](V d){float u=.5f+.5f*d.y;V e=mix(V(.10f,.075f,.06f),V(.42f,.44f,.50f),u*u);e+=V(.50f,.36f,.24f)*pow(sat(dot(d,unit(V(.75f,.35f,.55f)))),3.f);return e*.95f;};
 Mesh A,B;Frame f(W,Hh);
 for(int i=0;i<n;i++){float t=(f0+i*st)/30.f;
  A.begin();Book{A,t-.25f/30}.build();B.begin();Book{B,t+.25f/30}.build();
  if(A.p.size()!=B.p.size()){fprintf(stderr,"topology\n");return 3;}
  T.scene(A,B);T.cam=view(getenv("LOCKCAM")?atof(getenv("LOCKCAM")):t,W);/*LOCKCAM=10 holds one camera: Flow start and end frames*/T.render(f);grade(f,1.0f);f.write(.0039f,0);
  if(i==0)fprintf(stderr,"tris %zu\n",A.t.size());}
}
