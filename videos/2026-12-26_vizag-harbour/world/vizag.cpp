// WHY? "Why did Vizag sink two ships to save its harbour?" · one miniature Vizag for the whole film (RECONSTRUCTION)
// x = along the coast, +x north (right of frame); +z = out to sea; y = up; metres, depths exaggerated about 1.4x so they read.
// Layout: 1843 plan, Admiralty chart 1885-1952, present map. Breakwater/trap position from the ICCE paper's description; exact angle approximate.
// Usage: vizag SHOT W H SPP FIRST COUNT FPS [k=v ...] > rgb24
#include "diorama.hpp"
#include <map>
#include <string>
static std::map<std::string,float> P;static float A(const char*k,float d){auto i=P.find(k);return i==P.end()?d:i->second;}
static float ez(float a,float b,float t){t=sat((t-a)/(b-a));return t*t*t*(t*(6*t-15)+10);}
struct State{bool built=true;bool trap=false;float trapFill=0,chanFill=0;bool block=false;float zf=900;float lee=0,surf=0,amp=1;float t=0;float flow=0,deep=0;float bigZ=-9999,big=0;};
static State G;
const V BW(-175,0,205);const float BWY=-.06f;   // breakwater centre and yaw
const V TR(-112,0,92);                        // sand trap centre
static float shore(float x){return 6*sin(x*.011f+1)+3*sin(x*.037f)+(x>60?.03f*(x-60):0);}
static float hillH(float x,float z){float n=.16f*fbm(x*.007f,z*.007f,5);float a=sq((x+455)/265)+sq((z+45)/(z>-45?205.f:260.f));float h=178*pow(max(0.f,1-a*(1+n*1.6f)),.82f)*(1+n);float b=sq((x+760)/260)+sq((z+330)/300);h=max(h,190*pow(max(0.f,1-b),.8f)*(1+n));return h;}
static float creekX(float z){return 62*sin((z+25)*.0115f)*ss(-60.f,-200.f,z)-8;}
static float ground(float x,float z){
 float s=z-shore(x),y;if(s>0)y=-min(13.5f,.085f*s*(1-.36f*ss(40.f,200.f,s)))-.12f*sin(x*.10f+z*.35f+3*noise(x*.02f,z*.02f))*ss(8.f,40.f,s);else y=min(4.6f,-s*.22f);
 y+=.35f*fbm(x*.03f,z*.03f,3)*ss(0.f,-20.f,s);
 float sw=ss(-165.f,-215.f,z)*(1-ss(330.f,430.f,x));   // the tidal swamp behind the town
 if(!G.built){y=mix(y,.35f+1.1f*fbm(x*.016f+3,z*.021f,4),sw);float w=mix(9.f,26.f,ss(-500.f,0.f,z)),d=abs(x-creekX(z));if(z<26&&z>-900)y=min(y,mix(-1.3f,4.f,ss(w,w+16,d)));
  if(s>0)y=max(y,-.8f-.0014f*(sq(x*.75f)+sq((z-26)*1.5f)));}   // sand bar at the mouth
 else{y=mix(y,4.4f,sw);float fl=-18.f-G.deep;if(G.chanFill>0){float u=(x+8)/46;fl+=G.chanFill*(10.f+G.deep)*expf(-sq((u+.75f)*1.15f))*(.75f+.25f*noise(x*.03f,z*.045f))+G.chanFill*2.2f;}
  float c=abs(x+8);if(z>-270)y=min(y,max(fl,fl+(c-34)*.62f));float b=sqrt(sq(x+20)+sq(z+345));y=min(y,max(-13.f,-13+(b-118)*1.5f));
  if(x>0&&x<420&&z<-260){float ac=mix(-345.f,-560.f,ss(0.f,330.f,x));y=min(y,max(-12.f,-12+(abs(z-ac)-52)*1.5f));}}
 if(G.trap){float u=sqrt(sq((x-TR.x)/50)+sq((z-TR.z)/38));float fl=mix(-29.f,-17.f,G.trapFill)+1.1f*noise(x*.09f,z*.09f);y=min(y,max(fl,fl+(u-.62f)*34));}
 {float hh=hillH(x,z),h=hh-13-34*(1-ss(0.f,9.f,hh)),k=sat(.5f+.5f*(h-y)/7.f);y=mix(y,h,k)+7.f*k*(1-k);}float r=sqrt(sq(x-112)+sq((z+88)*1.05f));if(r<64)y=max(y,4+46*pow(max(0.f,1-sq(r/64)),1.15f)*(1+.1f*noise(x*.05f,z*.05f))-.01f);
 if(z<-760)y=max(y,-30+(.0f+190)*ss(-760.f,-1180.f,z)*(.45f+.55f*fbm(x*.0035f+5,z*.002f,4)+.35f));
 return y;}
static V terrainC(V p,V n,V){
 float y=p.y;if(G.block&&n.y<.35f&&(p.z>G.zf-.8f||abs(p.x)>549)){float d=ground(p.x,p.z-1.5f)-y;d+=1.2f*noise(p.x*.03f,y*.1f);   // section through the sea bed
   V c=d<3.2f?col(0xd6b27c):d<9?col(0xa98d62):d<17?col(0x7b6a55):d<27?col(0x8c5a3c):col(0x5d4a44);float st=fbm(p.x*.02f,y*1.1f,3);c=c*(1+.22f*st);return c;}
 float k=fbm(p.x*.02f,p.z*.02f,4),st=1-n.y;V sand=col(0xcdb084),c;
 if(y<.9f){c=mix(sand,col(0x9c8660),ss(0.f,-16.f,y));c=c*(1+.16f*k+.07f*sin((p.x*.22f+p.z*.55f)+4*noise(p.x*.03f,p.z*.03f)));if(y<.3f&&y>-1.2f)c=c*.82f;
  if(G.flow>0&&y<-1){float w=ss(.1f,.65f,noise(p.x*.035f-G.t*1.1f,p.z*.11f+2*noise(p.x*.01f,p.z*.02f)));float lane=ss(172.f,138.f,p.z)*ss(20.f,60.f,p.z)*ss(40.f,-40.f,p.x);c=mix(c,col(0xe9a83a),G.flow*w*lane*.34f);}
  if(p.z<-165&&!G.built)c=mix(c,col(0x6c6a3c),.75f);}
 else{V g=mix(col(0x5c6a36),col(0x83804a),.5f+.6f*k);V rock=mix(col(0x7d5240),col(0x66564a),.5f+.7f*noise3(p*.05f));float h=hillH(p.x,p.z)-13;bool hill=h>y-5.5f;
  if(hill){c=mix(g*.85f,rock*(1+.2f*noise3(p*V(.02f,.25f,.02f))),ss(.20f,.46f,st+.10f*k));c=mix(c,rock*.8f,ss(9.f,2.f,y));}
  else if(p.z<-700)c=mix(mix(g,col(0x7c8c84),.72f),col(0xb9b7a0),.30f);else if(p.x>60&&p.z>-170&&p.z<20)c=mix(sand*.93f,g,ss(.05f,.5f,k+.3f*noise(p.x*.06f,p.z*.06f))*ss(1.5f,4.f,y)*.75f);
  else c=G.built?mix(g,sand*.85f,.35f+.4f*k):mix(g,col(0x7b7a40),.5f);}
 return c;}
// ---------- builders
static const V blackP=col(0x17191c),whiteP=col(0xe9e2d2),redB=col(0x8e3a2a),buff=col(0xc9a163),deckW=col(0xa98257),steelG=col(0x6f7a80),brassC=col(0xb98d3e);
struct ShipO{bool scorch=false;float fill=0;bool boats=true;int seed=1;V hull=blackP;bool bands=true;};
static void ship(Mesh&m,Xf T,ShipO o){ // 400 x 53 x 24.7 ft passenger-cargo steamer; local origin at the keel amidships, +x = bow
 m.T=T;const float L=122,D=10.4f;int hk=HULL;unsigned hb=m.mat(o.hull,hk),hr=m.mat(redB,hk),hw=m.mat(whiteP,o.scorch?SCORCH:ENAMEL),dk=m.mat(deckW,TIMBER),wh=m.mat(whiteP,o.scorch?SCORCH:ENAMEL),gl=m.mat(col(0x10181c),ENAMEL),bk=m.mat(blackP,ENAMEL),bf=m.mat(buff,o.scorch?SCORCH:ENAMEL),tb=m.mat(col(0x6e4c30),TIMBER);
 auto hbF=[](float u,float h){float e=u>.60f?max(0.f,1-pow((u-.60f)/.40f,2.3f)):u<.2f?1-.75f*pow((.2f-u)/.2f,2.f):1;float low=mix(u>.75f?.45f:u<.12f?.15f:.80f,1.f,ss(0.f,.55f,h));return 8.1f*max(.015f,e)*low;};
 auto sheer=[&](float u){return D+2.2f*pow(max(0.f,u-.5f)*2,2.2f)+1.2f*pow(max(0.f,.5f-u)*2,2.5f);};auto px=[&](float u,float h){return -L/2+L*u+(u>.9f?3.f*(h-.4f)*(u-.9f)/.1f:0)-(u<.06f?3.f*(1-h)*(0.06f-u)/.06f*-1:0);};
 auto strake=[&](float h0,float h1,unsigned mt,float out){const int n=56;for(int s:{-1,1})for(int i=0;i<n;i++){float a=i/float(n),b=(i+1)/float(n);auto q=[&](float u,float h){return V(px(u,h),h*sheer(u),s*(hbF(u,h)+out));};const int k=h1-h0>.2f?4:1;for(int j=0;j<k;j++){float y0=mix(h0,h1,j/float(k)),y1=mix(h0,h1,(j+1)/float(k));unsigned st=m.p.size();V nn=unit(cross(q(b,y0)-q(a,y0),q(a,y1)-q(a,y0)));if(nn.z*s<0)nn=-nn;for(V p:{q(a,y0),q(b,y0),q(b,y1),q(a,y1)})m.v(p,nn);m.tri(st,st+1,st+2,mt);m.tri(st,st+2,st+3,mt);}}};
 strake(0,.50f,hr,0);strake(.50f,1.0f,hb,0);strake(.50f,.525f,hw,.05f);strake(1.f,1.09f,hb,0);
 {const int n=40;for(int i=0;i<n;i++){float a=i/float(n),b=(i+1)/float(n);m.quad(V(px(a,1),sheer(a),-hbF(a,1)),V(px(a,1),sheer(a),hbF(a,1)),V(px(b,1),sheer(b),hbF(b,1)),V(px(b,1),sheer(b),-hbF(b,1)),dk);}}
 for(int i=0;i<26;i++)for(int s:{-1,1}){float u=.2f+i*.023f;m.box(V(px(u,.8f),.80f*D,s*(hbF(u,.8f)+.02f)),V(.28f,.28f,.08f),gl);}   // portholes
 // forecastle, poop, midship house of two decks with promenades
 m.box(V(50,D+3.2f,0),V(4.5f,.9f,3.0f),hb);m.box(V(-54,D+2.1f,0),V(5,1.2f,5.2f),wh);m.box(V(-54,D+3.4f,0),V(5.4f,.12f,5.7f),dk);
 m.box(V(-2,D+1.5f,0),V(21,1.5f,6.6f),wh);m.box(V(-2,D+3.1f,0),V(22.5f,.14f,8.0f),dk);m.box(V(-1,D+4.5f,0),V(18,1.35f,5.2f),wh);m.box(V(-1,D+5.95f,0),V(20,.13f,7.4f),dk);m.box(V(13,D+7.2f,0),V(3.4f,1.2f,4.2f),wh);m.box(V(13,D+8.5f,0),V(3.9f,.12f,7.6f),dk);m.box(V(14.5f,D+9.3f,0),V(.12f,.7f,6.2f),wh);
 for(int d=0;d<2;d++)for(int i=0;i<15;i++)for(int s:{-1,1}){float x=-20+i*2.55f;m.box(V(x,D+1.65f+d*3,s*((d?5.2f:6.6f)+.02f)),V(.45f,.5f,.05f),gl);}
 for(int i=0;i<7;i++)m.box(V(16.45f,D+7.4f,-3.3f+i*1.1f),V(.06f,.45f,.40f),gl);
 for(int s:{-1,1}){for(int i=0;i<18;i++){float x=-23.5f+i*2.6f;m.tube(V(x,D+.2f,s*7.85f),V(x,D+3.0f,s*7.85f),.09f,.09f,wh,5,false);if(x<19)m.tube(V(x,D+3.2f,s*7.25f),V(x,D+5.9f,s*7.25f),.08f,.08f,wh,5,false);}
  for(float y:{3.75f,4.2f})m.tube(V(-24,D+y,s*7.85f),V(20,D+y,s*7.85f),.05f,.05f,wh,4,false);for(float y:{6.6f,7.05f})m.tube(V(-20,D+y,s*7.25f),V(9,D+y,s*7.25f),.05f,.05f,wh,4,false);
  if(o.boats)for(int i=0;i<3;i++){float x=-15+i*8.5f;m.blob(V(x,D+7.5f,s*6.8f),V(3.4f,.85f,1.05f),wh,i,0,12,6);for(float q:{-2.4f,2.4f})m.tube(V(x+q,D+6,s*5.9f),V(x+q,D+9.0f,s*7.0f),.10f,.08f,bk,5,false);}}
 // funnel: black with two white bands (British India line)
 {V f0(1,D+6,0),f1(-.9f,D+19,0);auto at=[&](float k){return mix(f0,f1,k);};m.tube(at(0),at(.60f),1.75f,1.72f,bk,20,false);m.tube(at(.60f),at(.68f),1.74f,1.74f,wh,20,false);m.tube(at(.68f),at(.74f),1.72f,1.72f,bk,20,false);m.tube(at(.74f),at(.82f),1.74f,1.74f,wh,20,false);m.tube(at(.82f),at(1),1.72f,1.72f,bk,20,true);}
 for(int i=0;i<4;i++)for(int s:{-1,1}){float x=-12+i*5.5f;m.tube(V(x,D+6,s*2.8f),V(x,D+8.2f,s*2.8f),.32f,.32f,bf,8,false);m.blob(V(x+.3f,D+8.5f,s*2.8f),V(.62f,.55f,.62f),bf,i,0,8,5);}
 // masts, derricks, hatches with coamings
 for(float x:{36.f,-36.f}){m.tube(V(x,D,0),V(x-1.6f,D+27,0),.45f,.16f,bf,8);m.tube(V(x-.9f,D+17,0),V(x-.9f,D+18,0),.9f,.9f,wh,8);for(int k:{-1,1})for(int s:{-1,1}){m.tube(V(x+k*.6f,D+2,s*1.2f),V(x+k*11,D+12.5f,s*3.6f),.20f,.12f,bf,6);m.tube(V(x-1.3f,D+23,0),V(x+k*11,D+12.5f,s*3.6f),.035f,.035f,bk,3,false);}
  for(int s:{-1,1})for(int k=0;k<3;k++)m.tube(V(x-1.5f,D+24,0),V(x-4+k*3,D+.6f,s*7.4f),.04f,.04f,bk,3,false);
  for(int k:{-1,1}){float hx=x+k*8;float fy=mix(-7.f,.9f,o.fill);unsigned fm=m.mat(col(0xe2a848),GRAIN);m.box(V(hx-4.2f,D+.65f,0),V(.2f,.65f,3.0f),bk);m.box(V(hx+4.2f,D+.65f,0),V(.2f,.65f,3.0f),bk);for(int s:{-1,1})m.box(V(hx,D+.65f,s*3.0f),V(4.4f,.65f,.2f),bk);
   if(o.fill>0)m.grid(10,8,hx-4,hx+4,-2.8f,2.8f,[&](float a,float b){return D+max(.04f,fy+.9f*o.fill*(1-sq((a-hx)/4))*(1-sq(b/3)));},fm);else m.box(V(hx,D+1.1f,0),V(4.1f,.15f,2.9f),tb);}}
 m.tube(V(57,D+3,0),V(59.5f,D+6,0),.10f,.05f,bf,5);m.tube(V(52,D+2.5f,5.2f),V(52,D-1.6f,7.2f),.16f,.16f,bk,5);m.box(V(52.4f,D-2.6f,7.1f),V(.9f,.25f,.2f),bk);m.box(V(52.4f,D-2.f,7.1f),V(.2f,1.0f,.2f),bk);
 m.T=Xf();}
static void tug(Mesh&m,Xf T){m.T=T;unsigned h=m.mat(blackP,HULL),r=m.mat(redB,HULL),d=m.mat(deckW,TIMBER),w=m.mat(whiteP,ENAMEL),f=m.mat(buff,ENAMEL),b=m.mat(blackP,ENAMEL),g=m.mat(col(0x10181c),ENAMEL);const int n=24;const float L=30;
 auto hb=[](float u){return 3.9f*(u>.55f?sqrt(max(.0f,1-pow((u-.55f)/.45f,2.f))):u<.2f?sqrt(1-.7f*pow((.2f-u)/.2f,2.f)):1);};auto sh=[](float u){return 4.6f+1.7f*pow(max(0.f,u-.4f)/.6f,2.f);};
 for(int s:{-1,1})for(int i=0;i<n;i++){float a=i/float(n),c=(i+1)/float(n);auto q=[&](float u,float k){return V(-L/2+L*u,k*sh(u),s*hb(u)*(.72f+.28f*k));};m.quad(q(a,0),q(c,0),q(c,.4f),q(a,.4f),r);m.quad(q(a,.4f),q(c,.4f),q(c,1.12f),q(a,1.12f),h);}
 for(int i=0;i<n;i++){float a=i/float(n),c=(i+1)/float(n);m.quad(V(-L/2+L*a,sh(a),-hb(a)),V(-L/2+L*a,sh(a),hb(a)),V(-L/2+L*c,sh(c),hb(c)),V(-L/2+L*c,sh(c),-hb(c)),d);}
 m.box(V(-1,6.0f,0),V(6,1.3f,2.2f),w);m.box(V(3.6f,8.4f,0),V(1.8f,1.2f,1.7f),w);m.box(V(3.6f,9.7f,0),V(2.2f,.12f,2.1f),d);for(int s:{-1,1})for(int i=0;i<5;i++)m.box(V(-5+i*1.9f,6.2f,s*2.22f),V(.32f,.32f,.04f),g);for(int i=0;i<3;i++)m.box(V(5.42f,8.7f,-1+i),V(.04f,.45f,.36f),g);
 m.tube(V(-1.2f,7.2f,0),V(-1.9f,13.2f,0),.85f,.82f,f,14,false);m.tube(V(-1.75f,12.0f,0),V(-1.95f,13.6f,0),.86f,.86f,b,14);m.tube(V(6.4f,5,0),V(6.0f,15,0),.14f,.07f,f,5);m.box(V(-9.5f,5.9f,0),V(.5f,.8f,.5f),b);m.T=Xf();}
static void smoke(Mesh&m,V o,V w,float t,int n,float r0,float r1,int seed,V c=V(.62f,.58f,.54f)){for(int i=0;i<n;i++){float q=frac(i/float(n)+t*.16f);V p=o+w*(q*34)+V(1.6f*sin(i*2.1f+t),q*q*5+9*q,1.6f*cos(i*1.7f+t*.8f))*(q*1.2f);float r=mix(r0,r1,sqrt(q))*(1-ss(.7f,1.f,q));if(r>.05f)m.blob(p,V(r,r*.85f,r),m.mat(c*(1.f-.1f*(i%3))),seed+i,.5f,12,8);}}
static void figure(Mesh&m,V at,float yaw,float sway,int seed,V handL,V handR,bool oar){Xf T0=m.T;unsigned sk=m.mat(mix(col(0x5a3522),col(0x7a4a30),H(seed)),SKIN),cl=m.mat(seed%3?col(0xe6dcc6):col(0xc9b48c)),tu=m.mat(seed%4==0?col(0xb5482f):col(0xeadfc8));Xf L(at,yaw,sway);
 auto g=[&](V p){return L(p);};{static const float R[13][3]={{.0f,.24f,.25f},{.10f,.27f,.27f},{.22f,.22f,.235f},{.30f,.165f,.195f},{.40f,.145f,.175f},{.52f,.15f,.185f},{.64f,.17f,.215f},{.76f,.175f,.245f},{.86f,.155f,.255f},{.925f,.12f,.215f},{.97f,.085f,.12f},{1.02f,.07f,.075f},{1.14f,.066f,.068f}};   // carved torso, one smooth profile
  const int S=16;for(int part=0;part<2;part++){unsigned st=m.p.size();int a0=part?3:0,a1=part?12:3;for(int j=a0;j<=a1;j++)for(int i=0;i<S;i++){float a=TAU*i/S,c=cos(a),z=sin(a);float rib=j>3&&j<9&&c<0?1-.10f*expf(-sq(z/.22f)):1;V l(R[j][1]*c*rib+.05f*R[j][0],R[j][0],R[j][2]*z);int j0=max(a0,j-1),j1=min(a1,j+1);V tn(c/R[j][1],-(R[j1][2]-R[j0][2])/max(.02f,R[j1][0]-R[j0][0])/R[j][2],z/R[j][2]);m.p.push_back(T0(L(l)));m.n.push_back(unit(T0.d(L.d(tn))));m.q.push_back(l);}
   for(int j=0;j<a1-a0;j++)for(int i=0;i<S;i++){unsigned a=st+j*S+i,b=st+j*S+(i+1)%S;m.tri(a,b,b+S,part?sk:cl);m.tri(a,b+S,a+S,part?sk:cl);}}}m.blob(g(V(.06f,1.26f,0)),V(.135f,.17f,.135f),sk,seed,0,10,7);m.blob(g(V(.04f,1.38f,0)),V(.165f,.095f,.17f),tu,seed,.14f,10,6);
 for(int s:{-1,1}){V sh=g(V(.04f,.90f,s*.25f)),hd=s<0?handL:handR,el=mix(sh,hd,.5f)-Y*.14f;m.tube(sh,el,.07f,.06f,sk,6);m.tube(el,hd,.06f,.045f,sk,6);m.blob(hd,V(.065f),sk,seed,0,6,4);}
 for(int s:{-1,1}){V hp=g(V(.05f,.22f,s*.14f)),kn=g(V(.48f,.34f,s*.17f));m.tube(hp,kn,.12f,.09f,cl,6);m.tube(kn,g(V(.55f,-.05f,s*.17f)),.075f,.05f,sk,6);}(void)oar;m.T=T0;}
// masula surf boat: tall flexible plank sides sewn with coir, pointed ends
static void masula(Mesh&m,Xf T,float t,int crew,int seed,float s=1){m.T=Xf(T.o);m.T.x=T.x*s;m.T.y=T.y*s;m.T.z=T.z*s;unsigned w=m.mat(col(0x7c5535),TIMBER),w2=m.mat(col(0x5f3f27),TIMBER),rp=m.mat(col(0xc9ad7a)),bm=m.mat(col(0xc7a566),TIMBER);const int n=26;const float L=5.2f;
 auto hb=[](float u,float h){float e=sqrt(max(0.f,1-pow(abs(u),2.3f)));return 1.55f*e*(.58f+.42f*pow(h,.7f));};auto y=[](float u,float h){return h*(1.75f+.75f*pow(abs(u),2.4f))+.35f*pow(abs(u),3.f)*(1-h);};
 for(int s2:{-1,1})for(int pass=0;pass<2;pass++)for(int k=0;k<5;k++)for(int i=0;i<n;i++){float a=-1+2*i/float(n),b=-1+2*(i+1)/float(n),h0=k/5.f,h1=(k+1)/5.f;auto q=[&](float u,float h){return V(u*L*(1+.05f*h),y(u,h),s2*max(.02f,hb(u,h)-(pass?.07f:0)+(k%2?.012f:0)));};m.quad(q(a,h0),q(b,h0),q(b,h1-.012f),q(a,h1-.012f),pass?w2:k%2?w2:w);}
 for(int s2:{-1,1})for(int i=0;i<n;i++){float a=-1+2*i/float(n),b=-1+2*(i+1)/float(n);m.tube(V(a*L*1.05f,y(a,1),s2*max(.02f,hb(a,1))),V(b*L*1.05f,y(b,1),s2*max(.02f,hb(b,1))),.065f,.065f,w,6,false);for(int k=1;k<5;k++)if(i%1==0){float u=(a+b)/2,h=k/5.f;m.box(V(u*L*(1+.05f*h),y(u,h),s2*(hb(u,h)+.015f)),V(.025f,.085f,.02f),rp);}}
 for(int e:{-1,1})for(int i=0;i<5;i++){float a=i/5.f,b=(i+1)/5.f;m.tube(V(e*L*(1+.05f*a),y(e,a),0),V(e*L*(1+.05f*b),y(e,b)+(i==4?.22f:0),0),.15f,.14f,w2,8);m.tube(V(e*L*(.93f+.05f*a),y(e*.93f,a),0),V(e*L*(.93f+.05f*b),y(e*.93f,b),0),.17f,.17f,w2,8);}
 m.quad(V(-L*.93f,.46f,-1.05f),V(-L*.93f,.46f,1.05f),V(L*.93f,.46f,1.05f),V(L*.93f,.46f,-1.05f),w2);
 for(int k=0;k<crew;k++){float x=-1.6f+k*1.55f;m.box(V(x-.02f,.98f,0),V(.13f,.045f,hb(x/L,.55f)),w);}
 for(int k=0;k<crew;k++)for(int s2:{-1,1}){float x=-1.6f+k*1.55f,ph=t*2.5f+.12f*k+(s2>0?.1f:0);float sw=.5f+.5f*sin(ph),lift=max(0.f,cos(ph));V piv(x+.55f,1.95f,s2*(hb((x+.5f)/L,1)+.02f));float an=mix(-.55f,.55f,sw);V in(-sin(an)*1.25f*-1,.10f-lift*.22f,-s2*1.15f),out(sin(an)*3.1f*-1,-1.55f+lift*1.1f,s2*2.9f);
   V h1=piv+in,h2=piv+in*.72f;V e=piv+out;m.tube(h1,e,.045f,.04f,bm,6);V dr=unit(e-h1);m.tube(e-dr*.1f,e+dr*.75f,.16f,.19f,bm,5);figure(m,V(x,1.0f,s2*.62f),0,mix(.28f,-.22f,sw),seed+k*2+(s2>0),s2>0?h2:h1,s2>0?h1:h2,true);}
 m.T=Xf();}
static void house(Mesh&m,V p,float w,float h,float d,float yaw,int seed){m.T=Xf(p,yaw);V wc[4]={col(0xd6cbb4),col(0xcdb98f),col(0xc4a37a),col(0xbdb29f)},rc[3]={col(0xa9502f),col(0x8f4630),col(0xb86a42)};unsigned a=m.mat(wc[seed%4]),r=m.mat(rc[seed%3],TILE),k=m.mat(col(0x2b211b)),t=m.mat(col(0x6b4b32),TIMBER);m.box(V(0,h/2-.6f,0),V(w/2,h/2+.6f,d/2),a);m.prism(V(0,h,0),V(w/2,0,d/2),w*.34f,.7f,r);
 for(int s:{-1,1}){unsigned i=m.v(V(-w/2,h,s*d/2)),j=m.v(V(w/2,h,s*d/2)),l=m.v(V(0,h+w*.34f,s*d/2));m.tri(i,j,l,a);}
 int nw=max(2,int(w/2.6f));for(int i=0;i<nw;i++){float x=-w/2+(i+.5f)*w/nw;m.box(V(x,h*.45f+(i==nw/2?-.4f:0),d/2+.03f),V(.42f,i==nw/2?1.0f:.55f,.05f),k);}int nd=max(2,int(d/3));for(int i=0;i<nd;i++)for(int s:{-1,1})m.box(V(s*(w/2+.03f),h*.5f,-d/2+(i+.5f)*d/nd),V(.05f,.5f,.4f),k);
 if(seed%2==0){m.quad(V(-w/2-.2f,h*.72f,d/2),V(w/2+.2f,h*.72f,d/2),V(w/2+.2f,h*.58f,d/2+1.7f),V(-w/2-.2f,h*.58f,d/2+1.7f),r);for(int i=0;i<4;i++){float x=-w/2+i*w/3;m.tube(V(x,-.3f,d/2+1.55f),V(x,h*.58f,d/2+1.55f),.07f,.07f,t,5,false);}}m.T=Xf();}
static void tree(Mesh&m,V p,float s,int seed){unsigned tr=m.mat(col(0x57402b),TIMBER);V g[4]={col(0x46602c),col(0x5c7433),col(0x374f2a),col(0x71803c)};m.tube(p-Y*.5f,p+Y*(3.2f*s),.28f*s,.18f*s,tr,5,false);for(int k=0;k<4;k++){float a=k*2.4f+seed,r=k?1.3f*s:0;m.blob(p+V(cos(a)*r,(3.9f+.7f*H(seed*5+k))*s,sin(a)*r),V(1.9f*s,1.45f*s,1.9f*s)*(k?.8f:1.1f),m.mat(g[(seed+k)%4],FOLIAGE),seed*7+k,.45f,9,6);}}
static void palm(Mesh&m,V p,float s,int seed){unsigned tr=m.mat(col(0x7a6248),TIMBER),lf=m.mat(col(0x5f7a35),FOLIAGE);V l=V(sin(seed*2.f),0,cos(seed*3.f))*1.6f*s,top=p+V(l.x,9*s,l.z);for(int i=0;i<5;i++){float a=i/5.f,b=(i+1)/5.f;m.tube(p+l*(a*a)+Y*(9*s*a),p+l*(b*b)+Y*(9*s*b),(.26f-.1f*a)*s,(.26f-.1f*b)*s,tr,6,false);}
 for(int k=0;k<9;k++){float a=k*TAU/9+seed;V d(cos(a),0,sin(a)),w=cross(d,Y);for(int i=0;i<4;i++){float u=i/4.f,v=(i+1)/4.f;auto q=[&](float u){return top+d*(3.6f*u*s)+Y*((1.2f*u-2.9f*u*u)*s);};float wu=.5f*sin(PI*min(1.f,u+.12f))*s,wv=.5f*sin(PI*min(1.f,v+.12f))*s;if(i==3)wv=.03f;m.quad(q(u)-w*wu,q(u)+w*wu,q(v)+w*wv,q(v)-w*wv,lf);}}}
static void town(Mesh&m,bool near){
 for(int i=0;i<230;i++){int c=i%23,r=i/23;float x=190+c*17.5f+9*(H(i)-.5f)+(r%2)*7,z=-22-r*15.5f+6*(H(i+400)-.5f);if(z<-168)continue;float y=ground(x,z);if(y<2.2f||y>12)continue;if(H(i+900)<.08f)continue;house(m,V(x,y,z),mix(7.f,11.f,H(i+30)),mix(3.6f,6.4f,H(i+60)),mix(7.f,11.f,H(i+90)),(H(i+120)-.5f)*.35f,i);}
 for(int i=0;i<130;i++){float x=mix(175.f,600.f,H(i+1500)),z=mix(-165.f,-12.f,H(i+1600));float y=ground(x,z);if(y<2.4f||y>30)continue;if(i%3==0)palm(m,V(x,y-.3f,z),mix(.8f,1.2f,H(i+1700)),i);else tree(m,V(x,y-.3f,z),mix(.8f,1.3f,H(i+1700)),i);}
 // Ross Hill: the small church/house on its top
 float ty=ground(112,-84);house(m,V(112,ty-.3f,-84),8,5,13,0,1);m.T=Xf(V(112,ty,-76.5f));{unsigned a=m.mat(col(0xeadfc6));m.box(V(0,5,0),V(1.7f,5.5f,1.7f),a);m.prism(V(0,10.5f,0),V(1.7f,0,1.7f),2.6f,.1f,m.mat(col(0x8f4630),TILE));}m.T=Xf();
 // stone jetty, two hand cranes, godowns
 unsigned st=m.mat(col(0xa39a86),ROCK),wd=m.mat(col(0x5b432d),TIMBER);float jx=262;for(int k=0;k<16;k++)for(int s=0;s<3;s++)m.blob(V(jx-5+s*5,-1.f+.3f*H(k+s*9),-8+k*4.6f),V(3.4f,3.9f,3.2f),st,k*3+s,.18f,8,6);m.box(V(jx,2.8f,27),V(6.2f,.35f,37),m.mat(col(0xb9ad94)));
 for(float z:{58.f,40.f}){m.box(V(jx,3.9f,z),V(1.1f,.8f,1.1f),wd);m.tube(V(jx,4,z),V(jx,8.5f,z),.28f,.2f,wd,6);m.tube(V(jx,4.8f,z),V(jx+(z>50?5.5f:-5.5f),10.4f,z+2),.2f,.14f,wd,6);m.tube(V(jx+(z>50?5.5f:-5.5f),10.4f,z+2),V(jx+(z>50?5.5f:-5.5f),5,z+2),.04f,.04f,wd,3,false);m.tube(V(jx,8.5f,z),V(jx+(z>50?5.5f:-5.5f),10.4f,z+2),.05f,.05f,wd,3,false);}
 (void)near;}
static void hillTrees(Mesh&m){int k=0;for(int i=0;i<2600&&k<620;i++){float x=mix(-760.f,-190.f,H(i+3000)),z=mix(-420.f,190.f,H(i+7000));float y=ground(x,z);if(hillH(x,z)-13<y-3||y<11)continue;float s=length(V(ground(x+4,z)-y,ground(x,z+4)-y,0))/4;if(s>.85f&&H(i)<.85f)continue;if(noise(x*.012f+3,z*.012f)<-.15f)continue;tree(m,V(x,y-1,z),mix(1.5f,2.7f,H(i+9000)),i);k++;}
 for(int i=0;i<90;i++){float a=H(i+5000)*TAU,r=50*sqrt(H(i+5200));float x=112+cos(a)*r,z=-88+sin(a)*r;if(r<14)continue;tree(m,V(x,ground(x,z)-.5f,z),1.1f+.5f*H(i),i);}}
static void cliffRocks(Mesh&m){unsigned a=m.mat(col(0x6f5a4c),ROCK),b=m.mat(col(0x5f564d),ROCK),c=m.mat(col(0x7d6350),ROCK);int k=0;for(int i=0;i<60000&&k<950;i++){float x=mix(-760.f,-150.f,H(i+200)),z=mix(-90.f,200.f,H(i+60200));if(hillH(x,z)<1)continue;float y=ground(x,z);if(y>3.5f||y<-5.f)continue;float r=mix(1.8f,5.2f,sq(H(i+400)));m.blob(V(x,y+r*.15f,z),V(r,r*.75f,r*.9f),i%3==0?a:i%3==1?b:c,i,.5f,9,6);k++;}}
static void reeds(Mesh&m){unsigned g[3]={m.mat(col(0x7e8440),FOLIAGE),m.mat(col(0x616d32),FOLIAGE),m.mat(col(0x97924e),FOLIAGE)};for(int i=0;i<1500;i++){float x=mix(-230.f,400.f,H(i+11000)),z=mix(-620.f,-190.f,H(i+12000));float y=ground(x,z);if(y<-.3f||y>2)continue;float s=mix(1.2f,2.6f,H(i));m.blob(V(x,y+.6f*s,z),V(1.5f*s,.95f*s,1.2f*s),g[i%3],i,.6f,7,4);}}
// ---------- water
struct Em{V p;float r,k;};static vector<Em> ems;static V gCam(1e5f,0,1e5f);
static float leeM(float x,float z){V d(x-BW.x,0,z-BW.z);float c=cos(BWY),s=sin(BWY);float u=d.x*c-d.z*s,w=d.x*s+d.z*c;float a=ss(150.f,95.f,abs(u-(-w)*.12f))*ss(4.f,-18.f,w)*ss(-230.f,-120.f,w);return a;}
static float calmF(float x,float z){float k=1-.86f*G.lee*leeM(x,z);k*=mix(.06f,1.f,ss(-60.f,40.f,z-shore(x)*.5f));return k;}
static float waveAt(float x,float z,float t){float s=0;static const float W[6][5]={{.22f,-.97f,58,1.05f,0},{.45f,-.89f,34,.50f,1.7f},{-.15f,-.98f,21,.30f,4.1f},{.75f,-.66f,13.5f,.17f,2.2f},{-.5f,-.86f,8.7f,.09f,5.f},{.1f,-.99f,5.6f,.05f,.6f}};
 for(auto&w:W){float k=TAU/w[2],om=sqrt(9.8f*k)*.62f;float ph=k*(x*w[0]+z*w[1])-om*t+w[4]+.5f*sin(x*.013f+w[4]);float c=.5f+.5f*cos(ph);s+=w[3]*(1.9f*pow(c,1.6f)-.85f);}
 float y=s*G.amp*calmF(x,z);if(G.bigZ>-9998){float q=(z-G.bigZ)/11.f;y+=G.big*(expf(-q*q)-.42f*expf(-sq(q-1.9f))-.30f*expf(-sq(q+1.9f)));}if(G.surf>0){float d=z-shore(x);float q=frac((d+t*9.5f+10*sin(x*.02f)+6*noise(x*.03f,3))/74);float env=ss(8.f,40.f,d)*ss(225.f,140.f,d);float cr=q<.80f?pow(q/.80f,5.f):pow(1-(q-.80f)/.20f,1.6f);y+=G.surf*4.3f*env*(cr-.18f);}return y;}
static float foamF(float x,float z){float t=G.t,f=0;float d=z-shore(x);float h=waveAt(x,z,t);float n=noise3(x*.32f,z*.32f,t*.5f)+.6f*noise3(x*.9f,z*.9f,t*.9f);
 f+=ss(1.15f,2.1f,h/max(.3f,G.amp)+.35f*n)*.75f*(G.surf>0?.6f:1);if(G.surf>0){float q=frac((d+t*9.5f+10*sin(x*.02f)+6*noise(x*.03f,3))/74);float env=ss(8.f,45.f,d)*ss(215.f,130.f,d);f+=.62f*G.surf*env*(ss(.70f,.80f,q)*ss(1.f,.82f,q)*1.2f+.8f*ss(.80f,.95f,q)*ss(-.2f,.5f,n))*ss(-.8f,.1f,n);}
 if(d<26&&d>-12&&x>70){float w=frac(d/26-t*.05f+.12f*noise(x*.05f,t*.2f));f+=ss(.72f,.95f,w)*ss(-.6f,.3f,n)*ss(26.f,12.f,d);}
 if(hillH(x,z)>-40||x<-180){float e=2.5f;float g=ground(x+e,z)+ground(x-e,z)+ground(x,z+e)+ground(x,z-e);f+=ss(-9.f,1.f,g*.5f+3.5f*n+1.5f*sin(t*1.3f+x*.05f))*.8f*ss(-60.f,20.f,z)*ss(-165.f,-215.f,x)*ss(.5f,6.f,hillH(x,z)+6);}
 float cd=length(V(x-gCam.x,0,z-gCam.z));f*=ss(14.f,40.f,cd);
 for(auto&e:ems){float q=length(V(x-e.p.x,0,z-e.p.z))/e.r;if(q<1)f+=e.k*(1-q)*ss(-.75f,.35f,n+.3f*(1-q));}
 return sat(f)*(.35f+.65f*calmF(x,z));}
static void alongShip(V c,float yaw,float L,float r,float k){for(int i=-5;i<=5;i++){float u=i/5.f;ems.push_back({c+V(cos(yaw),0,-sin(yaw))*(u*L*.5f),r,k});}}
static void waterMesh(Renderer&R,float x0,float x1,float z0,float z1,int nx,int nz){Mesh&w=R.water;w.begin();w.mat(V(.1f));float t=G.t;float hx=(x1-x0)/nx,hz=(z1-z0)/nz;vector<float> h((nx+3)*(nz+3));std::atomic<int> row{0};auto f=[&]{for(int j;(j=row++)<nz+3;)for(int i=0;i<nx+3;i++)h[j*(nx+3)+i]=waveAt(x0+(i-1)*hx,z0+(j-1)*hz,t);};std::thread th(f);f();th.join();auto at=[&](int i,int j){return h[(j+1)*(nx+3)+i+1];};
 w.p.resize((nx+1)*(nz+1));w.n.resize(w.p.size());w.q.resize(w.p.size());for(int j=0;j<=nz;j++)for(int i=0;i<=nx;i++){int k=j*(nx+1)+i;w.p[k]=V(x0+i*hx,at(i,j),z0+j*hz);w.n[k]=unit(V(at(i-1,j)-at(i+1,j),2*hx,(at(i,j-1)-at(i,j+1))*hx/hz));w.q[k]=w.p[k];}
 w.t.reserve(nx*nz*2+2);for(int j=0;j<nz;j++)for(int i=0;i<nx;i++){unsigned a=j*(nx+1)+i;w.t.push_back({a,a+1,a+nx+2,0});w.t.push_back({a,a+nx+2,a+nx+1,0});}
 if(G.block){unsigned s=w.p.size();for(int i=0;i<=nx;i++){V p=w.p[nz*(nx+1)+i];w.p.push_back(p);w.p.push_back(V(p.x,ground(p.x,p.z)-.05f,p.z));for(int k=0;k<2;k++){w.n.push_back(Z);w.q.push_back(p);}}for(int i=0;i<nx;i++){unsigned a=s+2*i;w.t.push_back({a,a+1,a+3,0});w.t.push_back({a,a+3,a+2,0});}}}   // clear front face of the resin block
// ---------- sand: every grain is a small amber bead (enlarged so it can be seen)
static void bead(Mesh&m,V p,float r,unsigned mt,int s){const float g=.8506508f,h=.5257311f;static const V o[12]={V(-h,g,0),V(h,g,0),V(-h,-g,0),V(h,-g,0),V(0,-h,g),V(0,h,g),V(0,-h,-g),V(0,h,-g),V(g,0,-h),V(g,0,h),V(-g,0,-h),V(-g,0,h)};static const int f[20][3]={{0,11,5},{0,5,1},{0,1,7},{0,7,10},{0,10,11},{1,5,9},{5,11,4},{11,10,2},{10,7,6},{7,1,8},{3,9,4},{3,4,2},{3,2,6},{3,6,8},{3,8,9},{4,9,5},{2,4,11},{6,2,10},{8,6,7},{9,8,1}};unsigned a=m.p.size();V q(s*.37f,s*.11f,s*.23f);float an=H(s)*6;float c=cos(an)*r,n=sin(an)*r;for(auto&v:o){m.p.push_back(p+V(v.x*c+v.z*n,v.y*r,-v.x*n+v.z*c));m.n.push_back(v);m.q.push_back(q);}for(auto&k:f)m.tri(a+k[0],a+k[1],a+k[2],mt);}
static unsigned amberM(Mesh&m,int i){return m.mat(i%5==0?col(0xffc65a):i%3?col(0xffb224):col(0xe8920f),GRAIN);}
#include "shots.hpp"
