// WHY? lab: paper pop-up kit. Cardstock primitives (real thickness, cut edges, hinges) + a CPU path tracer.
// Maths/noise come from the existing WHY? C++ engine (scene.hpp). Ray tracing: Intel Embree 4. Denoise: Open Image Denoise 2.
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
struct P2{float x,y;};
struct Mat{V c; float emit=0; int kind=0;};          // kind 0 card, 1 wood table, 2 glow card
struct Tri{unsigned a,b,c; unsigned short m; unsigned char edge,pad;};
using Map=std::function<V(V)>;
struct Mesh{
 vector<V> p,q; vector<Tri> t; vector<Mat> mats; bool first=true; int piece=0;
 void begin(){p.clear();q.clear();t.clear();mats.clear();piece=0;}
 int mat(V c,float e=0,int k=0){mats.push_back({c,e,k});return int(mats.size())-1;}
 unsigned v(const Map&M,V l,V off){p.push_back(M(l));q.push_back(l+off);return p.size()-1;}
 void quad(unsigned a,unsigned b,unsigned c,unsigned d,int m,int e){t.push_back({a,b,c,(unsigned short)m,(unsigned char)e,0});t.push_back({a,c,d,(unsigned short)m,(unsigned char)e,0});}
 // a card: pairs of (lo,hi) outline points in the local xy plane, extruded th along local z. Cut edges are tagged so they show the paper core.
 void card(const Map&M,const vector<std::pair<P2,P2>>&s,float th,int m){
  V off(randf(piece*3+1)*40,randf(piece*3+2)*40,randf(piece*3+3)*9);piece++;
  int n=s.size();float h=th*.5f;vector<unsigned> f[4];
  for(auto&pr:s){f[0].push_back(v(M,V(pr.first.x,pr.first.y,h),off));f[1].push_back(v(M,V(pr.second.x,pr.second.y,h),off));
   f[2].push_back(v(M,V(pr.first.x,pr.first.y,-h),off));f[3].push_back(v(M,V(pr.second.x,pr.second.y,-h),off));}
  for(int i=0;i+1<n;i++){quad(f[0][i],f[0][i+1],f[1][i+1],f[1][i],m,0);quad(f[2][i+1],f[2][i],f[3][i],f[3][i+1],m,0);
   quad(f[1][i],f[1][i+1],f[3][i+1],f[3][i],m,1);quad(f[0][i+1],f[0][i],f[2][i],f[2][i+1],m,1);}
  quad(f[0][0],f[1][0],f[3][0],f[2][0],m,1);quad(f[1][n-1],f[0][n-1],f[2][n-1],f[3][n-1],m,1);
 }
 void rect(const Map&M,float x0,float y0,float x1,float y1,float th,int m,float ycut=1e9){
  vector<std::pair<P2,P2>> s;
  if(ycut>y0&&ycut<y1)s={{{x1,y0},{x0,y0}},{{x1,ycut},{x0,ycut}},{{x1,y1},{x0,y1}}};
  else s={{{x0,y0},{x0,y1}},{{x1,y0},{x1,y1}}};
  card(M,s,th,m);
 }
 // straight bar cut from card, always split where it crosses a horizontal crease
 void bar(const Map&M,P2 a,P2 b,float w,float th,int m,float ycut=1e9){
  float dx=b.x-a.x,dy=b.y-a.y,L=sqrt(dx*dx+dy*dy);float nx=-dy/L*w*.5f,ny=dx/L*w*.5f;
  auto pr=[&](float u){P2 c{a.x+dx*u,a.y+dy*u};return std::pair<P2,P2>{{c.x-nx,c.y-ny},{c.x+nx,c.y+ny}};};
  vector<std::pair<P2,P2>> s{pr(0)};
  if((a.y-ycut)*(b.y-ycut)<0)s.push_back(pr((ycut-a.y)/dy));
  s.push_back(pr(1));card(M,s,th,m);
 }
 template<class F>void blob(const Map&M,int n,float rin,F r,float th,int m){   // polar shape, optional hole
  vector<std::pair<P2,P2>> s;for(int i=0;i<=n;i++){float a=TAU*i/n,c=cos(a),d=sin(a);float R=r(a);s.push_back({{c*rin,d*rin},{c*R,d*R}});}card(M,s,th,m);
 }
 template<class L,class H>void strip(const Map&M,int n,float x0,float x1,L lo,H hi,float th,int m){
  vector<std::pair<P2,P2>> s;for(int i=0;i<=n;i++){float x=mix(x0,x1,i/float(n));s.push_back({{x,lo(x)},{x,hi(x)}});}card(M,s,th,m);
 }
 void box(const Map&M,V a,V b,int m){   // closed box in local space
  rect([&](V p){return M(V(p.x,p.y,b.z+p.z));},a.x,a.y,b.x,b.y,.012f,m);rect([&](V p){return M(V(p.x,p.y,a.z+p.z));},a.x,a.y,b.x,b.y,.012f,m);
  rect([&](V p){return M(V(a.x+p.z,p.y,p.x));},a.z,a.y,b.z,b.y,.012f,m);rect([&](V p){return M(V(b.x+p.z,p.y,p.x));},a.z,a.y,b.z,b.y,.012f,m);
  rect([&](V p){return M(V(p.x,b.y+p.z,p.y));},a.x,a.z,b.x,b.z,.012f,m);
 }
};
struct Camera{V p,n,u,v;float f,ap,fd;
 void aim(V from,V at,float width,float aper,float focus){p=from;n=unit(at-from);u=unit(cross(n,Y));v=cross(u,n);f=length(at-from)/width;ap=aper;fd=focus;}};
struct Light{V dir,u,v;V key;float soft;V at;float pool;};
struct Tracer{
 int W,H,spp;RTCDevice dev;oidn::DeviceRef od;oidn::FilterRef fl,fa;oidn::BufferRef bc,ba,bn,bo,bd;
 Mesh*A=nullptr;RTCScene sc=nullptr;Light L;std::function<V(V)> env;Camera cam;
 Tracer(int w,int h,int s):W(w),H(h),spp(s){dev=rtcNewDevice("threads=2");od=oidn::newDevice(oidn::DeviceType::CPU);od.set("numThreads",2);od.commit();
  size_t n=size_t(W)*H*12;bc=od.newBuffer(n);ba=od.newBuffer(n);bn=od.newBuffer(n);bo=od.newBuffer(n);bd=od.newBuffer(n);
  fl=od.newFilter("RT");fl.setImage("color",bc,oidn::Format::Float3,W,H);fl.setImage("albedo",ba,oidn::Format::Float3,W,H);fl.setImage("normal",bn,oidn::Format::Float3,W,H);
  fl.setImage("output",bo,oidn::Format::Float3,W,H);fl.set("hdr",true);fl.commit();
  fa=od.newFilter("RT");fa.setImage("albedo",ba,oidn::Format::Float3,W,H);fa.setImage("output",bd,oidn::Format::Float3,W,H);fa.commit();}
 void scene(Mesh&a,Mesh&b){   // a, b: same topology at shutter open and close (motion blur)
  A=&a;if(sc)rtcReleaseScene(sc);sc=rtcNewScene(dev);rtcSetSceneBuildQuality(sc,RTC_BUILD_QUALITY_MEDIUM);
  RTCGeometry g=rtcNewGeometry(dev,RTC_GEOMETRY_TYPE_TRIANGLE);rtcSetGeometryTimeStepCount(g,2);
  a.p.reserve(a.p.size()+2);b.p.reserve(b.p.size()+2);
  rtcSetSharedGeometryBuffer(g,RTC_BUFFER_TYPE_VERTEX,0,RTC_FORMAT_FLOAT3,a.p.data(),0,12,a.p.size());
  rtcSetSharedGeometryBuffer(g,RTC_BUFFER_TYPE_VERTEX,1,RTC_FORMAT_FLOAT3,b.p.data(),0,12,a.p.size());
  rtcSetSharedGeometryBuffer(g,RTC_BUFFER_TYPE_INDEX,0,RTC_FORMAT_UINT3,a.t.data(),0,sizeof(Tri),a.t.size());
  rtcCommitGeometry(g);rtcAttachGeometry(sc,g);rtcReleaseGeometry(g);rtcCommitScene(sc);}
 struct Hit{bool ok;V p,n,q;const Mat*m;bool edge;float d;};
 Hit trace(V o,V d,float tm)const{
  RTCRayHit r;r.ray.org_x=o.x;r.ray.org_y=o.y;r.ray.org_z=o.z;r.ray.dir_x=d.x;r.ray.dir_y=d.y;r.ray.dir_z=d.z;r.ray.tnear=1e-4f;r.ray.tfar=1e6;r.ray.time=tm;r.ray.mask=~0u;r.ray.flags=0;
  r.hit.geomID=RTC_INVALID_GEOMETRY_ID;r.hit.instID[0]=RTC_INVALID_GEOMETRY_ID;rtcIntersect1(sc,&r);
  Hit h;h.ok=r.hit.geomID!=RTC_INVALID_GEOMETRY_ID;if(!h.ok)return h;
  const Tri&t=A->t[r.hit.primID];float u=r.hit.u,v=r.hit.v;h.d=r.ray.tfar;h.p=o+d*h.d;h.n=unit(V(r.hit.Ng_x,r.hit.Ng_y,r.hit.Ng_z));if(dot(h.n,d)>0)h.n=-h.n;
  h.q=A->q[t.a]*(1-u-v)+A->q[t.b]*u+A->q[t.c]*v;h.m=&A->mats[t.m];h.edge=t.edge;h.p+=h.n*2e-4f;return h;}
 bool occl(V o,V d,float tm)const{RTCRay r;r.org_x=o.x;r.org_y=o.y;r.org_z=o.z;r.dir_x=d.x;r.dir_y=d.y;r.dir_z=d.z;r.tnear=1e-4f;r.tfar=1e6;r.time=tm;r.mask=~0u;r.flags=0;rtcOccluded1(sc,&r);return r.tfar<0;}
 static float fib(V q){return noise3(q.x*92.f,q.y*30.f,q.z*50.f)*.55f+noise3(q.x*34.f+7,q.y*98.f,q.z*50.f)*.45f;}
 V albedo(const Hit&h)const{
  V c=h.m->c,q=h.q;
  if(h.m->kind==1){   // walnut table top
   float pl=floorf(q.y*.55f),g=fbm(q.x*.35f+pl*9.f,q.y*5.f+pl*3.f,4);c=c*(.8f+.5f*g+.18f*noise(q.x*1.3f,q.y*42.f))*(.85f+.3f*randf(int(pl)+99));
   float e=abs(frac(q.y*.55f)-.5f);if(e>.492f)c=c*.35f;return vmax(c,V(.004f));}
  float big=fbm(q.x*1.1f,q.y*1.1f+q.z,3),sp=noise(q.x*75.f,q.y*75.f);
  c=c*(1.f+.10f*big+.085f*fib(q)-(sp>.80f?.22f*(sp-.8f)*5:0.f));
  if(h.edge)c=mix(c,V(.83f,.79f,.71f),.50f);
  return vmin(vmax(c,V(.01f)),V(.92f));}
 V bump(const Hit&h)const{ if(h.m->kind==1)return h.n;   // fibre relief + slight cockling of the sheet
  V q=h.q;float e=.004f,a=fib(q);V g((fib(q+X*e)-a),(fib(q+Y*e)-a),(fib(q+Z*e)-a));
  float b=.9f*1.f,E=.05f,k=noise3(q*b*1.6f);V G((noise3((q+X*E)*b*1.6f)-k),(noise3((q+Y*E)*b*1.6f)-k),0);
  V w=g*(.0022f/e)+G*(.05f/E);V t=unit(cross(h.n,abs(h.n.y)<.9f?Y:X)),s=cross(h.n,t);
  V n=unit(h.n+t*(w.x+w.z)*1.f+s*w.y);return dot(n,h.n)>.2f?n:h.n;}
 V sun(const Hit&h,V n,float r1,float r2,float tm)const{
  float a=TAU*r1,r=sqrt(r2)*L.soft;V d=unit(L.dir+L.u*(cos(a)*r)+L.v*(sin(a)*r));float c=dot(n,d);if(c<=0||dot(h.n,d)<=0)return 0;
  if(occl(h.p,d,tm))return 0;V q=h.p-L.at;q-=L.dir*dot(q,L.dir);float pool=.28f+.72f*expf(-norm2(q)/sq(L.pool));return L.key*(c*pool);}
 static V cosdir(V n,float r1,float r2){V t=unit(cross(n,abs(n.y)<.9f?Y:X)),s=cross(n,t);float a=TAU*r1,r=sqrt(r2);return unit(t*(cos(a)*r)+s*(sin(a)*r)+n*sqrt(max(0.f,1-r2)));}
 void render(Frame&out){
  float*C=(float*)bc.getData(),*B=(float*)ba.getData(),*N=(float*)bn.getData(),*O=(float*)bo.getData();float*D=(float*)bd.getData();vector<V> glow(W*H);vector<float> var(W*H);
  std::atomic<int> row{0};auto work=[&]{for(int j;(j=row++)<H;)for(int i=0;i<W;i++){
   int k=j*W+i;V c(0),al(0),nn(0),gl(0);float l1=0,l2=0;float px=randf(k*7+1),py=randf(k*7+2);unsigned sd=hash32(k+77);
   for(int s=0;s<spp;s++){
    auto R=[&](int d){static const float g[10]={.8191725f,.6710436f,.5497005f,.4503f,.36887f,.302169f,.24752f,.20276f,.6180340f,.7548777f};return frac(randf(sd+d*131)+s*g[d]);};
    float x=i+frac(px+s*.7548777f),y=j+frac(py+s*.5698403f);float tm=(s+randf(sd+999))/spp;
    V d=cam.n+cam.u*((x-W*.5f)/(cam.f*W))-cam.v*((y-H*.5f)/(cam.f*W));V fp=cam.p+d*cam.fd;
    float a=TAU*R(0),r=sqrt(R(1))*cam.ap;V o=cam.p+cam.u*(cos(a)*r)+cam.v*(sin(a)*r);d=unit(fp-o);
    Hit h=trace(o,d,tm);if(!h.ok){al+=vmin(V(1),V(.030f,.026f,.026f)*(1.1f+d.y*2.2f));c+=V(1);nn+=-d;continue;}
    V ab=albedo(h),n=bump(h);V E=sun(h,n,R(2),R(3),tm);
    V b=cosdir(n,R(4),R(5));if(dot(b,h.n)<0)b=unit(b-h.n*(2*dot(b,h.n)));Hit g=trace(h.p,b,tm);
    if(!g.ok)E+=env(b);else{V ga=albedo(g);V e2=sun(g,g.n,R(6),R(7),tm);
     V b2=cosdir(g.n,R(8),R(9));if(!occl(g.p,b2,tm))e2+=env(b2);else e2+=V(.05f,.04f,.032f);
     V li=ga*e2+g.m->c*g.m->emit;float m=max(li.x,max(li.y,li.z));if(m>3)li*=3/m;E+=li;}
    al+=ab;{float q=lum(ab);l1+=q;l2+=q*q;}c+=E;nn+=n;gl+=h.m->c*h.m->emit;}
   float q=1.f/spp;var[k]=sqrt(max(0.f,l2*q-sq(l1*q)))/(l1*q+.02f);c*=q;al*=q;nn*=q;glow[k]=gl*q;float*pc=C+3*k,*pa=B+3*k,*pn=N+3*k;pc[0]=c.x;pc[1]=c.y;pc[2]=c.z;pa[0]=al.x;pa[1]=al.y;pa[2]=al.z;pn[0]=nn.x;pn[1]=nn.y;pn[2]=nn.z;}};
  std::thread t1(work);work();t1.join();
  fl.execute();fa.execute();   // where a pixel mixes sheets (focus blur, motion, edges) use the filtered textureconst char*e;if(od.getError(e)!=oidn::Error::None)fprintf(stderr,"oidn %s\n",e);
  // light is denoised separately and multiplied by the clean paper texture, so fibres stay sharp
  for(int k=0;k<W*H;k++){float w=ss(.10f,.22f,var[k]);for(int c=0;c<3;c++)B[3*k+c]=mix(B[3*k+c],max(0.f,D[3*k+c]),w);}
  for(int k=0;k<W*H;k++)out.px[k]=V(max(0.f,O[3*k])*B[3*k],max(0.f,O[3*k+1])*B[3*k+1],max(0.f,O[3*k+2])*B[3*k+2])+glow[k];
 }
};
inline void grade(Frame&f,float expo){
 Frame b=f.half().half();b.blur(max(1,f.w/200),3);
 auto tone=[](float x){x=max(0.f,x);x=x<.55f?x:.55f+.45f*(1-expf(-(x-.55f)/.45f));return pow(x,1/2.2f);};
 for(int j=0;j<f.h;j++)for(int i=0;i<f.w;i++){V c=f(i,j)*expo+b.sample(i*.25f,j*.25f)*(.05f*expo);
  float r=sq((i+.5f)/f.w-.5f)*1.2f+sq((j+.5f)/f.h-.5f);c*=1-.75f*r;f(i,j)=V(tone(c.x),tone(c.y),tone(c.z));}
}
