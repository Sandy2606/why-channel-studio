// WHY? museum-miniature renderer: Embree ray tracing + Open Image Denoise, with clear "resin" water
// (reflection, refraction, depth colour, caustics, foam), painted steel, rock, timber and sand.
// Vector maths and noise: scene.hpp (MIT, petergpt and contributors).
#pragma once
#include "scene.hpp"
#include <embree4/rtcore.h>
#include <OpenImageDenoise/oidn.hpp>
#include <atomic>
#include <thread>
#include <functional>
using std::pow;
const V X(1,0,0),Y(0,1,0),Z(0,0,1);
inline V col(unsigned c){V a=rgb(c);return V(pow(a.x,2.2f),pow(a.y,2.2f),pow(a.z,2.2f));}
inline float H(unsigned i){return randf(i*7919u+13);}
enum Kind{MATTE,ENAMEL,ROCK,TERRAIN,FOLIAGE,GRAIN,TIMBER,TILE,HULL,SCORCH,GLOWK,TABLE,SKIN};
struct DM{V c;int k;};
struct DT{unsigned a,b,c;unsigned m;};
struct Xf{V o,x,y,z;Xf(V p=V(0),float yaw=0,float pitch=0,float roll=0,float s=1){
  float cy=cos(yaw),sy=sin(yaw),cp=cos(pitch),sp=sin(pitch),cr=cos(roll),sr=sin(roll);o=p;
  auto f=[&](V v){v=V(v.x,v.y*cr-v.z*sr,v.y*sr+v.z*cr);v=V(v.x*cp-v.y*sp,v.x*sp+v.y*cp,v.z);return V(v.x*cy+v.z*sy,v.y,-v.x*sy+v.z*cy)*s;};x=f(X);y=f(Y);z=f(Z);}
 V operator()(V p)const{return o+x*p.x+y*p.y+z*p.z;}V d(V p)const{return x*p.x+y*p.y+z*p.z;}};   // local x = forward
struct Mesh{
 vector<V> p,n,q;vector<DT> t;vector<DM> m;Xf T;
 void begin(){p.clear();n.clear();q.clear();t.clear();m.clear();}
 unsigned mat(V c,int k=MATTE){for(size_t i=0;i<m.size();i++)if(m[i].k==k&&norm2(m[i].c-c)<1e-9f)return i;m.push_back({c,k});return m.size()-1;}
 unsigned v(V l,V nn=V(0)){p.push_back(T(l));n.push_back(norm2(nn)>0?unit(T.d(nn)):V(0));q.push_back(l);return p.size()-1;}
 void tri(unsigned a,unsigned b,unsigned c,unsigned mt){t.push_back({a,b,c,mt});}
 void quad(V a,V b,V c,V d,unsigned mt){unsigned i=v(a),j=v(b),k=v(c),l=v(d);tri(i,j,k,mt);tri(i,k,l,mt);}
 void box(V c,V h,unsigned mt){V e[8];for(int i=0;i<8;i++)e[i]=c+V(i&1?h.x:-h.x,i&2?h.y:-h.y,i&4?h.z:-h.z);
  static const int f[6][4]={{0,1,3,2},{4,6,7,5},{0,2,6,4},{1,5,7,3},{0,4,5,1},{2,3,7,6}};for(auto&k:f)quad(e[k[0]],e[k[1]],e[k[2]],e[k[3]],mt);}
 void tube(V a,V b,float r0,float r1,unsigned mt,int s=8,bool cap=true){V d=unit(b-a),u=unit(cross(d,abs(d.y)<.9f?Y:X)),w=cross(d,u);unsigned st=p.size();
  for(int i=0;i<s;i++){float an=TAU*i/s;V r=u*cos(an)+w*sin(an);v(a+r*r0,r);v(b+r*r1,r);}
  for(int i=0;i<s;i++){unsigned k=st+2*i,l=st+2*((i+1)%s);tri(k,l,l+1,mt);tri(k,l+1,k+1,mt);}
  if(cap){unsigned c=v(b,d),e=p.size();for(int i=0;i<s;i++){float an=TAU*i/s;v(b+(u*cos(an)+w*sin(an))*r1,d);}for(int i=0;i<s;i++)tri(c,e+i,e+(i+1)%s,mt);}}
 void blob(V c,V r,unsigned mt,int seed,float rough,int nu=8,int nv=5){unsigned st=p.size();
  for(int j=0;j<=nv;j++)for(int i=0;i<nu;i++){float a=TAU*(i+.5f*(j&1))/nu,b=PI*j/nv;V d(cos(a)*sin(b),cos(b),sin(a)*sin(b));float k=1+rough*noise3(d*1.7f+V(seed*3.1f,seed*1.7f,seed*.7f));v(c+d*r*k,rough>.35f?V(0):d/r);}
  for(int j=0;j<nv;j++)for(int i=0;i<nu;i++){unsigned a=st+j*nu+i,b=st+j*nu+(i+1)%nu,c2=a+nu,d2=b+nu;tri(a,b,d2,mt);tri(a,d2,c2,mt);}}
 void prism(V c,V h,float rise,float over,unsigned mt){ // gable roof, ridge along z
  V a(c.x-h.x-over,c.y,0),b(c.x+h.x+over,c.y,0),r(c.x,c.y+rise,0);float z0=c.z-h.z-over,z1=c.z+h.z+over;auto k=[&](V p,float z){p.z=z;return p;};
  quad(k(a,z0),k(a,z1),k(r,z1),k(r,z0),mt);quad(k(r,z0),k(r,z1),k(b,z1),k(b,z0),mt);}
 template<class F>void grid(int nx,int nz,float x0,float x1,float z0,float z1,F f,unsigned mt,bool smooth=true){unsigned st=p.size();
  for(int j=0;j<=nz;j++)for(int i=0;i<=nx;i++){float x=mix(x0,x1,i/float(nx)),z=mix(z0,z1,j/float(nz));float y=f(x,z);V nn(0);if(smooth){float e=.6f*(x1-x0)/nx;nn=V(f(x-e,z)-f(x+e,z),2*e,f(x,z-e)-f(x,z+e));}v(V(x,y,z),nn);}
  for(int j=0;j<nz;j++)for(int i=0;i<nx;i++){unsigned a=st+j*(nx+1)+i;tri(a,a+1,a+nx+2,mt);tri(a,a+nx+2,a+nx+1,mt);}}
 void add(const Mesh&o){unsigned s=p.size();vector<unsigned> mm;for(auto&k:o.m)mm.push_back(mat(k.c,k.k));p.insert(p.end(),o.p.begin(),o.p.end());n.insert(n.end(),o.n.begin(),o.n.end());q.insert(q.end(),o.q.begin(),o.q.end());for(auto k:o.t)t.push_back({k.a+s,k.b+s,k.c+s,mm[k.m]});}
};
struct Cam{V p,n,u,v;float f,ap,fd;void aim(V from,V at,float fov,float aper,float focus,float roll=0){p=from;n=unit(at-from);u=unit(cross(n,Y));v=cross(u,n);V a=u*cos(roll)+v*sin(roll);v=v*cos(roll)-u*sin(roll);u=a;f=.5f/tan(fov*.5f*PI/180);ap=aper;fd=focus>0?focus:length(at-from);}};
struct Env{V sun=unit(V(-.55f,.62f,.42f)),key=V(1.f,.86f,.69f)*3.0f,hor=col(0xeed9b4),zen=col(0x3f8791),amb=V(.46f,.53f,.60f);float haze=0,zdry=1e9f;
 V deep=col(0x0b4d60),lit=col(0x2f98a2),sig=V(.105f,.026f,.017f);float fogk=.030f,caus=.45f;};
struct Renderer{
 int W,Hh,spp;RTCDevice dev;oidn::DeviceRef od;oidn::FilterRef fl;oidn::BufferRef bc,ba,bn,bo;
 Mesh*S=nullptr,*D=nullptr;RTCScene sc=nullptr;Mesh water;Env E;Cam cam;float t=0;
 std::function<float(float,float)> wh;std::function<float(float,float)> foam,calm;std::function<V(V,V,V)> terrain;   // terrain(p,n,q) -> albedo
 Renderer(int w,int h,int s):W(w),Hh(h),spp(s){dev=rtcNewDevice("threads=2");od=oidn::newDevice(oidn::DeviceType::CPU);od.set("numThreads",2);od.commit();size_t n=size_t(W)*Hh*12;bc=od.newBuffer(n);ba=od.newBuffer(n);bn=od.newBuffer(n);bo=od.newBuffer(n);
  fl=od.newFilter("RT");fl.setImage("color",bc,oidn::Format::Float3,W,Hh);fl.setImage("albedo",ba,oidn::Format::Float3,W,Hh);fl.setImage("normal",bn,oidn::Format::Float3,W,Hh);fl.setImage("output",bo,oidn::Format::Float3,W,Hh);fl.set("hdr",true);fl.commit();}
 void geom(RTCScene sc,Mesh&m,unsigned id,unsigned mask,bool stat){if(m.t.empty())return;m.p.reserve(m.p.size()+2);RTCGeometry g=rtcNewGeometry(dev,RTC_GEOMETRY_TYPE_TRIANGLE);rtcSetSharedGeometryBuffer(g,RTC_BUFFER_TYPE_VERTEX,0,RTC_FORMAT_FLOAT3,m.p.data(),0,12,m.p.size());
  rtcSetSharedGeometryBuffer(g,RTC_BUFFER_TYPE_INDEX,0,RTC_FORMAT_UINT3,m.t.data(),0,sizeof(DT),m.t.size());rtcSetGeometryMask(g,mask);rtcSetGeometryBuildQuality(g,stat?RTC_BUILD_QUALITY_MEDIUM:RTC_BUILD_QUALITY_LOW);rtcCommitGeometry(g);rtcAttachGeometryByID(sc,g,id);rtcReleaseGeometry(g);}
 RTCScene ss_=nullptr;bool dirty=true;
 void scene(Mesh&s,Mesh&d){S=&s;D=&d;if(dirty){if(ss_)rtcReleaseScene(ss_);ss_=rtcNewScene(dev);geom(ss_,s,0,1,true);rtcCommitScene(ss_);dirty=false;}
  if(sc)rtcReleaseScene(sc);sc=rtcNewScene(dev);rtcSetSceneBuildQuality(sc,RTC_BUILD_QUALITY_LOW);{RTCGeometry g=rtcNewGeometry(dev,RTC_GEOMETRY_TYPE_INSTANCE);rtcSetGeometryInstancedScene(g,ss_);float m[12]={1,0,0,0,1,0,0,0,1,0,0,0};rtcSetGeometryTransform(g,0,RTC_FORMAT_FLOAT3X4_COLUMN_MAJOR,m);rtcSetGeometryMask(g,1);rtcCommitGeometry(g);rtcAttachGeometryByID(sc,g,0);rtcReleaseGeometry(g);}
  geom(sc,d,1,1,false);geom(sc,water,2,2,false);rtcCommitScene(sc);}
 struct Hit{bool ok=false,wat=false;V p,ng,n,q;const DM*m=nullptr;float d=0;};
 Hit trace(V o,V d,unsigned mask,float tf=1e6)const{RTCRayHit r;r.ray.org_x=o.x;r.ray.org_y=o.y;r.ray.org_z=o.z;r.ray.dir_x=d.x;r.ray.dir_y=d.y;r.ray.dir_z=d.z;r.ray.tnear=2e-3f;r.ray.tfar=tf;r.ray.time=0;r.ray.mask=mask;r.ray.flags=0;r.hit.geomID=RTC_INVALID_GEOMETRY_ID;r.hit.instID[0]=RTC_INVALID_GEOMETRY_ID;
  RTCIntersectArguments a;rtcInitIntersectArguments(&a);rtcIntersect1(sc,&r,&a);Hit h;if(r.hit.geomID==RTC_INVALID_GEOMETRY_ID)return h;h.ok=true;h.wat=r.hit.geomID==2;const Mesh&M=r.hit.geomID==0?*S:r.hit.geomID==1?*D:water;const DT&k=M.t[r.hit.primID];float u=r.hit.u,v=r.hit.v,w=1-u-v;
  h.d=r.ray.tfar;h.p=o+d*h.d;h.ng=unit(V(r.hit.Ng_x,r.hit.Ng_y,r.hit.Ng_z));if(dot(h.ng,d)>0)h.ng=-h.ng;V nn=M.n[k.a]*w+M.n[k.b]*u+M.n[k.c]*v;h.n=norm2(nn)>.1f?unit(nn):h.ng;if(dot(h.n,h.ng)<0)h.n=-h.n;h.q=M.q[k.a]*w+M.q[k.b]*u+M.q[k.c]*v;h.m=h.wat?nullptr:&M.m[k.m];h.p+=h.ng*3e-3f;return h;}
 bool occ(V o,V d)const{RTCRay r;r.org_x=o.x;r.org_y=o.y;r.org_z=o.z;r.dir_x=d.x;r.dir_y=d.y;r.dir_z=d.z;r.tnear=1e-2f;r.tfar=1e6;r.time=0;r.mask=1;r.flags=0;RTCOccludedArguments a;rtcInitOccludedArguments(&a);rtcOccluded1(sc,&r,&a);return r.tfar<0;}
 V sky(V d)const{float y=max(0.f,d.y);V c=mix(E.hor,E.zen,ss(0.f,.62f,y));float q=.5f+.5f*d.y;   // a painted museum backdrop: warm cream horizon, teal above, soft cloud banks
  if(d.y>-.05f){float a=atan2f(d.x,-d.z);float cl=ss(.12f,.62f,fbm(a*2.1f+4,d.y*7.5f+1.3f,4)+.10f);c=mix(c,V(.95f,.86f,.70f),.42f*cl*ss(.0f,.10f,y)*ss(.75f,.3f,y));}
  if(d.y<0)c=mix(E.hor,V(.16f,.12f,.09f),ss(0.f,-.35f,d.y));(void)q;return c+E.key*.10f*pow(sat(dot(d,E.sun)),24.f);}
 V amb(V d)const{float u=.5f+.5f*d.y;return mix(V(.20f,.16f,.12f),E.amb,u)*.95f+V(.34f,.25f,.15f)*pow(sat(dot(d,unit(V(.8f,.3f,.5f)))),2.f)*.5f;}
 float caustic(V p)const{float s=.27f;float a=0;V q(p.x*s+E.sun.x*p.y*.1f,0,p.z*s+E.sun.z*p.y*.1f);for(int i=0;i<3;i++){float n=noise3(q.x*(1+i*.7f)+t*.35f*(i+1),q.z*(1+i*.7f)-t*.28f*(i+1),t*.45f+i*9);a+=pow(1-min(1.f,abs(n)*2.1f),5.f)/(1+i*.5f);}return a;}
 V bumpN(const Hit&h,float amp,float f)const{float e=.35f/f;auto g=[&](V p){return noise3(p*f)+.5f*noise3(p*(f*2.3f)+V(3,7,1));};float a=g(h.p);V G(g(h.p+X*e)-a,g(h.p+Y*e)-a,g(h.p+Z*e)-a);G=G*(amp/e);V n=unit(h.n-(G-h.n*dot(G,h.n)));return dot(n,h.ng)>.1f?n:h.n;}
 void surface(const Hit&h,V&a,V&n,float&gl)const{V c=h.m->c;n=h.n;gl=0;switch(h.m->k){
  case TERRAIN:a=terrain(h.p,h.n,h.q);n=bumpN(h,h.p.y<.5f?.10f:.20f,h.p.y<.5f?.55f:.42f);break;
  case ROCK:{float k=fbm3(h.p*.35f,3);a=c*(1+.40f*k);a=mix(a,col(0x3e4a42),.5f*ss(1.2f,-1.f,h.p.y)*ss(-4.f,-1.f,h.p.y));n=bumpN(h,.35f,.9f);gl=h.p.y<1.2f?.25f:0;break;}
  case FOLIAGE:{float k=noise3(h.p*1.9f);a=c*(1+.5f*k);n=bumpN(h,.75f,1.7f);break;}
  case TIMBER:a=c*(.85f+.35f*noise(h.q.x*1.5f,h.q.y*9+h.q.z*9)+.1f*noise3(h.q*6));break;
  case TILE:{a=c*(.86f+.25f*noise3(h.p*1.1f)+.12f*noise3(h.p*4.f));float w=sin(h.p.z*7.5f+h.p.x*.3f);n=unit(h.n+V(0,0,.22f*w));break;}
  case HULL:{float k=fbm(h.q.x*.14f,h.q.y*.5f+h.q.z*.05f,4),st=noise(h.q.x*1.3f,h.q.y*.12f);a=mix(c*(1+.15f*k),col(0x5e3a26),sat(.55f*ss(.35f,.85f,k+.55f*st)));n=bumpN(h,.03f,.8f);gl=.5f;break;}
  case SCORCH:{float k=fbm(h.q.x*.11f,h.q.y*.30f+h.q.z*.06f,4);a=mix(c,col(0x1d1815),sat(ss(-.15f,.45f,k+.25f)));a=mix(a,col(0x5a3826),.35f*ss(.3f,.7f,noise(h.q.x*.6f,h.q.y*.5f)));gl=.08f;break;}
  case ENAMEL:a=c*(1+.06f*noise3(h.p*2));gl=.6f;break;
  case GRAIN:a=c*(.8f+.4f*H(int(h.q.x*13+h.q.z*7)));break;
  case TABLE:{float g=fbm(h.p.x*.010f,h.p.z*.10f,4);a=c*(.8f+.45f*g);gl=.35f;break;}
  default:a=c*(1+.07f*noise3(h.p*1.3f));}
  a=vmin(vmax(a,V(.01f)),V(.92f));}
 static V cosd(V n,float r1,float r2){V t=unit(cross(n,abs(n.y)<.9f?Y:X)),s=cross(n,t);float a=TAU*r1,r=sqrt(r2);return unit(t*(cos(a)*r)+s*(sin(a)*r)+n*sqrt(max(0.f,1-r2)));}
 V sunAt(V p,V n,V ng,float r1,float r2)const{V u=unit(cross(E.sun,Y)),w=cross(u,E.sun);float a=TAU*r1,r=sqrt(r2)*.055f;V d=unit(E.sun+u*(cos(a)*r)+w*(sin(a)*r));float c=dot(n,d);if(c<=0||dot(ng,d)<=0||occ(p,d))return V(0);V k=E.key*c;
  if(p.y<-.2f&&p.z<E.zdry){float dp=-p.y/max(.3f,d.y);k=k*V(expf(-E.sig.x*dp*.55f),expf(-E.sig.y*dp*.55f),expf(-E.sig.z*dp*.55f))*(.70f+E.caus*caustic(p));}return k;}
 template<class R>V shade(const Hit&h,V d,R&rn,V*alb=nullptr,V*nor=nullptr)const{V a,n;float gl;surface(h,a,n,gl);if(alb)*alb=a;if(nor)*nor=n;if(h.m->k==GLOWK)return h.m->c*2.2f;
  V L=sunAt(h.p,n,h.ng,rn(),rn());V b=cosd(n,rn(),rn());if(dot(b,h.ng)<0)b=unit(b-h.ng*(2*dot(b,h.ng)));Hit g=trace(h.p,b,1,260);
  bool uw=h.p.y<-.2f&&h.p.z<E.zdry;if(!g.ok){V e=amb(b);L+=uw?e*V(.45f,.95f,.95f):e;}else{V ga,gn;float gg;surface(g,ga,gn,gg);V e=sunAt(g.p,g.ng,g.ng,rn(),rn())+V(.16f,.15f,.14f);L+=vmin(ga*e,V(2.5f));}
  V c=a*L;if(gl>0&&!uw){V r=d-n*(2*dot(d,n));float F=.04f+.96f*pow(1-sat(-dot(d,n)),5.f);if(dot(r,h.ng)>0){V s=sky(r)*.9f;s+=E.key*1.6f*pow(sat(dot(r,E.sun)),60.f);c=c*(1-F*gl)+s*(F*gl);}}return c;}
 V fog(V c,float d,float y0)const{V T(expf(-E.sig.x*d),expf(-E.sig.y*d),expf(-E.sig.z*d));float k=1-expf(-E.fogk*d);V sc_=mix(E.lit,E.deep,ss(-2.f,-32.f,y0));return c*T*(1-k*.0f)+sc_*k;}
 template<class R>V radiance(V o,V d,R&rn,V&al,V&nn)const{
  bool under=o.y<wh(o.x,o.z);Hit h=trace(o,d,3);
  if(under){if(!h.ok){al=E.deep;nn=-d;return fog(V(0),400,o.y-8);}
   if(h.wat){V n=-unit(V(0)-h.n);V m=h.n;float c=-dot(d,m),k=1-1.33f*1.33f*(1-c*c);al=V(.8f);nn=m;V up;if(k>0){V r=unit(d*1.33f+m*(1.33f*c-sqrt(k)));up=sky(r)*1.5f+E.key*2.f*pow(sat(dot(r,E.sun)),18.f);float f=foam?foam(h.p.x,h.p.z):0;up=mix(up,V(.55f,.75f,.72f),sat(f)*.7f);}else up=E.lit*.9f;(void)n;return fog(up,h.d,(o.y+h.p.y)*.5f);}
   V c=shade(h,d,rn,&al,&nn);al=al*.8f;return fog(c,h.d,(o.y+h.p.y)*.5f);}
  if(!h.ok){V s=E.haze>0&&d.y<.05f?sky(unit(V(d.x,.05f,d.z))):sky(d);al=vmin(s,V(1));nn=-d;return s;}
  auto air=[&](V c){return E.haze>0?mix(sky(unit(V(d.x,.05f,d.z))),c,expf(-pow(E.haze*h.d,2.6f))):c;};if(!h.wat)return air(shade(h,d,rn,&al,&nn));
  // water seen from above
  V p=h.p,n=h.n;if(h.ng.y>.25f){float e=.25f;auto g=[&](float x,float z){return .075f*noise3(x*.55f,z*.55f,t*.9f)+.05f*noise3(x*1.35f+5,z*1.35f,t*1.5f)+.028f*noise3(x*3.1f,z*3.1f+9,t*2.2f);};float ca=calm?calm(p.x,p.z):1;float a=g(p.x,p.z);n=unit(n+V(a-g(p.x+e,p.z),0,a-g(p.x,p.z+e))*(1/e)*(.35f+.65f*ca)*expf(-h.d*.0012f));if(dot(n,-d)<.02f)n=h.ng;}
  float c=sat(-dot(d,n)),F=.02f+.98f*pow(1-c,5.f);V r=d-n*(2*dot(d,n));if(r.y<.02f)r.y=.02f;r=unit(r);
  V R_;Hit g=trace(p,r,1,700);if(g.ok){V ga,gn;float gg;surface(g,ga,gn,gg);R_=ga*(sunAt(g.p,g.ng,g.ng,rn(),rn())+V(.45f,.47f,.48f));}else R_=sky(r)+E.key*3.2f*pow(sat(dot(r,E.sun)),420.f);
  float et=1/1.33f,k=1-et*et*(1-c*c);V tr=unit(d*et+n*(et*c-sqrt(max(0.f,k))));Hit b=trace(p-n*.02f,tr,1,500);V T_,ta(.3f),tn;if(b.ok){T_=shade(b,tr,rn,&ta,&tn);T_=fog(T_,b.d,(p.y+b.p.y)*.5f-.5f);}else T_=fog(V(0),300,-20);
  V out=mix(T_,R_,F);float f=h.ng.y>.25f?sat(foam?foam(p.x,p.z):0):0;if(f>0){V fl_=V(.86f,.88f,.85f)*(sunAt(p+V(0,.05f,0),unit(n+Y),Y,rn(),rn())+amb(Y)*1.05f);out=mix(out,fl_,f);}
  al=mix(mix(ta*V(.35f,.8f,.8f),V(1),F),V(.9f),f);nn=n;return air(out);}
 void render(Frame&o){float*C=(float*)bc.getData(),*B=(float*)ba.getData(),*N=(float*)bn.getData(),*O=(float*)bo.getData();std::atomic<int> row{0};
  auto work=[&]{for(int j;(j=row++)<Hh;)for(int i=0;i<W;i++){int k=j*W+i;V c(0),a(0),n(0);unsigned sd=hash32(k+77);float px=randf(k*7+1),py=randf(k*7+2);
   for(int s=0;s<spp;s++){int dm=0;auto rn=[&]{static const float g[8]={.8191725f,.6710436f,.5497005f,.4503f,.36887f,.302169f,.6180340f,.7548777f};int q=dm++;return frac(randf(sd+q*131)+s*g[q&7]);};
    float x=i+frac(px+s*.7548777f),y=j+frac(py+s*.5698403f);
    float th=tanHalf();V dir=cam.n+cam.u*((x/W-.5f)*2*th)-cam.v*((y-Hh*.5f)/W*2*th);V fp=cam.p+dir*cam.fd;float an=TAU*rn(),r=sqrt(rn())*cam.ap;V or_=cam.p+cam.u*(cos(an)*r)+cam.v*(sin(an)*r);dir=unit(fp-or_);
    V al,nn;V q=radiance(or_,dir,rn,al,nn);q=vmin(q,V(12));c+=q;a+=al;n+=nn;}
   float q=1.f/spp;c*=q;a*=q;n*=q;float*pc=C+3*k,*pa=B+3*k,*pn=N+3*k;pc[0]=c.x;pc[1]=c.y;pc[2]=c.z;pa[0]=sat(a.x);pa[1]=sat(a.y);pa[2]=sat(a.z);pn[0]=n.x;pn[1]=n.y;pn[2]=n.z;}};
  std::thread t1(work);work();t1.join();fl.execute();const char*e;if(od.getError(e)!=oidn::Error::None)fprintf(stderr,"oidn %s\n",e);for(int k=0;k<W*Hh;k++)o.px[k]=V(O[3*k],O[3*k+1],O[3*k+2]);}
 float tanHalf()const{return .5f/cam.f;}
};
inline void grade(Frame&f,float expo,float vig=.55f){Frame b=f.half().half();b.blur(max(1,f.w/180),3);auto tone=[](float x){x=max(0.f,x);x=x<.5f?x:.5f+.5f*(1-expf(-(x-.5f)/.5f));return pow(x,1/2.2f);};
 for(int j=0;j<f.h;j++)for(int i=0;i<f.w;i++){V c=f(i,j)*expo+b.sample(i*.25f,j*.25f)*(.07f*expo);float r=sq((i+.5f)/f.w-.5f)*1.1f+sq((j+.5f)/f.h-.5f);c*=1-vig*r;float l=lum(c);c=mix(V(l),c,1.04f);f(i,j)=V(tone(c.x),tone(c.y),tone(c.z));}}
