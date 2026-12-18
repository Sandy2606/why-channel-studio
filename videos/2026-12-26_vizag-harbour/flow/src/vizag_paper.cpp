// Vizag harbour as a paper pop-up book: first and last frames for Google Flow (Frames to Video).
// Reuses the lab paper kit (filmmaking_lab/tests/2026-12-18_paper-popup). x = along the coast, right is north; +z = out to sea; y = up.
// Layout follows the 1843 plan, the Admiralty chart (1885-1952) and the modern map; simplified, not to scale.
#define main howrah_main
#include "howrah_paper.cpp"
#undef main
const float PX=6.4f,PB=-5.3f,PF=4.15f;
struct Viz:Book{
 bool bare=false;int deep,deep2,mud,mud2,pool,rock,rock2,ore,ore2,track,tile,grey,black,reed;
 static Map up(V o,float ry=0,float s=1){float c=cos(ry),q=sin(ry);return [=](V p){p=p*s;return V(o.x+p.x*c+p.z*q,o.y+p.y,o.z-p.x*q+p.z*c);};}
 void mats2(){mats();deep=m.mat(col(0x0b4a63));deep2=m.mat(col(0x1b6f88));mud=m.mat(col(0x8d8a56));mud2=m.mat(col(0xa39a62));pool=m.mat(col(0x8fb7a2));rock=m.mat(col(0x9b7556));rock2=m.mat(col(0x7f5c45));
  ore=m.mat(col(0x3a3036));ore2=m.mat(col(0x57454a));track=m.mat(col(0x5a3a28));tile=m.mat(col(0xb8573a));grey=m.mat(col(0x8f9498));black=m.mat(col(0x25282c));reed=m.mat(col(0x6f7f3a));}
 void base(){
  m.card([](V p){return V(p.x,-.36f+p.z,p.y);},{{{-30,-24},{-30,30}},{{30,-24},{30,30}}},.05f,wood);
  m.rect(flat(-.27f),-PX-.22f,PB-.1f,PX+.22f,PF+.22f,.10f,cover);
  for(int i=0;i<6;i++){float e=.05f*H(i+5);m.rect(flat(-.20f+i*.028f),-PX+e*.6f,PB,PX-e,PF-e,.018f,i%2?page:core);}
  m.rect(flat(-.015f),-PX,PB,PX,PF,.03f,page);
  Map h=hinge(0,0,PB,0);auto on=[&](float z){return Map([=](V p){return h(V(p.x,p.y,p.z+z));});};
  m.rect(on(-.10f),-PX-3.2f,-.05f,PX+3.2f,12.6f,.08f,cover);m.rect(on(-.03f),-PX-3,.0f,PX+3,12.4f,.03f,sky[0]);
  const float lev[5]={8.6f,7.0f,5.5f,4.2f,3.0f};
  for(int i=0;i<5;i++)m.strip(on(.03f+i*.055f),140,-PX-3,PX+3,[](float){return .02f;},[&](float x){return lev[i]+.16f*sin(x*(.9f+.13f*i)+i*2.1f)+.09f*sin(x*2.3f+i*1.3f)+.05f*noise(x*2.f,i*7.f);},.022f,sky[i+1]);
 }
 void sun(float x,float y){V C(x,y,PB+.30f);auto son=[&](float z,float r){return Map([=](V p){V q=rz(p,r);return V(C.x+q.x,C.y+q.y,C.z+z+p.z);});};
  m.blob(son(.02f,0),240,.5f,[](float a){float k=frac(a/TAU*20);return 1.28f+.27f*(1-abs(2*k-1));},.02f,sun3);m.blob(son(.10f,.1f),240,.4f,[](float a){float k=frac(a/TAU*20+.5f);return 1.10f+.18f*(1-abs(2*k-1));},.02f,sun2);m.blob(son(.18f,0),120,0,[](float){return .98f;},.022f,sun1);}
 void cl(float x,float y,float w,int seed,int mt){cloud(V(x,y,-2.9f+(PB+3.3f)*0+0),w,w*.56f,seed,mt,1);}
 // horizontal contour sheets: a hill built from stacked card
 template<class F>void hill(V c,int n,float dh,F shape,std::initializer_list<int> ms,float y0=.03f,V drift=V(0)){vector<int> mm(ms);
  for(int l=0;l<n;l++){float k=pow(1-l/float(n),.72f);V o=c+drift*(l/float(n));int mt=mm[min<int>(mm.size()-1,l*mm.size()/n)];
   m.blob([=](V p){return V(o.x+p.x,y0+(l+.5f)*dh+p.z,o.z+p.y);},140,0,[=](float a){return shape(a)*k*(1+.035f*noise(cos(a)*3+l*1.7f+c.x,sin(a)*3+l*.9f));},dh*.94f,mt);}}
 void ridge(float z,float x0,float x1,float h,int seed,int mt,float y0=.1f){m.strip([=](V p){return V(p.x,y0+p.y,z+p.z);},120,x0,x1,[](float){return 0.f;},[=](float x){return h*(.62f+.30f*sin(x*.9f+seed)+.16f*sin(x*2.1f+seed*2.3f)+.05f*noise(x*3,seed*5.f));},.03f,mt);}
 void ship(V o,float yaw,float s,int hull,int fun,bool cargo,int len=0){Map M0=up(o,yaw,s);Map M=[=](V p){return M0(p);};const float L=.62f+.25f*len;
  auto half=[=](float u){return .17f*(u>.55f?sqrt(max(0.f,1-sq((u-.55f)/.45f))):(u<.08f?.78f+.22f*u/.08f:1.f));};
  for(int q:{-1,1}){auto side=[=](float e){return Map([=](V p){float u=p.x,h=p.y;float w=half(u)*mix(.70f,1.f,h/.2f)+e;return M(V(q*(w+p.z),h,mix(-L*.9f,L*1.0f+h*.25f*u,u)));});};
   m.strip(side(0),30,0,1,[](float){return 0.f;},[](float u){return .17f+.07f*u*u*u;},.016f,hull);m.strip(side(.008f),30,0,1,[](float u){return .135f+.07f*u*u*u;},[](float u){return .165f+.07f*u*u*u;},.012f,cream);m.strip(side(.006f),30,0,1,[](float){return 0.f;},[](float){return .05f;},.012f,red);}
  m.strip([=](V p){return M(V(p.y,.135f+p.z,mix(-L*.9f,L*.97f,p.x)));},30,0,1,[=](float u){return -half(u)*.93f;},[=](float u){return half(u)*.93f;},.012f,sand);
  m.box(M,V(-.095f,.14f,-.22f),V(.095f,.25f,.12f),cream);m.box(M,V(-.075f,.25f,-.12f),V(.075f,.32f,.10f),cloud1);
  m.box(M,V(-.033f,.32f,-.07f),V(.033f,.50f,.0f),fun);m.box(M,V(-.036f,.45f,-.073f),V(.036f,.475f,.003f),cream);
  if(cargo){m.box(M,V(-.08f,.14f,.2f),V(.08f,.19f,.38f),ore);m.box(M,V(-.08f,.14f,-.48f),V(.08f,.19f,-.3f),ore);}
  for(float z:{.42f,-.4f})m.rect([=](V p){return M(V(p.x,p.y,z+p.z));},-.008f,.14f,.008f,.52f,.016f,dark);}
 // masula surf boat: high curved sides, pointed at both ends
 void masula(V o,float yaw,float s=1){Map M=up(o,yaw,s);for(int q:{-1,1})m.strip([=](V p){float u=p.x;return M(V(q*(.085f*sqrt(max(0.f,1-u*u))*(.6f+2.2f*p.y)+p.z),p.y+.05f*u*u,u*.27f));},24,-1,1,[](float){return 0.f;},[](float u){return .10f+.05f*u*u;},.012f,q>0?rock:track);
  m.rect([=](V p){return M(V(p.x,.055f+p.z,p.y));},-.06f,-.16f,.06f,.16f,.012f,sand2);for(int k=0;k<3;k++)m.bar([=](V p){return M(V(p.x,.10f+p.z-.0f,p.y));},{-.2f,-.12f+k*.12f},{.2f,-.10f+k*.12f},.016f,.012f,sand);}
 void crane(V o,float yaw,float s,int mt){Map M=up(o,yaw,s);m.box(M,V(-.05f,0,-.05f),V(.05f,.10f,.05f),mt);m.bar(M,{0,.08f},{.30f,.46f},.028f,.03f,mt);m.bar(M,{0,.10f},{-.02f,.30f},.026f,.03f,mt);m.bar(M,{-.02f,.30f},{.30f,.46f},.014f,.014f,black);m.bar(M,{.30f,.46f},{.30f,.24f},.010f,.010f,black);}
 void chimney(V o,float r,float h,int a,int b){Map M=up(o);m.box(M,V(-r,0,-r),V(r,h,r),a);m.box(M,V(-r*1.05f,h*.72f,-r*1.05f),V(r*1.05f,h*.86f,r*1.05f),b);}
 void tank(V o,float r,float h,int mt){for(int i=0;i<6;i++)m.blob([=](V p){return V(o.x+p.x,o.y+(i+.5f)*h/6+p.z,o.z+p.y);},40,0,[=](float){return r*(i==5?.97f:1);},h/6*.94f,i==4?cream:mt);}
 void waves(float z0,float z1,int N,bool lane,float jagX=0){
  for(int i=0;i<N;i++){float u=i/float(N-1),z=mix(z0,z1,u),amp=mix(.075f,.15f,u),wl=mix(.42f,.8f,u)*(.9f+.2f*H(i+40)),ph=TAU*H(i+80);float lx=lane_(z),lw=mix(.34f,.55f,u);int mt=wat[min(5,2+int(u*1.6f+H(i+9)*1.4f))];
   for(int side=0;side<(lane?2:1);side++)for(int lay=0;lay<2;lay++){float A0=lane?(side?lx+lw:-PX+.05f):-PX+.05f,B0=lane?(side?PX-.05f:lx-lw):PX-.05f;
    Map M=[=](V p){return V(p.x,.03f+p.y,z-lay*.045f+p.z);};auto crest=[=](float x){float c=.5f+.5f*cos(x/wl*TAU+ph+.55f*sin(x*1.7f+ph)),sh=pow(c,2.2f)*.75f+.25f*c,en=lane?sqrt(sat((side?x-A0:B0-x)/.34f)):1;if(sq((x+3.05f)/2.95f)+sq((z-.42f)/1.85f)<1)return .03f;return .05f+amp*1.45f*sh*(.62f+.38f*sin(x*1.15f+ph*3))*en+lay*.034f*(.4f+.6f*sh);};
    m.strip(M,200,A0,B0,[](float){return 0.f;},crest,.02f,lay?foam:mt);}}}
 static float lane_(float z){return .05f+.16f*max(0.f,z-1.f);}
 static float creek(float z){return .05f+.62f*sin((z+.2f)*1.35f)*ss(.1f,-1.1f,z);}
 static float cw(float z){return mix(.11f,.27f,ss(-3.6f,.2f,z))+.22f*ss(.35f,1.1f,z);}
 static float coast(float x){return 1.12f+.05f*sin(x*1.9f)+.04f*sin(x*4.1f)+.06f*(x-1);}
 static float nose(float a){float c=cos(a),s=sin(a);float r=1/sqrt(sq(c/2.75f)+sq(s/1.72f));return r*(1+.10f*expf(-sq((a-.55f)/.35f))-.05f*expf(-sq((a-1.5f)/.3f)));}   // a=0 points north (right), PI/2 out to sea
 // basin edge (harbour built): turning circle + arm running inland behind the town
 static bool basin(float x,float&a,float&b){a=1e9;b=-1e9;float r=1.02f,cx=-.05f,cz=-1.75f;if(abs(x-cx)<r){float h=sqrt(r*r-sq(x-cx));a=cz-h;b=cz+h;}
  if(x>-.1f&&x<2.95f){float c=mix(-2.0f,-3.35f,ss(-.1f,2.2f,x)),w=.62f;float e=sqrt(sat((2.95f-x)/.35f));a=min(a,c-w*e);b=max(b,c+w*e);}return a<b;}
 void world(bool built,bool bw,bool modern){
  base();sun(1.75f,4.05f);
  m.rect(flat(.022f),-PX,PB,PX,PF,.012f,built?deep:wat[1]);
  // distant lesser hills that shelter the back of the swamp (fixed)
  ridge(PB+.42f,-PX,PX,1.50f,1,far3);ridge(PB+.62f,-PX,PX,1.12f,4,far2);ridge(PB+.82f,-PX,PX,.78f,7,leaf2);
  const int N=220;
  if(!built){
   m.strip([](V p){return V(p.x,.075f+p.z,p.y);},N,-PX,PX,[](float){return PB+.3f;},[](float x){return abs(x)<.62f?.62f-.5f*sq(x/.62f):-.35f;},.07f,mud);
   // shallow pools and mud banks of the tidal swamp
   for(int i=0;i<30;i++){float x=mix(-3.0f,3.2f,H(i+300)),z=mix(-4.0f,-.95f,H(i+340));float w=.22f+.34f*H(i+360);int mt=i%3?pool:mud2;m.blob([=](V p){return V(x+p.x,.118f+.004f*(i%4)+p.z,z+p.y*.42f);},70,0,[=](float a){return w*(1+.22f*sin(a*3+i)+.13f*sin(a*5+i*2));},.014f,mt);}
   // the creek: the only way in
   for(int q=0;q<2;q++)m.strip([=](V p){return V(p.y,.150f+.012f*q+p.z,p.x);},140,-4.3f,1.16f,[=](float z){return creek(z)-cw(z)*(q?.72f:1);},[=](float z){return creek(z)+cw(z)*(q?.72f:1);},.012f,wat[q?3:4]);
   for(int i=0;i<46;i++){float x=mix(-3.0f,3.1f,H(i+500)),z=mix(-4.1f,-.8f,H(i+560));if(abs(x-creek(z))<.34f)continue;for(int k=0;k<4;k++)m.strip([=](V p){return V(x+k*.035f+p.x+(k-1.5f)*.25f*p.y,.11f+p.y,z+p.z+.01f*k);},2,-.016f,.016f,[](float){return 0.f;},[=](float q){return (.15f+.07f*H(i+k))*(1-abs(q)/.018f);},.010f,k%2?reed:leaf2);}
   // sand bar across the mouth
   for(int l=0;l<2;l++)m.blob([=](V p){return V(.05f+p.x,.05f+l*.035f+p.z,1.22f+p.y*.30f);},80,0,[=](float a){return (.62f-.14f*l)*(1+.10f*sin(a*2+1));},.03f,l?sand:sand2);
  }
  // land: right side (town strip). Before: the swamp lies behind it. After: reclaimed up to the basin edge.
  auto back=[=](float x){float b=mix(-.95f,PB+.3f,ss(3.0f,3.7f,x));if(built){float p,q;b=basin(x,p,q)?q:PB+.3f;}return b;};
  int c[6]={sand2,sand,stone,terr,olive,sand};
  for(int l=0;l<6;l++)m.strip([=](V p){return V(p.x,.045f+l*.056f+p.z,p.y);},N,.46f+l*.018f,PX,[=](float x){return back(x)+(built&&0?0:.02f*l);},[=](float x){return (coast(x)-l*.075f)-(1.0f)*expf(-sq((x-.40f)/.16f));},.052f,c[l]);
  if(built){
   // reclaimed ground beyond and to the left of the basin
   for(int l=0;l<6;l++){m.strip([=](V p){return V(p.x,.045f+l*.056f+p.z,p.y);},N,-1.1f,2.97f,[](float){return PB+.3f;},[=](float x){float p,q;return basin(x,p,q)?p-.01f*l:-3.3f;},.052f,l<5?(l%2?stone:grey):olive);
    m.strip([=](V p){return V(p.x,.045f+l*.056f+p.z,p.y);},N,-PX,-1.07f,[](float){return PB+.3f;},[](float){return -.4f;},.052f,l<5?(l%2?stone:grey):olive);
    m.strip([=](V p){return V(p.x,.045f+l*.056f+p.z,p.y);},60,-1.08f,-.37f-.015f*l,[=](float x){float p,q;return basin(x,p,q)?q:-1.75f;},[](float){return .2f;},.052f,l<5?(l%2?stone:grey):olive);}
   for(int i=0;i<16;i++){float z=mix(-3.5f,3.9f,i/15.f),x=z>-.9f?lane_(z):(z>-2.5f?-.05f:1.2f+.4f*(i%2));m.strip(flat(.036f),24,x-.2f,x+.2f,[=](float q){return z+.03f*sin((q-x)*18)-.012f;},[=](float q){return z+.03f*sin((q-x)*18)+.012f;},.006f,deep2);}
  }
  // Dolphin's Nose: south (left) of the mouth, pushed out to sea. Never changes. No lighthouse (the present one is later).
  hill(V(-3.05f,0,.42f),13,.155f,nose,{rock2,rock,rock,olive2,leaf3,leaf,olive,leaf2},.03f,V(-.55f,0,-.22f));
  for(int i=0;i<16;i++){float a=mix(-.5f,2.4f,H(i+700)),k=mix(.25f,.6f,H(i+720));float r=nose(a)*k;int l=int(13*(1-pow(k,1/.72f)))+0;float X1=-3.05f-.55f*l/13.f+cos(a)*r*.96f,Z1=.42f-.22f*l/13.f+sin(a)*r*.96f;treeAt(V(X1,.03f+.155f*(l+0)+.14f,Z1),.34f+.2f*H(i),i);}
  // Ross Hill: small, north (right) of the mouth
  hill(V(.98f,0,.12f),5,.10f,[](float a){return .50f/sqrt(sq(cos(a))+sq(sin(a)*1.25f));},{rock,olive,leaf,leaf2},.36f);
  miniHouse(V(1.0f,.86f,.10f),.20f,.15f,.16f,cream,tile,true);
  town(modern);
  // stone jetty with two small hand cranes, and masula boats
  for(int k=0;k<3;k++)m.rect([=](V p){return V(p.x,.10f+k*.075f+p.z,p.y);},2.25f+k*.02f,.9f,2.55f-k*.02f,1.85f-k*.03f,.07f,k%2?grey:stone);
  {crane(V(2.40f,.30f,1.70f),2.6f,.62f,track);crane(V(2.40f,.30f,1.35f),.4f,.62f,track);masula(V(1.55f,.36f,.98f),1.2f,.8f);masula(V(1.85f,.14f,1.78f),.5f,.95f);masula(V(3.05f,.14f,1.85f),-.6f,.95f);}
  waves(1.55f,3.95f,13,built);
  if(built){if(bare)harbourBare();else harbour(modern);}
  if(bw)breakwater();
  if(modern)industry();
 }
 void treeAt(V o,float s,int seed){int lf[3]={leaf3,leaf,leaf2};m.rect(up(o),-.018f*s,0,.018f*s,.42f*s,.03f,dark);for(int k=0;k<3;k++){float r=.27f*s*(1-.17f*k);V q(o.x+.05f*s*(k-1),o.y+(.5f+.05f*k)*s,o.z+.04f*k-.02f);m.blob([=](V p){return p+q;},40,0,[=](float a){return r*(1+.10f*abs(sin(a*4+seed+k)));},.018f,lf[(k+seed)%3]);}}
 void miniHouse(V o,float w,float h,float d,int wall,int roof,bool cross_=false){Map M=up(o);m.box(M,V(-w/2,0,-d/2),V(w/2,h,d/2),wall);for(float zz:{-d/2,d/2})m.strip([=](V p){return M(V(p.x,p.y,zz+p.z));},2,-w/2,w/2,[=](float){return h-.005f;},[=](float q){return h+w*.36f*(1-abs(q)/(w/2));},.014f,wall);
  for(int q:{-1,1})m.rect([=](V p){float k=p.x;return M(V(q*(k),h+w*.36f*(1-k/(w/2))+.012f+p.z,p.y));},0,-d/2-.02f,w/2+.03f,d/2+.02f,.014f,roof);
  for(int k=0;k<2;k++)m.rect([=](V p){return M(V((k?1:-1)*w*.24f+p.x,h*.35f+p.y,d/2+.012f+p.z));},-w*.09f,0,w*.09f,h*.42f,.008f,dark);
  if(cross_){m.box(M,V(-.028f,h,d/2-.05f),V(.028f,h+.15f,d/2+.01f),wall);m.rect([=](V p){return M(V(p.x,p.y,d/2+p.z));},-.006f,h+.15f,.006f,h+.24f,.01f,wall);m.rect([=](V p){return M(V(p.x,p.y,d/2+p.z));},-.026f,h+.19f,.026f,h+.203f,.01f,wall);}}
 void town(bool modern){int w[4]={cream,ochre,sand,terr},r[3]={tile,brick,terr};
  for(int i=0;i<34;i++){int c=i%9,rw=i/9;float x=1.72f+c*.40f+.10f*H(i)+.1f*(rw%2),z=.70f-rw*.40f+.05f*H(i+20);if(x>2.15f&&x<2.65f&&rw==0)continue;if(z<-.62f)continue;miniHouse(V(x,.37f,z),.26f+.07f*H(i+50),.13f+.07f*H(i+60),.22f,w[(i*7+rw)%4],r[(i*5)%3]);}
  for(int i=0;i<12;i++)treeAt(V(1.62f+i*.37f+.1f*H(i+90),.37f,.92f-.32f*(i%3)+.05f),.36f,i);
 }
 void harbourBare(){   // matches second 6.2 of the owner's Flow clip B: quay wall up, sheds still folded flat, no ship
  auto qz=[](float x){float p,q;basin(x,p,q);return q;};m.strip([&,qz](V p){return V(p.x,p.y,qz(p.x)+.015f+p.z);},40,1.0f,2.75f,[](float){return .03f;},[](float){return .41f;},.03f,cream);
  for(int k=0;k<3;k++){float x=1.22f+k*.55f,z=qz(x)+.62f;m.rect([=](V p){return V(x+p.x,.385f+p.z,z+p.y);},-.20f,-.10f,.20f,.10f,.02f,white);}}
 void harbour(bool modern){
  // quay wall, sheds, cranes and rails on the town side of the basin
  auto qz=[](float x){float p,q;basin(x,p,q);return q;};
  m.strip([&,qz](V p){return V(p.x,p.y,qz(p.x)+.015f+p.z);},40,1.0f,2.75f,[](float){return .03f;},[](float){return .41f;},.03f,cream);
  for(int k=0;k<3;k++){float x=1.22f+k*.55f;Map M=up(V(x,.37f,qz(x)+.50f),.42f);(void)M;miniHouse(V(x,.37f,qz(x)+.62f),.42f,.15f,.26f,k%2?cream:ochre,grey);}
  for(int k=0;k<4;k++){float x=1.08f+k*.45f;crane(V(x,.37f,qz(x)+.11f),1.9f,.62f,k%2?steel:steel2);}
  float x=1.62f;ship(V(x,.05f,qz(x)-.62f),1.12f,1.1f,black,red,true);
 }
 void breakwater(){   // island of rock south (left) of the channel, open gap to Dolphin's Nose
  for(int l=0;l<4;l++)for(int i=0;i<34;i++){float u=(i+.5f*(l%2))/34.f;float k=1-.16f*l;float x=mix(-1.72f,-.60f,.5f+(u-.5f)*k),z=2.60f-.18f*(u-.5f)*2+(H(i*7+l*91)-.5f)*(.46f-.10f*l);float r=.085f+.05f*H(i*3+l);Map M=up(V(x,.02f+l*.085f,z),H(i+l*40)*3);m.box(M,V(-r,0,-r*.8f),V(r,r*1.25f,r*.8f),(i+l)%3==0?stone:(i+l)%3==1?grey:rock);}
 }
 void industry(){
  // 1941 shipyard: south side of the basin, at the inland foot of Dolphin's Nose hill
  ship(V(-1.95f,.42f,-1.55f),1.25f,1.05f,terr,ochre,false);
  for(int k=0;k<5;k++)for(int q:{-1,1}){Map M=up(V(-1.95f,.37f,-1.55f),1.25f-D90);m.rect([=](V p){return M(V(-.56f+k*.28f+p.x,p.y,q*.30f+p.z));},-.016f,0,.016f,.50f,.022f,ochre);if(k==0)m.rect([=](V p){return M(V(p.x,.47f+p.y,q*.30f+p.z));},-.60f,0,.60f,.035f,.026f,ochre);}
  crane(V(-1.28f,.37f,-1.95f),.2f,1.6f,amber);miniHouse(V(-2.45f,.37f,-2.45f),.60f,.28f,.40f,brick,grey);miniHouse(V(-1.65f,.37f,-2.5f),.50f,.24f,.36f,ochre,grey);
  // 1957 refinery: further inland, behind the shipyard
  for(int k=0;k<5;k++)tank(V(-2.35f+k*.52f,.37f,-3.55f-.14f*(k%2)),.20f,.24f,k%2?cream:white);
  chimney(V(-2.15f,.37f,-4.15f),.045f,1.10f,cream,red);chimney(V(-1.05f,.37f,-4.2f),.04f,.95f,cream,red);for(int k=0;k<3;k++)tank(V(-1.78f+k*.22f,.37f,-4.15f),.06f,.55f+.16f*(k%2),steel);
  for(int k=0;k<3;k++)m.rect([=](V p){return V(p.x,.45f+k*.06f+p.z,-3.9f+p.y);},-2.5f,-.012f,-.1f,.012f,.02f,steel2);
  // the city spreads north (right) and inland
  int w[5]={cream,ochre,terr,teal,sand};for(int i=0;i<26;i++){int c=i%9,rw=i/9;float x=2.16f+c*.39f+.06f*H(i+3)+rw*.55f,z=-.80f-rw*.55f;float h=.30f+.26f*H(i+33)+.13f*c*.6f;Map M=up(V(x,.37f,z));float b=.145f;m.box(M,V(-b,0,-.12f),V(b,h,.12f),w[(i*3+rw)%5]);int f=max(2,int(h/.15f));for(int q=0;q<f;q++)for(int g=-1;g<2;g++)m.rect([=](V p){return M(V(g*.085f+p.x,.05f+q*h/f+p.y,.125f+p.z));},-.022f,0,.022f,.065f,.008f,(i+q+g)%4?dark:winM);}
 }
 // ---------------- Clip A: manganese mine to the sea
 static V path(float u){static const V k[]={V(-2.35f,0,-3.55f),V(-1.5f,0,-3.35f),V(.1f,0,-2.75f),V(1.35f,0,-1.95f),V(1.2f,0,-.95f),V(-.15f,0,-.25f),V(-.95f,0,.62f),V(-.45f,0,1.45f),V(.55f,0,2.0f),V(1.1f,0,2.2f)};const int n=10;u=sat(u)*(n-1);int i=min(n-2,int(u));float f=u-i;V a=k[max(0,i-1)],b=k[i],c=k[i+1],d=k[min(n-1,i+2)];return (b*2+(c-a)*f+(a*2-b*5+c*4-d)*(f*f)+(b*3-a-c*3+d)*(f*f*f))*.5f;}
 static float arc(float s){static float T[401];static bool ok=false;if(!ok){T[0]=0;for(int i=1;i<=400;i++)T[i]=T[i-1]+length(path(i/400.f)-path((i-1)/400.f));ok=true;}float L=T[400];s=clip(s,0,L);int lo=0,hi=400;while(hi-lo>1){int q=(lo+hi)/2;(T[q]<=s?lo:hi)=q;}return (lo+(s-T[lo])/max(1e-5f,T[hi]-T[lo]))/400.f;}
 static float arcLen(){static float L=0;if(L==0)for(int i=1;i<=400;i++)L+=length(path(i/400.f)-path((i-1)/400.f));return L;}
 Map onTrack(float s,float y,float sc){V p0=path(arc(s-.06f)),p1=path(arc(s+.06f)),c=path(arc(s)),d=unit(p1-p0);return [=](V p){p=p*sc;return V(c.x+d.x*p.z-d.z*p.x,y+p.y,c.z+d.z*p.z+d.x*p.x);};}
 void rail(float y){float L=arcLen();int n=int(L/.115f);for(int i=0;i<n;i++){Map M=onTrack(.03f+i*.115f,y,1);m.rect([=](V p){return M(V(p.x,.012f+p.z,p.y));},-.125f,-.022f,.125f,.022f,.022f,track);}
  for(int q:{-1,1})for(int k=0;k<1;k++)m.strip([=](V p){Map M=onTrack(p.x,y,1);return M(V(q*.075f+p.y,.035f+p.z,0));},260,0,L,[](float){return -.011f;},[](float){return .011f;},.026f,steelD);}
 void loco(float s,float y){const float S=1.28f;Map M=onTrack(s,y+.05f,S);auto wheels=[&](Map M,float z,float r,int mt){for(int q:{-1,1})m.blob([=](V p){return M(V(q*(.085f+p.z),r+p.y,z+p.x));},26,0,[=](float){return r;},.016f,mt);};
  for(float z:{-.10f,.02f,.14f})wheels(M,z,.052f,red);wheels(M,.26f,.034f,red);m.box(M,V(-.075f,.06f,-.2f),V(.075f,.085f,.33f),black);
  for(int i=0;i<9;i++)m.blob([=](V p){return M(V(p.x,.155f+p.y,-.06f+i*.042f+p.z));},40,0,[](float){return .072f;},.040f,i==2||i==6?amber:black);   // boiler from discs
  m.blob([=](V p){return M(V(p.x,.155f+p.y,.305f+p.z));},40,0,[](float){return .060f;},.014f,steelD);
  m.box(M,V(-.022f,.21f,.22f),V(.022f,.315f,.264f),black);m.box(M,V(-.03f,.31f,.212f),V(.03f,.33f,.272f),amber);m.box(M,V(-.02f,.21f,.08f),V(.02f,.255f,.12f),amber);
  m.box(M,V(-.085f,.085f,-.2f),V(.085f,.27f,-.06f),black);m.rect([=](V p){return M(V(p.x,.285f+p.z,p.y));},-.10f,-.23f,.10f,-.035f,.016f,red);
  Map T=onTrack(s-.49f,y+.05f,S);wheels(T,-.08f,.036f,red);wheels(T,.08f,.036f,red);m.box(T,V(-.08f,.06f,-.14f),V(.08f,.19f,.14f),black);m.box(T,V(-.06f,.19f,-.11f),V(.06f,.215f,.11f),ore);
  for(int k=0;k<5;k++){Map Q=onTrack(s-.98f-k*.48f,y+.05f,S);wheels(Q,-.09f,.034f,dark);wheels(Q,.09f,.034f,dark);m.box(Q,V(-.085f,.06f,-.155f),V(.085f,.17f,.155f),k%2?brick:brick2);m.rect([=](V p){return Q(V(p.x,.172f+p.z,p.y));},-.083f,-.153f,.083f,.153f,.01f,ore);
   for(int l=0;l<3;l++)m.blob([=](V p){return Q(V(p.x*.9f,.18f+l*.022f+p.z,p.y*1.75f));},20,0,[=](float a){return (.078f-.02f*l)*(1+.12f*sin(a*5+l+k));},.02f,l%2?ore2:ore);}}
 void smoke(float s,float y){V c=path(arc(s+.31f));for(int i=0;i<5;i++){V o(c.x-.10f*i-.02f,y+.60f+.15f*i,c.z-.05f*i);float r=.075f+.028f*i;m.blob([=](V p){return V(o.x+p.x,o.y+p.y,o.z+p.z);},50,0,[=](float a){return r*(1+.16f*abs(sin(a*2.5f+i)));},.016f,i%2?cloud2:cloud1);}}
 void mine(float go,float pop){
  base();sun(1.55f,4.35f);
  auto ca=[](float x){return 2.42f+.08f*sin(x*1.7f)+.05f*sin(x*3.7f);};
  m.rect(flat(.022f),-PX,PB,PX,PF,.012f,wat[1]);int c[6]={sand2,sand,stone,terr,olive2,olive};
  for(int l=0;l<6;l++)m.strip([=](V p){return V(p.x,.045f+l*.056f+p.z,p.y);},200,-PX,PX,[](float){return PB+.3f;},[=](float x){return ca(x)-l*.10f-(l==5?.42f:0)-(l==4?.15f:0);},.052f,c[l]);
  float G=.36f;
  ridge(PB+.42f,-PX,PX,2.1f,3,far3,.3f);ridge(PB+.62f,-PX,PX,1.5f,5,far2,.3f);
  for(int l=0;l<4;l++)m.blob([=](V p){return V(-.1f+p.x,G+.004f*l+p.z,-1.5f+p.y*.9f);},90,0,[=](float a){return (1.5f-.28f*l)*(1+.16f*sin(a*2+l)+.07f*sin(a*5));},.010f,l%2?sand:leaf2);
  // open quarry cut in terraces into a reddish hill
  hill(V(-2.95f,0,-3.75f),11,.165f,[](float a){return 1.85f*(1+.10f*sin(a*2+.6f))*(1-.34f*expf(-sq((a-.85f)/.42f)));},{rock2,tile,ore2,rock,ore,tile,rock,olive,leaf},G);
  rail(G);
  // ore heaps beside the line
  for(int k=0;k<4;k++)hill(V(-1.15f+k*.42f,0,-3.98f+.10f*k),4,.065f,[](float a){return .21f*(1+.1f*sin(a*3));},{ore,ore2},G);
  // sheds and the loading stage hinge up from the page
  auto sh=[&](float x,float z,float w,float h,int wl,int rf){float a=(1-pop)*D90;Map Hh=hinge(x,G+.02f,z,a);auto L=[=](float dz){return Map([=](V p){return Hh(V(p.x,p.y,p.z+dz));});};
   m.rect(L(0),-w/2,0,w/2,h,.024f,wl);m.strip(L(.0f),2,-w/2-.04f,w/2+.04f,[=](float){return h-.01f;},[=](float q){return h+w*.28f*(1-abs(q)/(w/2+.04f));},.026f,rf);for(int k=0;k<3;k++)m.rect(L(.018f),-w*.36f+k*w*.28f,h*.2f,-w*.20f+k*w*.28f,h*.62f,.01f,dark);
   float b=pop*D90;for(int q:{-1,1})m.rect([=](V p){return Hh(V(q*w/2*(1)+p.z-q*p.x*cos(b)*0,p.y,-p.x*sin(b)*.9f-.012f));},0,0,w*.6f*max(.02f,pop),h,.018f,wl);
   for(int q:{-1,1})m.rect([=](V p){return Hh(V(q*p.x,h+w*.28f*(1-p.x/(w/2+.04f))+.012f+p.z,-p.y*max(.02f,pop)));},0,0,w/2+.06f,w*.62f,.016f,rf);};
  sh(.35f,-3.55f,.62f,.34f,ochre,grey);sh(1.15f,-3.30f,.50f,.28f,brick,grey);sh(-1.25f,-2.45f,.46f,.26f,cream,tile);sh(2.35f,-.95f,.60f,.28f,ochre,tile);sh(2.30f,-2.25f,.44f,.24f,terr,tile);
  sh(-2.15f,.35f,.50f,.26f,cream,tile);sh(-2.6f,1.2f,.42f,.22f,ochre,brick);sh(2.35f,1.0f,.46f,.25f,terr,tile);sh(1.75f,.55f,.40f,.22f,cream,brick);
  // timber loading stage over the line
  {Map Hh=hinge(-.62f,G+.02f,-3.40f,(1-pop)*D90);for(int k=0;k<4;k++)m.rect(Hh,-.45f+k*.28f,0,-.41f+k*.28f,.46f,.03f,track);m.rect(Hh,-.50f,.44f,.50f,.49f,.05f,track);m.bar(Hh,{-.43f,.02f},{-.13f,.44f},.022f,.02f,track);m.bar(Hh,{.15f,.02f},{.43f,.44f},.022f,.02f,track);}
  const float tr[][3]={{1.9f,-2.9f,.7f},{2.7f,-1.7f,.8f},{-2.1f,-1.6f,.8f},{-2.7f,-1.0f,.9f},{-1.7f,-.9f,.7f},{2.8f,.1f,.85f},{.45f,.55f,.65f},{1.1f,1.05f,.65f},{-2.9f,.55f,.8f},{.25f,-1.55f,.7f},{-.45f,-1.35f,.6f},{2.95f,1.4f,.7f},{-1.75f,1.55f,.65f}};int i=0;
  for(auto&q:tr){V o(q[0],G,q[1]);if(pop>.5f)treeAt(o,q[2],i);else{float s=q[2];for(int k=0;k<3;k++){float r=.27f*s*(1-.17f*k);V cc(o.x,G+.02f+.02f*k,o.z-.4f*s);m.blob([=](V p){return V(cc.x+p.x,cc.y+p.z,cc.z+p.y);},40,0,[=](float a){return r*(1+.10f*abs(sin(a*4+i+k)));},.016f,k==0?leaf3:k==1?leaf:leaf2);}}i++;}
  // end of the line: buffer stop at the beach
  {Map M=onTrack(arcLen()-.02f,G,1);m.box(M,V(-.14f,0,-.03f),V(.14f,.14f,.03f),red);}
  float s=mix(3.05f,arcLen()-.50f,go);loco(s,G);smoke(s,G);
  masula(V(1.55f,.14f,2.95f),1.0f,1.15f);masula(V(.55f,.16f,3.15f),.7f,1.15f);masula(V(2.0f,.36f,2.22f),1.4f,1.0f);ship(V(-1.55f,.07f,3.35f),1.75f,1.05f,navy,red,false);
  waves(2.75f,3.98f,7,false);
 }
};
static float ezp(float a){a=sat(a);return a*a*a*(a*(6*a-15)+10);}
int main(int argc,char**argv){
 if(argc<5){fprintf(stderr,"vizag_paper W H SPP FRAME(A0 A1 B0 B1 C0 C1 | push FIRST COUNT TOTAL) > rgb24\n");return 1;}
 initNoise();int W=atoi(argv[1]),Hh=atoi(argv[2]),spp=atoi(argv[3]);std::string f=argv[4];bool push=f=="push";int f0=push?atoi(argv[5]):0,n=push?atoi(argv[6]):1,tot=push?atoi(argv[7]):1;
 Tracer T(W,Hh,spp);V ld=unit(V(-.52f,.86f,.55f));T.L.dir=ld;T.L.u=unit(cross(ld,Y));T.L.v=cross(T.L.u,ld);T.L.key=V(1.f,.85f,.66f)*3.3f;T.L.soft=.06f;T.L.at=V(0,1.2f,-.4f);T.L.pool=10.f;
 T.env=[](V d){float u=.5f+.5f*d.y;V e=mix(V(.10f,.075f,.06f),V(.42f,.44f,.50f),u*u);e+=V(.50f,.36f,.24f)*pow(sat(dot(d,unit(V(.75f,.35f,.55f)))),3.f);return e;};
 Frame o(W,Hh);
 for(int i=0;i<n;i++){Mesh A;A.begin();Viz v{{A,50.f+(f0+i)/24.f}};v.mats2();v.bare=push;
  if(f=="A0")v.mine(0,0.0f);else if(f=="A1")v.mine(1,1);else if(f=="B0")v.world(false,false,false);else if(f=="B1"||push)v.world(true,false,false);else if(f=="C0")v.world(true,true,false);else v.world(true,true,true);
  Mesh B=A;T.scene(A,B);V from(1.3f,9.6f,11.6f),at(.05f,1.15f,-.75f);float w=f[0]=='A'?6.7f:6.9f,ap=.030f;if(push){float u=(f0+i)/float(tot-1);float e=ezp(u*.5f+.0f)*2;e=min(1.f,e);from=mix(from,V(.22f,3.1f,5.6f),e);at=mix(at,V(.04f,.35f,-.35f),e);w=mix(6.9f,3.0f,e);ap=mix(.030f,.02f,e);}
  Camera c;V n0=unit(at-from);c.aim(from,at,w,ap,dot((push?at:V(0,.4f,-.3f))-from,n0));T.cam=c;T.render(o);grade(o,1.0f);o.write(.0039f,0);fflush(stdout);}
}
