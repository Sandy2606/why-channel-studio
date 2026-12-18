// WHY? "Why did Vizag sink two ships to save its harbour?" · one miniature Vizag for the whole film (RECONSTRUCTION)
// x = along the coast, +x north (right of frame); +z = out to sea; y = up; metres, depths exaggerated about 1.4x so they read.
// Layout: 1843 plan, Admiralty chart 1885-1952, present map. Breakwater/trap position from the ICCE paper's description; exact angle approximate.
// Usage: vizag SHOT W H SPP FIRST COUNT FPS [k=v ...] > rgb24
#include "diorama.hpp"
#include <map>
#include <utility>
#include <string>
static std::map<std::string,float> P;static float A(const char*k,float d){auto i=P.find(k);return i==P.end()?d:i->second;}
static float ez(float a,float b,float t){t=sat((t-a)/(b-a));return t*t*t*(t*(6*t-15)+10);}
struct State{bool built=true;bool trap=false;float trapFill=0,chanFill=0;bool block=false;float zf=900;float lee=0,surf=0,amp=1;float t=0;float flow=0,deep=0;bool sat=false;float pit=1,erode=0,stir=0,sea=0;float bigZ=-9999,big=0,bx=0,bz=-9999,by=0,bh=0;};
static State G;
const V BW(-175,0,205);const float BWY=-.06f;   // breakwater centre and yaw
const V TR(-112,0,92);                        // sand trap centre
// ---------- the real land: measured heights and the 1930s coastline (geo/prep_geo.py). 1 model metre = 2 real metres on the ground, heights x 0.83
struct Geo{int nx=0,nz=0;float X0,Z0,C;vector<short> h,s;int sw=0,sh=0;double g[6];vector<unsigned char> sat;
 void load(const char*f){FILE*q=fopen(f,"rb");if(!q){fprintf(stderr,"no geo\n");exit(2);}int n[2];float v[3];fread(n,4,2,q);fread(v,4,3,q);nx=n[0];nz=n[1];X0=v[0];Z0=v[1];C=v[2];h.resize(nx*nz);s.resize(nx*nz);fread(h.data(),2,h.size(),q);fread(s.data(),2,s.size(),q);fclose(q);}
 void loadSat(const char*f){FILE*q=fopen(f,"rb");if(!q)return;int n[2];fread(n,4,2,q);fread(g,8,6,q);sw=n[0];sh=n[1];sat.resize(size_t(sw)*sh*3);fread(sat.data(),1,sat.size(),q);fclose(q);}
 float bi(const vector<short>&a,float x,float z,float k)const{float u=std::clamp((x-X0)/C,0.f,nx-1.01f),v=std::clamp((z-Z0)/C,0.f,nz-1.01f);int i=int(u),j=int(v);u-=i;v-=j;const short*p=&a[size_t(j)*nx+i];return ((p[0]*(1-u)+p[1]*u)*(1-v)+(p[nx]*(1-u)+p[nx+1]*u)*v)*k;}
 V satC(float x,float z)const{double E=g[3]+z/g[5],N=g[4]+(x+8)/g[5];float u=std::clamp(float((E-g[0])/g[2]-.5),0.f,sw-1.01f),v=std::clamp(float((g[1]-N)/g[2]-.5),0.f,sh-1.01f);int i=int(u),j=int(v);u-=i;v-=j;auto P=[&](int a,int b){const unsigned char*p=&sat[(size_t(b)*sw+a)*3];return V(p[0],p[1],p[2])/255.f;};V c=mix(mix(P(i,j),P(i+1,j),u),mix(P(i,j+1),P(i+1,j+1),u),v);return V(pow(c.x,2.2f),pow(c.y,2.2f),pow(c.z,2.2f));}
};
static Geo geo;
static float coastS(float x,float z){return geo.bi(geo.s,x,z,1/8.f);}          // distance to the shoreline, + = sea
static float demR(float x,float z){return geo.bi(geo.h,x,z,1/32.f)*1.38f;}   // heights end up 0.83 of real, so about 1.65x steeper than nature
static float demH(float x,float z){float h=demR(x,z),s=coastS(x,z);if(s<0&&s>-95&&x<-60){   // the survey's 30 m posts round off the sea cliffs: carry the height out to the edge
  float e=8,gx_=coastS(x+e,z)-coastS(x-e,z),gz_=coastS(x,z+e)-coastS(x,z-e),l=max(.5f,sqrt(gx_*gx_+gz_*gz_));float hi=demR(x-gx_/l*52,z-gz_/l*52);h=max(h,hi*.86f*ss(-3.f,-30.f,s));}return h;}
static float hillH(float x,float z){return demH(x,z);}
static float shoreZ(float x){float a=-400,b=2600;for(float z=b;z>a;z-=6)if(coastS(x,z)<0)return z+3;return a;}
static float creekX(float z){return 46*sin((z+70)*.0085f)*ss(-90.f,-260.f,z)+90*ss(-520.f,-900.f,z)-8;}
const V BAS(48,0,-690);   // turning basin, west of Ross Hill
static float ground(float x,float z){
 float s=coastS(x,z),y;if(G.sat){float h=demH(x,z);return s>0?0:max(.4f,h*ss(5.f,14.f,h));}
 if(s>0)y=-min(13.5f,.085f*s*(1-.36f*ss(40.f,200.f,s)))-.12f*sin(x*.10f+z*.35f+3*noise(x*.02f,z*.02f))*ss(8.f,40.f,s)-G.sea*(22*ss(140.f,700.f,s)+8*ss(20.f,160.f,s));else y=min(4.6f,-s*.22f);
 y+=.35f*fbm(x*.03f,z*.03f,3)*ss(0.f,-20.f,s);
 float sw=ss(-200.f,-260.f,s)*ss(-470.f,-560.f,z)*(1-ss(700.f,1100.f,x+160*noise(z*.004f,3)))*ss(-2100.f,-1500.f,z+200*noise(x*.004f,8));   // tidal swamp ("salt waste" on the chart) behind the town
 if(!G.built){y=mix(y,-.10f+1.6f*fbm(x*.013f+3,z*.017f,4),sw);float w=mix(9.f,26.f,ss(-500.f,0.f,z)),d=abs(x-creekX(z));if(s<26&&z>-1500&&x<300)y=min(y,mix(-1.3f,4.f,ss(w,w+16,d)));
  if(s>0&&abs(x)<420)y=max(y,-.8f-.0014f*(sq(x*.75f)+sq(s*1.5f)));}   // sand bar at the mouth
 else{y=mix(y,4.4f,sw);float fl=-18.f-G.deep;if(G.chanFill>0){float u=(x+8)/46;fl+=G.chanFill*(10.f+G.deep)*expf(-sq((u+.75f)*1.15f))*(.75f+.25f*noise(x*.03f,z*.045f))+G.chanFill*2.2f;}
  float c=abs(x+8);if(z>-600)y=min(y,max(fl,fl+(c-34)*.62f));float b=sqrt(sq(x-BAS.x)+sq(z-BAS.z));y=min(y,max(-13.f,-13+(b-122)*1.5f));
  if(x>0&&x<760){float ac=-690-60*ss(100.f,500.f,x);y=min(y,max(-12.f,-12+(abs(z-ac)-46)*1.5f));}}
 if(G.trap&&G.pit>0){float u=sqrt(sq((x-TR.x)/50)+sq((z-TR.z)/38));float fl=mix(mix(y,-29.f,G.pit),-17.f,G.trapFill)+1.1f*noise(x*.09f,z*.09f);y=min(y,max(fl,fl+(u-.62f)*34));}
 if(G.erode>0&&x>150){float e=G.erode*(38+12*noise(x*.006f,2))*ss(150.f,420.f,x)*ss(2600.f,2100.f,x);float s2=s+e;if(s>-e*1.5f&&s<=0)y=min(y,max(-.5f,-s2*.22f));}
 {float hh=demH(x,z);hh*=mix(1.f,ss(46.f+9*noise(z*.03f,4),150.f+26*noise(z*.018f,9),abs(x+8)),ss(-900.f,-620.f,z));float steep=ss(12.f,60.f,hh);hh+=steep*(9*fbm(x*.021f,z*.021f,4)+3.5f*fbm(x*.07f,z*.07f,3));float h=hh-3-34*(1-ss(0.f,9.f,hh)),k=sat(.5f+.5f*(h-y)/5.f);y=mix(y,h,k)+5.f*k*(1-k);}
 return y;}
static V terrainC(V p,V n,V){
 if(G.sat){V c=geo.satC(p.x,p.z);float s=coastS(p.x,p.z);V g=c*2.1f;float l=dot(g,V(.3f,.59f,.11f));g=mix(V(l),g,1.18f);if(s>-2)g=mix(g,g*V(1.0f,1.15f,1.25f)+V(.006f,.016f,.024f),ss(-2.f,8.f,s));return g;}
 float y=p.y;if(G.block&&n.y<.35f&&(p.z>G.zf-.8f||abs(p.x)>549)){float d=ground(p.x,p.z-1.5f)-y;d+=1.2f*noise(p.x*.03f,y*.1f);   // section through the sea bed
   V c=d<3.2f?col(0xd6b27c):d<9?col(0xa98d62):d<17?col(0x7b6a55):d<27?col(0x8c5a3c):col(0x5d4a44);float st=fbm(p.x*.02f,y*1.1f,3);c=c*(1+.22f*st);return c;}
 float k=fbm(p.x*.02f,p.z*.02f,4),st=1-n.y;V sand=col(0xcdb084),c;
 if(y<.9f){c=mix(sand,col(0x9c8660),ss(0.f,-16.f,y));c=c*(1+.16f*k+.07f*sin((p.x*.22f+p.z*.55f)+4*noise(p.x*.03f,p.z*.03f)));if(y<.3f&&y>-1.2f)c=c*.82f;
  if(G.flow>0&&y<-1){float w=ss(.1f,.65f,noise(p.x*.035f-G.t*1.1f,p.z*.11f+2*noise(p.x*.01f,p.z*.02f)));float lane=ss(172.f,138.f,p.z)*ss(20.f,60.f,p.z)*ss(40.f,-40.f,p.x);c=mix(c,col(0xd09c4c),G.flow*w*lane*.34f);}
  if(p.z<-480&&!G.built)c=mix(c,col(0x6c6a3c),.75f);}
 else{V g=mix(col(0x5c6a36),col(0x83804a),.5f+.6f*k);V rock=mix(col(0x74523f),col(0x5d5044),.5f+.7f*noise3(p*.05f));float dh=demH(p.x,p.z);bool hill=dh>11&&y>3.5f;float far_=ss(500.f,2200.f,length(V(p.x+200,0,p.z)));
  if(hill){c=mix(g*.85f,rock*(1+.2f*noise3(p*V(.02f,.25f,.02f))),ss(.17f,.40f,st+.10f*k));c=mix(c,rock*.8f,ss(9.f,2.f,y));}
  else if(p.x>60&&coastS(p.x,p.z)>-200)c=mix(sand*.93f,g,ss(.05f,.5f,k+.3f*noise(p.x*.06f,p.z*.06f))*ss(1.5f,4.f,y)*.75f);
  else c=G.built?mix(g,sand*.85f,.35f+.4f*k):mix(g,col(0x646c38),.65f);c=mix(c,mix(mix(g,col(0x7c8c84),.72f),col(0xb9b7a0),.30f),.62f*far_);if(coastS(p.x,p.z)>-26&&!hill)c=mix(c,sand,ss(-26.f,-12.f,coastS(p.x,p.z)));}
 return c;}
// ---------- builders
struct Em{V p;float r,k;};static vector<Em> ems;
static const V blackP=col(0x17191c),whiteP=col(0xe9e2d2),redB=col(0x8e3a2a),buff=col(0xc9a163),deckW=col(0xa98257),steelG=col(0x6f7a80),brassC=col(0xb98d3e);
struct ShipO{bool scorch=false;float fill=0;bool boats=true;int seed=1;V hull=blackP;bool bands=true;bool strip=false;};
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
 m.box(V(-2,D+1.5f,0),V(21,1.5f,6.6f),wh);m.box(V(-2,D+3.1f,0),V(22.5f,.14f,8.0f),dk);if(!o.strip){m.box(V(-1,D+4.5f,0),V(18,1.35f,5.2f),wh);m.box(V(-1,D+5.95f,0),V(20,.13f,7.4f),dk);m.box(V(13,D+7.2f,0),V(3.4f,1.2f,4.2f),wh);m.box(V(13,D+8.5f,0),V(3.9f,.12f,7.6f),dk);m.box(V(14.5f,D+9.3f,0),V(.12f,.7f,6.2f),wh);}
 for(int d=0;d<(o.strip?1:2);d++)for(int i=0;i<15;i++)for(int s:{-1,1}){float x=-20+i*2.55f;m.box(V(x,D+1.65f+d*3,s*((d?5.2f:6.6f)+.02f)),V(.45f,.5f,.05f),gl);}
 if(!o.strip)for(int i=0;i<7;i++)m.box(V(16.45f,D+7.4f,-3.3f+i*1.1f),V(.06f,.45f,.40f),gl);
 for(int s:{-1,1}){for(int i=0;i<18;i++){float x=-23.5f+i*2.6f;m.tube(V(x,D+.2f,s*7.85f),V(x,D+3.0f,s*7.85f),.09f,.09f,wh,5,false);if(x<19&&!o.strip)m.tube(V(x,D+3.2f,s*7.25f),V(x,D+5.9f,s*7.25f),.08f,.08f,wh,5,false);}
  for(float y:{3.75f,4.2f})m.tube(V(-24,D+y,s*7.85f),V(20,D+y,s*7.85f),.05f,.05f,wh,4,false);if(!o.strip)for(float y:{6.6f,7.05f})m.tube(V(-20,D+y,s*7.25f),V(9,D+y,s*7.25f),.05f,.05f,wh,4,false);
  if(o.boats&&!o.strip)for(int i=0;i<3;i++){float x=-15+i*8.5f;m.blob(V(x,D+7.5f,s*6.8f),V(3.4f,.85f,1.05f),wh,i,0,12,6);for(float q:{-2.4f,2.4f})m.tube(V(x+q,D+6,s*5.9f),V(x+q,D+9.0f,s*7.0f),.10f,.08f,bk,5,false);}}
 // funnel: black with two white bands (British India line)
 if(!o.strip){V f0(1,D+6,0),f1(-.9f,D+19,0);auto at=[&](float k){return mix(f0,f1,k);};m.tube(at(0),at(.60f),1.75f,1.72f,bk,20,false);m.tube(at(.60f),at(.68f),1.74f,1.74f,wh,20,false);m.tube(at(.68f),at(.74f),1.72f,1.72f,bk,20,false);m.tube(at(.74f),at(.82f),1.74f,1.74f,wh,20,false);m.tube(at(.82f),at(1),1.72f,1.72f,bk,20,true);}
 if(!o.strip)for(int i=0;i<4;i++)for(int s:{-1,1}){float x=-12+i*5.5f;m.tube(V(x,D+6,s*2.8f),V(x,D+8.2f,s*2.8f),.32f,.32f,bf,8,false);m.blob(V(x+.3f,D+8.5f,s*2.8f),V(.62f,.55f,.62f),bf,i,0,8,5);}
 // masts, derricks, hatches with coamings
 for(float x:{36.f,-36.f}){if(o.strip)m.tube(V(x,D,0),V(x-.5f,D+6.5f,0),.45f,.38f,bf,8);else{m.tube(V(x,D,0),V(x-1.6f,D+27,0),.45f,.16f,bf,8);m.tube(V(x-.9f,D+17,0),V(x-.9f,D+18,0),.9f,.9f,wh,8);for(int k:{-1,1})for(int s:{-1,1}){m.tube(V(x+k*.6f,D+2,s*1.2f),V(x+k*11,D+12.5f,s*3.6f),.20f,.12f,bf,6);m.tube(V(x-1.3f,D+23,0),V(x+k*11,D+12.5f,s*3.6f),.035f,.035f,bk,3,false);}
  for(int s:{-1,1})for(int k=0;k<3;k++)m.tube(V(x-1.5f,D+24,0),V(x-4+k*3,D+.6f,s*7.4f),.04f,.04f,bk,3,false);}
  for(int k:{-1,1}){float hx=x+k*8;float fy=mix(-7.f,.9f,o.fill);unsigned fm=m.mat(col(0xc9a264),GRAIN);m.box(V(hx-4.2f,D+.65f,0),V(.2f,.65f,3.0f),bk);m.box(V(hx+4.2f,D+.65f,0),V(.2f,.65f,3.0f),bk);for(int s:{-1,1})m.box(V(hx,D+.65f,s*3.0f),V(4.4f,.65f,.2f),bk);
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
static void figure(Mesh&m,V at,float yaw,float sway,int seed,V handL,V handR,bool oar){Xf T0=m.T;const float K=mix(.74f,.84f,H(seed*3+1)),B=mix(.90f,1.10f,H(seed*3+2));V sk0[4]={col(0x4f2f1f),col(0x64402a),col(0x75492f),col(0x5a3624)};unsigned sk=m.mat(sk0[(seed*7)%4],SKIN),hr=m.mat(col(0x191412),SKIN);V cc[4]={col(0xe4dac4),col(0xcabfa6),col(0xb9a88a),col(0xd8c7a4)},tc[5]={col(0xe6dcc8),col(0xa8452c),col(0xc9b48c),col(0x8f3f34),col(0xd7cdb6)};unsigned cl=m.mat(cc[(seed*5)%4]),tu=m.mat(tc[(seed*3)%5]),vs=m.mat(seed%2?col(0xcfc3a8):col(0x8a7c62));bool vest=false;int head=seed%4;
 Xf L(at,yaw,sway);auto g=[&](V p){return L(V(p.x*K,p.y*K,p.z*K*B));};
 {static const float R[12][3]={{-.04f,.17f,.21f},{.06f,.19f,.225f},{.16f,.155f,.20f},{.27f,.125f,.165f},{.38f,.12f,.16f},{.50f,.13f,.18f},{.62f,.14f,.205f},{.72f,.135f,.215f},{.79f,.11f,.195f},{.84f,.08f,.13f},{.88f,.062f,.07f},{.98f,.056f,.058f}};   // loincloth, waist, rib cage, shoulders, neck
  const int S=18;for(int part=0;part<3;part++){unsigned st=m.p.size();int a0=part==0?0:part==1?2:(vest?3:8),a1=part==0?2:part==1?11:8;if(part==2&&!vest)continue;float ex=part==2?.014f:part==0?.012f:0;unsigned mt=part==0?cl:part==1?sk:vs;for(int j=a0;j<=a1;j++)for(int i=0;i<S;i++){float a=TAU*i/S,c=cos(a),z=sin(a);float sp=j>2&&j<10&&c<0?1-.16f*expf(-sq(z/.20f)):1;float bl=j>4&&j<9&&c<0?1+.07f*expf(-sq((abs(z)-.55f)/.22f)):1;V l((R[j][1]+ex)*c*sp*bl+.05f*R[j][0]+.03f*sq(R[j][0]),R[j][0],(R[j][2]+ex)*z);int j0=max(a0,j-1),j1=min(a1,j+1);V tn(c/R[j][1],-(R[j1][2]-R[j0][2])/max(.02f,R[j1][0]-R[j0][0])/R[j][2],z/R[j][2]);m.p.push_back(T0(g(l)));m.n.push_back(unit(T0.d(L.d(tn))));m.q.push_back(l);}
   for(int j=0;j<a1-a0;j++)for(int i=0;i<S;i++){unsigned a=st+j*S+i,b=st+j*S+(i+1)%S;m.tri(a,b,b+S,mt);m.tri(a,b+S,a+S,mt);}}}
 {float bob=.02f*sway;V hc(.10f+bob,1.085f,0);m.blob(g(hc),V(.105f,.125f,.088f)*K,sk,seed,0,14,10);m.blob(g(hc+V(.05f,-.06f,0)),V(.065f,.06f,.06f)*K,sk,seed,0,10,7);for(int s:{-1,1})m.blob(g(hc+V(-.005f,-.01f,s*.088f)),V(.022f,.032f,.014f)*K,sk,seed,0,6,5);
  if(head==0||head==2){for(int k=0;k<3;k++)m.blob(g(hc+V(-.008f+.006f*k,.062f+.032f*k,.008f*(k%2?1:-1))),V(.122f-.016f*k,.036f,.112f-.016f*k)*K,tu,seed+k,.22f,14,7);m.blob(g(hc+V(-.10f,.03f,.03f)),V(.03f,.075f,.026f)*K,tu,seed,.2f,8,6);}   // wound headcloth with a loose end
  else if(head==1){m.blob(g(hc+V(-.012f,.030f,0)),V(.112f,.108f,.095f)*K,hr,seed,.05f,14,9);m.blob(g(hc+V(-.004f,.055f,0)),V(.112f,.022f,.099f)*K,tu,seed,.05f,14,5);}   // hair with a tied band
  else m.blob(g(hc+V(-.014f,.034f,0)),V(.112f,.106f,.094f)*K,hr,seed,.06f,14,9);}
 for(int s:{-1,1}){V sh=g(V(.045f,.765f,s*.215f)),hd=s<0?handL:handR;V dir=hd-sh;float len=length(dir),ua=.30f*K*1.12f,fa=.29f*K*1.12f;V u=dir/max(1e-4f,len);float d=min(len,(ua+fa)*.995f);float a=(d*d+ua*ua-fa*fa)/(2*d),h=sqrt(max(0.f,ua*ua-a*a));V dn=unit(V(-.35f,-1,s*.55f)-u*dot(V(-.35f,-1,s*.55f),u));V el=sh+u*a+dn*h;V hh=sh+u*d;   // two-bone arm: the elbow bends, the hand stays on the oar
  m.blob(sh,V(.072f,.068f,.066f)*K*1.1f,vest?vs:sk,seed,0,10,7);m.tube(sh,mix(sh,el,.5f),.054f*K*1.1f,.056f*K*1.1f,vest?vs:sk,9,false);m.tube(mix(sh,el,.5f),el,.056f*K*1.1f,.042f*K*1.1f,sk,9);m.tube(el,mix(el,hh,.35f),.043f*K*1.1f,.046f*K*1.1f,sk,9,false);m.tube(mix(el,hh,.35f),hd,.046f*K*1.1f,.028f*K*1.1f,sk,9);m.blob(hd,V(.042f,.050f,.042f)*K*1.15f,sk,seed,.08f,8,6);}
 for(int s:{-1,1}){V hp=g(V(.05f,.05f,s*.12f)),kn=g(V(.50f,.10f,s*.15f)),an=g(V(.62f,-.42f,s*.15f));m.tube(hp,kn,.105f*K,.078f*K,seed%2?cl:cl,10);m.blob(kn,V(.07f)*K,sk,seed,0,8,6);m.tube(kn,an,.062f*K,.040f*K,sk,8);m.blob(an+L.d(V(.07f,-.02f,0))*K,V(.11f,.035f,.045f)*K,sk,seed,0,8,5);}(void)oar;m.T=T0;}
// standing passenger seen from behind (deck of the Jaladurga)
static void person(Mesh&m,V at,float yaw,int seed,float t){Xf T0=m.T;bool sari=seed%3==1,hat=seed%3==2;V c1[6]={col(0xe9e1d0),col(0x9a3b32),col(0xd9cdb4),col(0x2f5b60),col(0xe2d8c2),col(0xb8842f)};unsigned cl=m.mat(c1[seed%6]),c2=m.mat(sari?c1[seed%6]*.92f:col(0xd9d0bd)),sk=m.mat(col(0x6a432c),SKIN),hr=m.mat(col(0x171210),SKIN),st=m.mat(col(0xd8c9a0));float K=mix(.94f,1.06f,H(seed));Xf L(at,yaw+.05f*sin(t*.7f+seed),.02f*sin(t*.9f+seed*2));auto g=[&](V p){return L(p*K);};
 float R1[9][3]={{0,.20f,.22f},{.25f,.18f,.20f},{.55f,.155f,.185f},{.85f,.15f,.19f},{1.0f,.135f,.165f},{1.15f,.135f,.175f},{1.32f,.135f,.205f},{1.42f,.10f,.185f},{1.48f,.06f,.07f}};const int S=20;unsigned b0=m.p.size();for(int j=0;j<9;j++)for(int i=0;i<S;i++){float a=TAU*i/S,f=j<4?1+.05f*sin(a*9+seed):1;V l(R1[j][1]*cos(a)*f,R1[j][0],R1[j][2]*sin(a)*f);m.p.push_back(T0(g(l)));m.n.push_back(unit(T0.d(L.d(V(cos(a)/R1[j][1],0,sin(a)/R1[j][2])))));m.q.push_back(l);}for(int j=0;j<8;j++)for(int i=0;i<S;i++){unsigned a=b0+j*S+i,b=b0+j*S+(i+1)%S;unsigned mt=j<4?cl:c2;m.tri(a,b,b+S,mt);m.tri(a,b+S,a+S,mt);}
 V hc(.02f,1.60f,0);m.tube(g(V(0,1.44f,0)),g(V(.01f,1.53f,0)),.052f,.050f,sk,8);m.blob(g(hc),V(.095f,.12f,.083f)*K,sk,seed,0,12,9);m.blob(g(hc+V(-.016f,.02f,0)),V(.102f,.112f,.092f)*K,hr,seed,.04f,12,9);if(sari){m.blob(g(hc+V(-.06f,-.09f,0)),V(.05f)*K,hr,seed,0,8,6);}if(hat){m.blob(g(hc+V(0,.075f,0)),V(.17f,.018f,.165f)*K,st,seed,0,16,4);m.blob(g(hc+V(0,.11f,0)),V(.10f,.065f,.095f)*K,st,seed,0,12,7);}
 for(int s:{-1,1}){V sh=g(V(0,1.36f,s*.20f)),el=g(V(.10f,1.12f,s*.27f)),hd=g(V(.33f,1.10f,s*.20f));m.tube(sh,el,.05f,.044f,c2,8);m.tube(el,hd,.040f,.028f,sk,8);m.blob(hd,V(.04f),sk,seed,0,7,5);}m.T=T0;}
// masula surf boat: tall flexible plank sides sewn with coir, pointed ends
static void masula(Mesh&m,Xf T,float t,int crew,int seed,float s=1){m.T=Xf(T.o);m.T.x=T.x*s;m.T.y=T.y*s;m.T.z=T.z*s;unsigned w=m.mat(col(0x7c5535),TIMBER),w2=m.mat(col(0x5f3f27),TIMBER),rp=m.mat(col(0xc9ad7a)),bm=m.mat(col(0xc7a566),TIMBER);const int n=26;const float L=5.2f;
 auto hb=[](float u,float h){float e=sqrt(max(0.f,1-pow(abs(u),2.3f)));return 1.55f*e*(.58f+.42f*pow(h,.7f));};auto y=[](float u,float h){return h*(1.75f+.75f*pow(abs(u),2.4f))+.35f*pow(abs(u),3.f)*(1-h);};
 for(int s2:{-1,1})for(int pass=0;pass<2;pass++)for(int k=0;k<5;k++)for(int i=0;i<n;i++){float a=-1+2*i/float(n),b=-1+2*(i+1)/float(n),h0=k/5.f,h1=(k+1)/5.f;auto q=[&](float u,float h){return V(u*L*(1+.05f*h),y(u,h),s2*max(.02f,hb(u,h)-(pass?.07f:0)+(k%2?.012f:0)));};m.quad(q(a,h0),q(b,h0),q(b,h1-.012f),q(a,h1-.012f),pass?w2:k%2?w2:w);}
 for(int s2:{-1,1})for(int i=0;i<n;i++){float a=-1+2*i/float(n),b=-1+2*(i+1)/float(n);m.tube(V(a*L*1.05f,y(a,1),s2*max(.02f,hb(a,1))),V(b*L*1.05f,y(b,1),s2*max(.02f,hb(b,1))),.065f,.065f,w,6,false);for(int k=1;k<5;k++)if(i%1==0){float u=(a+b)/2,h=k/5.f;m.box(V(u*L*(1+.05f*h),y(u,h),s2*(hb(u,h)+.015f)),V(.025f,.085f,.02f),rp);}}
 for(int e:{-1,1})for(int i=0;i<5;i++){float a=i/5.f,b=(i+1)/5.f;m.tube(V(e*L*(1+.05f*a),y(e,a),0),V(e*L*(1+.05f*b),y(e,b)+(i==4?.22f:0),0),.15f,.14f,w2,8);m.tube(V(e*L*(.93f+.05f*a),y(e*.93f,a),0),V(e*L*(.93f+.05f*b),y(e*.93f,b),0),.17f,.17f,w2,8);}
 m.quad(V(-L*.93f,.46f,-1.05f),V(-L*.93f,.46f,1.05f),V(L*.93f,.46f,1.05f),V(L*.93f,.46f,-1.05f),w2);
 for(int k=0;k<crew;k++){float x=-1.6f+k*1.55f;m.box(V(x-.02f,1.30f,0),V(.15f,.045f,hb(x/L,.72f)),w);}
 for(int k=0;k<crew;k++)for(int s2:{-1,1}){float x=-1.6f+k*1.55f,ph=t*2.35f+.16f*k+(s2>0?.12f:0)+.10f*H(seed+k*5+(s2>0));float sw=.5f+.5f*sin(ph),lift=sat(-cos(ph)*1.25f);V piv(x+.62f,2.02f+.0f,s2*(hb((x+.5f)/L,1)+.02f));float an=mix(-.50f,.50f,sw);V in(sin(an)*1.22f,.16f-lift*.20f,-s2*1.12f),out(-sin(an)*3.3f,-1.62f+lift*1.15f,s2*3.0f);
   V h1=piv+in,h2=piv+in*.70f;V e=piv+out;m.tube(h1,e,.043f,.036f,bm,8);V dr=unit(e-h1);{V w3=unit(cross(dr,Y)),nrm=cross(w3,dr);V a0=e-dr*.15f,a1=e+dr*.95f;for(int q=0;q<2;q++){V of=nrm*(q?.018f:-.018f);m.quad(a0-w3*.05f+of,a0+w3*.05f+of,a1+w3*.15f+of,a1-w3*.15f+of,bm);}}
   m.tube(piv-dr*.09f-V(0,.02f,0),piv+dr*.09f-V(0,.02f,0),.070f,.070f,rp,10);m.tube(piv+V(0,-.16f,0),piv,.05f,.05f,rp,6);   // coir lashing on the gunwale
   V bl=m.T(e+dr*.5f);if(lift<.05f)ems.push_back({V(bl.x,0,bl.z),.7f,.28f});
   figure(m,V(x-.05f,1.36f,s2*.60f),0,mix(.26f,-.34f,sw),seed+k*2+(s2>0),s2>0?h2:h1,s2>0?h1:h2,true);}
 m.T=Xf();}
static void house(Mesh&m,V p,float w,float h,float d,float yaw,int seed){m.T=Xf(p,yaw);V wc[4]={col(0xd6cbb4),col(0xcdb98f),col(0xc4a37a),col(0xbdb29f)},rc[3]={col(0xa9502f),col(0x8f4630),col(0xb86a42)};unsigned a=m.mat(wc[seed%4]),r=m.mat(rc[seed%3],TILE),k=m.mat(col(0x2b211b)),t=m.mat(col(0x6b4b32),TIMBER);m.box(V(0,h/2-.6f,0),V(w/2,h/2+.6f,d/2),a);m.prism(V(0,h,0),V(w/2,0,d/2),w*.34f,.7f,r);
 for(int s:{-1,1}){unsigned i=m.v(V(-w/2,h,s*d/2)),j=m.v(V(w/2,h,s*d/2)),l=m.v(V(0,h+w*.34f,s*d/2));m.tri(i,j,l,a);}
 int nw=max(2,int(w/2.6f));for(int i=0;i<nw;i++){float x=-w/2+(i+.5f)*w/nw;m.box(V(x,h*.45f+(i==nw/2?-.4f:0),d/2+.03f),V(.42f,i==nw/2?1.0f:.55f,.05f),k);}int nd=max(2,int(d/3));for(int i=0;i<nd;i++)for(int s:{-1,1})m.box(V(s*(w/2+.03f),h*.5f,-d/2+(i+.5f)*d/nd),V(.05f,.5f,.4f),k);
 if(seed%2==0){m.quad(V(-w/2-.2f,h*.72f,d/2),V(w/2+.2f,h*.72f,d/2),V(w/2+.2f,h*.58f,d/2+1.7f),V(-w/2-.2f,h*.58f,d/2+1.7f),r);for(int i=0;i<4;i++){float x=-w/2+i*w/3;m.tube(V(x,-.3f,d/2+1.55f),V(x,h*.58f,d/2+1.55f),.07f,.07f,t,5,false);}}m.T=Xf();}
static void tree(Mesh&m,V p,float s,int seed){unsigned tr=m.mat(col(0x57402b),TIMBER);V g[4]={col(0x46602c),col(0x5c7433),col(0x374f2a),col(0x71803c)};m.tube(p-Y*.5f,p+Y*(3.2f*s),.28f*s,.18f*s,tr,5,false);for(int k=0;k<4;k++){float a=k*2.4f+seed,r=k?1.3f*s:0;m.blob(p+V(cos(a)*r,(3.9f+.7f*H(seed*5+k))*s,sin(a)*r),V(1.9f*s,1.45f*s,1.9f*s)*(k?.8f:1.1f),m.mat(g[(seed+k)%4],FOLIAGE),seed*7+k,.45f,9,6);}}
static void palm(Mesh&m,V p,float s,int seed){unsigned tr=m.mat(col(0x7a6248),TIMBER),lf=m.mat(col(0x5f7a35),FOLIAGE);V l=V(sin(seed*2.f),0,cos(seed*3.f))*1.6f*s,top=p+V(l.x,9*s,l.z);for(int i=0;i<5;i++){float a=i/5.f,b=(i+1)/5.f;m.tube(p+l*(a*a)+Y*(9*s*a),p+l*(b*b)+Y*(9*s*b),(.26f-.1f*a)*s,(.26f-.1f*b)*s,tr,6,false);}
 for(int k=0;k<9;k++){float a=k*TAU/9+seed;V d(cos(a),0,sin(a)),w=cross(d,Y);for(int i=0;i<4;i++){float u=i/4.f,v=(i+1)/4.f;auto q=[&](float u){return top+d*(3.6f*u*s)+Y*((1.2f*u-2.9f*u*u)*s);};float wu=.5f*sin(PI*min(1.f,u+.12f))*s,wv=.5f*sin(PI*min(1.f,v+.12f))*s;if(i==3)wv=.03f;m.quad(q(u)-w*wu,q(u)+w*wu,q(v)+w*wv,q(v)-w*wv,lf);}}}
static void town(Mesh&m,bool near){
 {int k=0;for(int i=0;i<9000&&k<430;i++){float x=mix(62.f,820.f,pow(H(i),1.25f)),dd=mix(20.f,mix(230.f,120.f,ss(300.f,800.f,x)),H(i+400)),z=shoreZ(x)-dd*1.35f;float s=coastS(x,z);if(s>-17||demH(x,z)>15||abs(x+8)<78)continue;float gx_=x*.707f+z*.707f,gz_=-x*.707f+z*.707f;gx_=roundf(gx_/17.5f)*17.5f;gz_=roundf(gz_/15.f)*15.f;float px=gx_*.707f-gz_*.707f+5*(H(i+7)-.5f),pz=gx_*.707f+gz_*.707f+5*(H(i+9)-.5f);static std::map<std::pair<int,int>,int> used;if(i==0)used.clear();auto key=std::make_pair(int(roundf(gx_)),int(roundf(gz_)));if(used[key]++)continue;float y=ground(px,pz);if(y<2.0f||y>16||coastS(px,pz)>-14)continue;house(m,V(px,y,pz),mix(7.f,11.f,H(i+30)),mix(3.6f,6.4f,H(i+60)),mix(7.f,11.f,H(i+90)),PI*.25f+(H(i+120)-.5f)*.35f,i);k++;}}
 for(int i=0;i<900;i++){float x=mix(70.f,2300.f,sq(H(i+1500))),z=shoreZ(x)-mix(14.f,330.f,H(i+1600));float y=ground(x,z);if(y<2.4f||y>30||coastS(x,z)>-12||abs(x+8)<80)continue;if(i%3==0)palm(m,V(x,y-.3f,z),mix(.8f,1.2f,H(i+1700)),i);else tree(m,V(x,y-.3f,z),mix(.8f,1.5f,H(i+1700)),i);}
 // Ross Hill: the small church/house on its top
 V rh(0);for(float x=50;x<260;x+=6)for(float z=-560;z<-110;z+=6){float y=ground(x,z);if(y>rh.y)rh=V(x,y,z);}   // top of Ross Hill from the survey; the church there dates from the 1800s
 house(m,V(rh.x,rh.y-.6f,rh.z),9,5.5f,16,PI*.5f,0);m.T=Xf(V(rh.x+9.5f,rh.y-.4f,rh.z),PI*.5f);{unsigned a=m.mat(col(0xe6dcc6));m.box(V(0,3.4f,0),V(2.6f,3.9f,.7f),a);m.prism(V(0,7.3f,0),V(2.6f,0,.7f),2.4f,.1f,a);m.box(V(0,10.2f,0),V(.12f,1.0f,.12f),a);m.box(V(0,10.5f,0),V(.5f,.12f,.12f),a);}m.T=Xf();
 // stone jetty, two hand cranes, godowns
 unsigned st=m.mat(col(0xa39a86),ROCK),wd=m.mat(col(0x5b432d),TIMBER);float jx=240,jz=shoreZ(240)+4;m.T=Xf(V(jx,0,jz),PI*.25f-.0f);jx=0;for(int k=0;k<16;k++)for(int s=0;s<3;s++)m.blob(V(jx-5+s*5,-1.f+.3f*H(k+s*9),-8+k*4.6f),V(3.4f,3.9f,3.2f),st,k*3+s,.18f,8,6);m.box(V(jx,2.8f,27),V(6.2f,.35f,37),m.mat(col(0xb9ad94)));
 for(float z:{58.f,40.f}){m.box(V(jx,3.9f,z),V(1.1f,.8f,1.1f),wd);m.tube(V(jx,4,z),V(jx,8.5f,z),.28f,.2f,wd,6);m.tube(V(jx,4.8f,z),V(jx+(z>50?5.5f:-5.5f),10.4f,z+2),.2f,.14f,wd,6);m.tube(V(jx+(z>50?5.5f:-5.5f),10.4f,z+2),V(jx+(z>50?5.5f:-5.5f),5,z+2),.04f,.04f,wd,3,false);m.tube(V(jx,8.5f,z),V(jx+(z>50?5.5f:-5.5f),10.4f,z+2),.05f,.05f,wd,3,false);}
 m.T=Xf();(void)near;}
static void hillTrees(Mesh&m){int k=0;for(int i=0;i<60000&&k<5200;i++){float x=mix(-1500.f,420.f,H(i+3000)),z=mix(-1500.f,230.f,H(i+37000));float dh=demH(x,z);if(dh<14||coastS(x,z)>-4)continue;if(abs(x+8)<80&&z>-620)continue;float y=ground(x,z);float s=length(V(ground(x+4,z)-y,ground(x,z+4)-y,0))/4;if(s>.62f&&H(i)<.93f)continue;if(noise(x*.012f+3,z*.012f)<-.22f)continue;tree(m,V(x,y-1,z),mix(.75f,1.45f,H(i+9000)),i);k++;}}
static void cliffRocks(Mesh&m){unsigned a=m.mat(col(0x6f5a4c),ROCK),b=m.mat(col(0x5f564d),ROCK),c=m.mat(col(0x7d6350),ROCK);int k=0;for(int i=0;i<90000&&k<1500;i++){float x=mix(-1500.f,-74.f,H(i+200)),z=mix(-420.f,260.f,H(i+60200));float s=coastS(x,z);if(abs(s)>13||demH(x-6,z-14)<5)continue;float y=ground(x,z);if(y>5.f||y<-5.f)continue;float r=mix(1.6f,4.8f,sq(H(i+400)));m.blob(V(x,y+r*.15f,z),V(r,r*.75f,r*.9f),i%3==0?a:i%3==1?b:c,i,.5f,9,6);k++;}}
static void reeds(Mesh&m){unsigned g[3]={m.mat(col(0x7e8440),FOLIAGE),m.mat(col(0x616d32),FOLIAGE),m.mat(col(0x97924e),FOLIAGE)};for(int i=0;i<5200;i++){float x=mix(-60.f,900.f,H(i+11000)),z=mix(-1700.f,-480.f,H(i+12000));if(demH(x,z)>13||H(i+77)>ss(1000.f,600.f,x+160*noise(z*.004f,3))*ss(-1750.f,-1300.f,z+200*noise(x*.004f,8)))continue;float y=ground(x,z);if(y<-.3f||y>2)continue;float s=mix(1.2f,2.6f,H(i));m.blob(V(x,y+.6f*s,z),V(1.5f*s,.95f*s,1.2f*s),g[i%3],i,.6f,7,4);}}
// ---------- water
static V gCam(1e5f,0,1e5f);
static float leeM(float x,float z){V d(x-BW.x,0,z-BW.z);float c=cos(BWY),s=sin(BWY);float u=d.x*c-d.z*s,w=d.x*s+d.z*c;float a=ss(150.f,95.f,abs(u-(-w)*.12f))*ss(4.f,-18.f,w)*ss(-230.f,-120.f,w);return a;}
static float calmF(float x,float z){float k=1-.86f*G.lee*leeM(x,z);k*=mix(.06f,1.f,ss(-60.f,40.f,coastS(x,z)));return k;}
static float waveAt(float x,float z,float t){float s=0;static const float W[6][5]={{.22f,-.97f,58,1.05f,0},{.45f,-.89f,34,.50f,1.7f},{-.15f,-.98f,21,.30f,4.1f},{.75f,-.66f,13.5f,.17f,2.2f},{-.5f,-.86f,8.7f,.09f,5.f},{.1f,-.99f,5.6f,.05f,.6f}};
 for(auto&w:W){float k=TAU/w[2],om=sqrt(9.8f*k)*.62f;float ph=k*(x*w[0]+z*w[1])-om*t+w[4]+.5f*sin(x*.013f+w[4]);float c=.5f+.5f*cos(ph);s+=w[3]*(1.9f*pow(c,1.6f)-.85f);}
 float y=s*G.amp*calmF(x,z);if(G.bz>-9998){V q_(x-G.bx,0,z-G.bz);float u=q_.x*cos(G.by)-q_.z*sin(G.by),w=q_.x*sin(G.by)+q_.z*cos(G.by);float e=sq(u/5.0f)+sq(w/1.42f);if(e<1)return G.bh+.1f;}if(G.bigZ>-9998){float q=(z-G.bigZ+3.5f*sin(x*.055f)+2*noise(x*.09f,1))/11.f;y+=G.big*(expf(-q*q)-.42f*expf(-sq(q-1.9f))-.30f*expf(-sq(q+1.9f)));}if(G.surf>0){float d=coastS(x,z);float q=frac((d+t*9.5f+10*sin(x*.02f)+6*noise(x*.03f,3))/74);float env=ss(8.f,40.f,d)*ss(225.f,140.f,d);float cr=q<.80f?pow(q/.80f,5.f):pow(1-(q-.80f)/.20f,1.6f);y+=G.surf*4.3f*env*(cr-.18f);}return y;}
static float foamF(float x,float z){float t=G.t,f=0;float d=coastS(x,z);float h=waveAt(x,z,t),hb=0,qb=9;if(G.bigZ>-9998){qb=(z-G.bigZ+3.5f*sin(x*.055f)+2*noise(x*.09f,1))/11.f;hb=G.big*expf(-qb*qb);h-=hb;}float n=noise3(x*.32f,z*.32f,t*.5f)+.6f*noise3(x*.9f,z*.9f,t*.9f);
 f+=ss(1.15f,2.1f,h/max(.3f,G.amp)+.35f*n)*.75f*(G.surf>0?.6f:1);if(G.surf>0){float q=frac((d+t*9.5f+10*sin(x*.02f)+6*noise(x*.03f,3))/74);float env=ss(8.f,45.f,d)*ss(215.f,130.f,d);f+=.62f*G.surf*env*(ss(.70f,.80f,q)*ss(1.f,.82f,q)*1.2f+.8f*ss(.80f,.95f,q)*ss(-.2f,.5f,n))*ss(-.8f,.1f,n);}
 if(d<26&&d>-12&&x>70){float w=frac(d/26-t*.05f+.12f*noise(x*.05f,t*.2f));f+=ss(.72f,.95f,w)*ss(-.6f,.3f,n)*ss(26.f,12.f,d);}
 if(d<34&&x<-40){float e=2.5f;float g=ground(x+e,z)+ground(x-e,z)+ground(x,z+e)+ground(x,z-e);f+=ss(-9.f,1.f,g*.5f+3.5f*n+1.5f*sin(t*1.3f+x*.05f))*.8f*ss(0.f,20.f,z+60)*ss(-60.f,-95.f,x);}
 if(hb>.6f){float str=noise(x*.55f+.6f*sin(z*.3f),z*.10f-t*.5f),crest=ss(.42f,.05f,abs(qb+.10f));f=max(f*.35f,0.f)+sat(crest*ss(-.25f,.45f,n+.35f*str)*.95f+.34f*ss(1.1f,.2f,abs(qb-.45f))*ss(.12f,.55f,str+.25f*n))*ss(.6f,2.2f,hb);}
 float cd=length(V(x-gCam.x,0,z-gCam.z));f*=ss(14.f,40.f,cd)*mix(1.f,.12f,ss(380.f,1300.f,cd)*ss(40.f,90.f,d));
 for(auto&e:ems){float q=length(V(x-e.p.x,0,z-e.p.z))/e.r;if(q<1)f+=e.k*(1-q)*ss(-.75f,.35f,n+.3f*(1-q));}
 return sat(f)*(.35f+.65f*calmF(x,z));}
static void alongShip(V c,float yaw,float L,float r,float k){for(int i=-5;i<=5;i++){float u=i/5.f;ems.push_back({c+V(cos(yaw),0,-sin(yaw))*(u*L*.5f),r,k});}}
static void waterMesh(Renderer&R,float x0,float x1,float z0,float z1,int nx,int nz){Mesh&w=R.water;w.begin();w.mat(V(.1f));float t=G.t;vector<float> X,Zc;
 auto mk=[](vector<float>&a,float p0,float p1,int n,float lo,float hi){float h=(p1-p0)/n;vector<float> b;float d=h,p=p0;while(p>lo){d=min(60.f,d*1.16f);p-=d;b.push_back(p);}for(int i=int(b.size())-1;i>=0;i--)a.push_back(b[i]);for(int i=0;i<=n;i++)a.push_back(p0+i*h);d=h;p=p1;while(p<hi){d=min(60.f,d*1.16f);p+=d;a.push_back(p);}};
 mk(X,x0,x1,nx,G.block?-1500.f:-2400.f,G.block?1500.f:4200.f);mk(Zc,z0,z1,nz,G.built?-1000.f:-2100.f,G.block?z1:3300.f);int n=X.size(),k=Zc.size();vector<float> h(size_t(n)*k);std::atomic<int> row{0};
 auto f=[&]{for(int j;(j=row++)<k;)for(int i=0;i<n;i++){float sp=max(i?X[i]-X[i-1]:X[1]-X[0],j?Zc[j]-Zc[j-1]:Zc[1]-Zc[0]);h[size_t(j)*n+i]=waveAt(X[i],Zc[j],t)*ss(26.f,4.f,sp);}};std::thread th(f);f();th.join();
 w.p.resize(size_t(n)*k);w.n.resize(w.p.size());w.q.resize(w.p.size());for(int j=0;j<k;j++)for(int i=0;i<n;i++){size_t a=size_t(j)*n+i;int i0=max(0,i-1),i1=min(n-1,i+1),j0=max(0,j-1),j1=min(k-1,j+1);w.p[a]=V(X[i],h[a],Zc[j]);w.n[a]=unit(V((h[size_t(j)*n+i0]-h[size_t(j)*n+i1])/(X[i1]-X[i0]),1,(h[size_t(j0)*n+i]-h[size_t(j1)*n+i])/(Zc[j1]-Zc[j0])));w.q[a]=w.p[a];}
 w.t.reserve(size_t(n)*k*2+2);for(int j=0;j<k-1;j++)for(int i=0;i<n-1;i++){unsigned a=j*n+i;if(min(coastS(X[i],Zc[j]),coastS(X[i+1],Zc[j+1]))<-90&&(demH(X[i],Zc[j])>12))continue;w.t.push_back({a,a+1,a+unsigned(n)+1,0});w.t.push_back({a,a+unsigned(n)+1,a+unsigned(n),0});}
 if(G.block){unsigned s=w.p.size();for(int i=0;i<n;i++){V p=w.p[size_t(k-1)*n+i];w.p.push_back(p);w.p.push_back(V(p.x,ground(p.x,p.z)-.05f,p.z));for(int q=0;q<2;q++){w.n.push_back(Z);w.q.push_back(p);}}for(int i=0;i<n-1;i++){unsigned a=s+2*i;w.t.push_back({a,a+1,a+3,0});w.t.push_back({a,a+3,a+2,0});}}}   // clear front face of the resin block
// ---------- sand: every grain is a small amber bead (enlarged so it can be seen)
static void bead(Mesh&m,V p,float r,unsigned mt,int s){const float g=.8506508f,h=.5257311f;static const V o[12]={V(-h,g,0),V(h,g,0),V(-h,-g,0),V(h,-g,0),V(0,-h,g),V(0,h,g),V(0,-h,-g),V(0,h,-g),V(g,0,-h),V(g,0,h),V(-g,0,-h),V(-g,0,h)};static const int f[20][3]={{0,11,5},{0,5,1},{0,1,7},{0,7,10},{0,10,11},{1,5,9},{5,11,4},{11,10,2},{10,7,6},{7,1,8},{3,9,4},{3,4,2},{3,2,6},{3,6,8},{3,8,9},{4,9,5},{2,4,11},{6,2,10},{8,6,7},{9,8,1}};unsigned a=m.p.size();V q(s*.37f,s*.11f,s*.23f);float an=H(s)*6;float c=cos(an)*r,n=sin(an)*r;for(auto&v:o){m.p.push_back(p+V(v.x*c+v.z*n,v.y*r,-v.x*n+v.z*c));m.n.push_back(v);m.q.push_back(q);}for(auto&k:f)m.tri(a+k[0],a+k[1],a+k[2],mt);}
static unsigned amberM(Mesh&m,int i){return m.mat(i%5==0?col(0xeac282):i%3?col(0xdfa549):col(0xc68b36),GRAIN);}
#include "shots.hpp"
