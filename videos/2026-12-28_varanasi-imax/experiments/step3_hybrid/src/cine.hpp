// WHY? cinema renderer (Step 3 hybrid copy; adds a shadow-catcher material whose result goes to the AOV file)
// Step 2B experimental copy: path tracing on Embree + Open Image Denoise.
// Adds: per-triangle groups and an AOV file (sky fraction, depth, king and army coverage), lamellar armour,
// an embroidered cape material, hair, hammered bronze and layered rock strata.
// Sun and painted sky with height haze, textured rectangular emitters (cinema screens, LED walls, monitors)
// with next-event estimation, point lights, two-sided cloth, bronze metal, velvet.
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
enum Kind{MATTE,METAL,CLOTH,GLOW,SCREEN,SKIN,ROCK,GROUND,VELVET,LAMEL,CAPE,HAIR,STEEL,CATCH,HOLD};
struct DM{V c;int k;int tex;float e;};
struct DT{unsigned a,b,c;unsigned m;unsigned g;};
struct Xf{V o,x,y,z;Xf(V p=V(0),float yaw=0,float pitch=0,float roll=0,float s=1){
  float cy=cos(yaw),sy=sin(yaw),cp=cos(pitch),sp=sin(pitch),cr=cos(roll),sr=sin(roll);o=p;
  auto f=[&](V v){v=V(v.x,v.y*cr-v.z*sr,v.y*sr+v.z*cr);v=V(v.x*cp-v.y*sp,v.x*sp+v.y*cp,v.z);return V(v.x*cy+v.z*sy,v.y,-v.x*sy+v.z*cy)*s;};x=f(X);y=f(Y);z=f(Z);}
 V operator()(V p)const{return o+x*p.x+y*p.y+z*p.z;}V d(V p)const{return x*p.x+y*p.y+z*p.z;}};   // local x = forward
struct Mesh{
 vector<V> p,n,q;vector<DT> t;vector<DM> m;Xf T;unsigned grp=0;
 unsigned mat(V c,int k=MATTE,int tex=-1,float e=0){for(size_t i=0;i<m.size();i++)if(m[i].k==k&&m[i].tex==tex&&m[i].e==e&&norm2(m[i].c-c)<1e-9f)return i;m.push_back({c,k,tex,e});return m.size()-1;}
 unsigned v(V l,V nn=V(0)){p.push_back(T(l));n.push_back(norm2(nn)>0?unit(T.d(nn)):V(0));q.push_back(l);return p.size()-1;}
 unsigned vuv(V l,float u,float w){p.push_back(T(l));n.push_back(V(0));q.push_back(V(u,w,0));return p.size()-1;}
 void tri(unsigned a,unsigned b,unsigned c,unsigned mt){t.push_back({a,b,c,mt,grp});}
 void quad(V a,V b,V c,V d,unsigned mt){unsigned i=v(a),j=v(b),k=v(c),l=v(d);tri(i,j,k,mt);tri(i,k,l,mt);}
 void quadUV(V bl,V br,V tr,V tl,unsigned mt){unsigned i=vuv(bl,0,1),j=vuv(br,1,1),k=vuv(tr,1,0),l=vuv(tl,0,0);tri(i,j,k,mt);tri(i,k,l,mt);}   // texture v=0 is the top row
 void box(V c,V h,unsigned mt){V e[8];for(int i=0;i<8;i++)e[i]=c+V(i&1?h.x:-h.x,i&2?h.y:-h.y,i&4?h.z:-h.z);
  static const int f[6][4]={{0,1,3,2},{4,6,7,5},{0,2,6,4},{1,5,7,3},{0,4,5,1},{2,3,7,6}};for(auto&k:f)quad(e[k[0]],e[k[1]],e[k[2]],e[k[3]],mt);}
 void tube(V a,V b,float r0,float r1,unsigned mt,int s=8,bool cap=true){V d=unit(b-a),u=unit(cross(d,abs(d.y)<.9f?Y:X)),w=cross(d,u);unsigned st=p.size();
  for(int i=0;i<s;i++){float an=TAU*i/s;V r=u*cos(an)+w*sin(an);v(a+r*r0,r);v(b+r*r1,r);}
  for(int i=0;i<s;i++){unsigned k=st+2*i,l=st+2*((i+1)%s);tri(k,l,l+1,mt);tri(k,l+1,k+1,mt);}
  if(cap&&r1>0){unsigned c=v(b,d),e=p.size();for(int i=0;i<s;i++){float an=TAU*i/s;v(b+(u*cos(an)+w*sin(an))*r1,d);}for(int i=0;i<s;i++)tri(c,e+i,e+(i+1)%s,mt);}}
 void blob(V c,V r,unsigned mt,int seed,float rough,int nu=8,int nv=5){unsigned st=p.size();
  for(int j=0;j<=nv;j++)for(int i=0;i<nu;i++){float a=TAU*(i+.5f*(j&1))/nu,b=PI*j/nv;V d(cos(a)*sin(b),cos(b),sin(a)*sin(b));float k=1+rough*noise3(d*1.7f+V(seed*3.1f,seed*1.7f,seed*.7f));v(c+d*r*k,rough>.35f?V(0):d/r);}
  for(int j=0;j<nv;j++)for(int i=0;i<nu;i++){unsigned a=st+j*nu+i,b=st+j*nu+(i+1)%nu,c2=a+nu,d2=b+nu;tri(a,b,d2,mt);tri(a,d2,c2,mt);}}
 void rock(V c,V r,unsigned mt,int seed,int nu=48,int nv=28,float amp=.38f){unsigned st=p.size();vector<V> P;
  for(int j=0;j<=nv;j++)for(int i=0;i<nu;i++){float a=TAU*i/nu,b=PI*j/nv;V d(cos(a)*sin(b),cos(b),sin(a)*sin(b));V o(seed*3.1f,seed*1.7f,seed*.7f);
   float k=1+amp*fbm3(d*1.25f+o,4)+.10f*fbm3(d*4.5f+o,3);float flat=d.y>.55f?mix(1.f,.82f,ss(.55f,.9f,d.y)):1;P.push_back(c+V(d.x*r.x,d.y*r.y*flat,d.z*r.z)*k);}
  vector<V> N(P.size(),V(0));auto F=[&](int a,int b,int c2){V n=cross(P[b]-P[a],P[c2]-P[a]);N[a]+=n;N[b]+=n;N[c2]+=n;};
  for(int j=0;j<nv;j++)for(int i=0;i<nu;i++){int a=j*nu+i,b=j*nu+(i+1)%nu,c2=a+nu,d2=b+nu;F(a,d2,b);F(a,c2,d2);}
  for(size_t i=0;i<P.size();i++){p.push_back(T(P[i]));n.push_back(unit(T.d(-N[i])));q.push_back(P[i]);}
  for(int j=0;j<nv;j++)for(int i=0;i<nu;i++){unsigned a=st+j*nu+i,b=st+j*nu+(i+1)%nu,c2=a+nu,d2=b+nu;tri(a,b,d2,mt);tri(a,d2,c2,mt);}}
 template<class F>void sheet(int nu,int nv,F f,unsigned mt){unsigned st=p.size();for(int j=0;j<=nv;j++)for(int i=0;i<=nu;i++){float u=i/float(nu),w=j/float(nv),e=.5f/max(nu,nv);
   V du=f(min(u+e,1.f),w)-f(max(u-e,0.f),w),dw=f(u,min(w+e,1.f))-f(u,max(w-e,0.f));v(f(u,w),cross(du,dw));}
  for(int j=0;j<nv;j++)for(int i=0;i<nu;i++){unsigned a=st+j*(nu+1)+i;tri(a,a+1,a+nu+2,mt);tri(a,a+nu+2,a+nu+1,mt);}}
 template<class F>void sheetUV(int nu,int nv,F f,unsigned mt){unsigned st=p.size();for(int j=0;j<=nv;j++)for(int i=0;i<=nu;i++){float u=i/float(nu),w=j/float(nv),e=.5f/max(nu,nv);
   V du=f(min(u+e,1.f),w)-f(max(u-e,0.f),w),dw=f(u,min(w+e,1.f))-f(u,max(w-e,0.f));V nn=cross(du,dw);p.push_back(T(f(u,w)));n.push_back(norm2(nn)>0?unit(T.d(nn)):V(0));q.push_back(V(u,w,0));}
  for(int j=0;j<nv;j++)for(int i=0;i<nu;i++){unsigned a=st+j*(nu+1)+i;tri(a,a+1,a+nu+2,mt);tri(a,a+nu+2,a+nu+1,mt);}}
 void blade(V base,V dir,V side,float len,float w,float th,unsigned mt,int n=8){V d=unit(dir),sd=unit(side-d*dot(side,d)),tt=cross(d,sd);unsigned st=p.size();
  for(int i=0;i<=n;i++){float a=i/float(n);float ww=i==n?0:w*(1-.22f*a)*(a>.82f?(1-a)/.18f:1),th2=i==n?0:th;V c=base+d*(len*a);v(c+sd*ww);v(c+tt*th2);v(c-sd*ww);v(c-tt*th2);}
  for(int i=0;i<n;i++)for(int k=0;k<4;k++){unsigned a=st+i*4+k,b=st+i*4+(k+1)%4;tri(a,b,b+4,mt);tri(a,b+4,a+4,mt);}}
 template<class F>void grid(int nx,int nz,float x0,float x1,float z0,float z1,F f,unsigned mt){unsigned st=p.size();
  for(int j=0;j<=nz;j++)for(int i=0;i<=nx;i++){float x=mix(x0,x1,i/float(nx)),z=mix(z0,z1,j/float(nz));float y=f(x,z);float e=.6f*(x1-x0)/nx;V nn(f(x-e,z)-f(x+e,z),2*e,f(x,z-e)-f(x,z+e));v(V(x,y,z),nn);}
  for(int j=0;j<nz;j++)for(int i=0;i<nx;i++){unsigned a=st+j*(nx+1)+i;tri(a,a+1,a+nx+2,mt);tri(a,a+nx+2,a+nx+1,mt);}}
};
struct Tex{int w=0,h=0;vector<V> px;
 V at(float u,float v)const{if(!w)return V(1);float x=clip(u*w-.5f,0,w-1.f),y=clip(v*h-.5f,0,h-1.f);int x0=x,y0=y,x1=min(x0+1,w-1),y1=min(y0+1,h-1);float fx=x-x0,fy=y-y0;
  return mix(mix(px[size_t(y0)*w+x0],px[size_t(y0)*w+x1],fx),mix(px[size_t(y1)*w+x0],px[size_t(y1)*w+x1],fx),fy);}};
inline Tex loadPPM(const char*fn){Tex t;FILE*f=fopen(fn,"rb");if(!f){fprintf(stderr,"missing texture %s\n",fn);exit(3);}char mg[3]={0};int mx=0;
 if(fscanf(f,"%2s %d %d %d",mg,&t.w,&t.h,&mx)!=4){fprintf(stderr,"bad ppm %s\n",fn);exit(3);}fgetc(f);vector<unsigned char> b(size_t(t.w)*t.h*3);if(fread(b.data(),1,b.size(),f)!=b.size()){fprintf(stderr,"short ppm\n");exit(3);}fclose(f);
 float lut[256];for(int i=0;i<256;i++)lut[i]=pow(i/255.f,2.2f);t.px.resize(size_t(t.w)*t.h);for(size_t i=0;i<t.px.size();i++)t.px[i]=V(lut[b[3*i]],lut[b[3*i+1]],lut[b[3*i+2]]);return t;}
struct RectL{V o,a,b,n;int tex;V c;float k,area;};      // point = o + a*u + b*v; o = top-left, a = to top-right, b = to bottom-left
inline RectL rectL(V tl,V tr,V bl,int tex,V c,float k){RectL r;r.o=tl;r.a=tr-tl;r.b=bl-tl;r.n=unit(cross(r.a,r.b));r.tex=tex;r.c=c;r.k=k;r.area=length(cross(r.a,r.b));return r;}
struct PL{V p,c;};
struct Env{bool sky=false;V sun=V(0,1,0),sunC=V(0);float sunR=.012f,skyK=1;std::function<V(V)> skyF;float hazeK=0,hazeHs=1e9f,hazeY0=0;std::function<V(V)> hazeF;V amb=V(0);float dustK=0,dustHs=6,dustY0=0;V dustC=V(0);};
struct Renderer{
 int W,Hh,spp;RTCDevice dev;RTCScene sc=nullptr;Mesh*M=nullptr;Env E;vector<RectL> rl;vector<PL> pl;vector<Tex> tx;
 V cp,cn,cu,cv;float tanH=.5f;float clampV=24;float cyOff=0;
 Renderer(int w,int h,int s):W(w),Hh(h),spp(s){dev=rtcNewDevice("threads=2");}
 void aim(V from,V at,float hfov,float roll=0){cp=from;cn=unit(at-from);cu=unit(cross(Y,cn));cv=cross(cn,cu);if(roll!=0){V a=cu*cos(roll)+cv*sin(roll);cv=cv*cos(roll)-cu*sin(roll);cu=a;}tanH=tan(hfov*.5f*PI/180);}
 bool project(V p,float&x,float&y)const{V d=p-cp;float z=dot(d,cn);if(z<=0)return false;x=(dot(d,cu)/z/(2*tanH)+.5f)*W;y=Hh*.5f+cyOff-dot(d,cv)/z/(2*tanH)*W;return true;}
 void release(){if(sc){rtcReleaseScene(sc);sc=nullptr;}}
 void build(Mesh&m){release();M=&m;m.p.reserve(m.p.size()+4);sc=rtcNewScene(dev);RTCGeometry g=rtcNewGeometry(dev,RTC_GEOMETRY_TYPE_TRIANGLE);
  rtcSetSharedGeometryBuffer(g,RTC_BUFFER_TYPE_VERTEX,0,RTC_FORMAT_FLOAT3,m.p.data(),0,12,m.p.size());rtcSetSharedGeometryBuffer(g,RTC_BUFFER_TYPE_INDEX,0,RTC_FORMAT_UINT3,m.t.data(),0,sizeof(DT),m.t.size());
  rtcSetGeometryBuildQuality(g,RTC_BUILD_QUALITY_MEDIUM);rtcCommitGeometry(g);rtcAttachGeometry(sc,g);rtcReleaseGeometry(g);rtcCommitScene(sc);fprintf(stderr,"scene: %zu tris\n",m.t.size());}
 struct Hit{bool ok=false;V p,ng,n,q;const DM*m=nullptr;float d=0;unsigned g=0;};
 Hit trace(V o,V d,float tf=1e7f)const{RTCRayHit r;r.ray.org_x=o.x;r.ray.org_y=o.y;r.ray.org_z=o.z;r.ray.dir_x=d.x;r.ray.dir_y=d.y;r.ray.dir_z=d.z;r.ray.tnear=1e-3f;r.ray.tfar=tf;r.ray.time=0;r.ray.mask=1;r.ray.flags=0;r.hit.geomID=RTC_INVALID_GEOMETRY_ID;r.hit.instID[0]=RTC_INVALID_GEOMETRY_ID;
  RTCIntersectArguments a;rtcInitIntersectArguments(&a);rtcIntersect1(sc,&r,&a);Hit h;if(r.hit.geomID==RTC_INVALID_GEOMETRY_ID)return h;h.ok=true;const DT&k=M->t[r.hit.primID];float u=r.hit.u,v=r.hit.v,w=1-u-v;
  h.d=r.ray.tfar;h.p=o+d*h.d;h.ng=unit(V(r.hit.Ng_x,r.hit.Ng_y,r.hit.Ng_z));if(dot(h.ng,d)>0)h.ng=-h.ng;V nn=M->n[k.a]*w+M->n[k.b]*u+M->n[k.c]*v;h.n=norm2(nn)>.1f?unit(nn):h.ng;if(dot(h.n,h.ng)<0)h.n=-h.n;
  h.q=M->q[k.a]*w+M->q[k.b]*u+M->q[k.c]*v;h.m=&M->m[k.m];h.g=k.g;h.p+=h.ng*(2e-3f+h.d*2e-6f);return h;}
 bool occ(V o,V d,float tf)const{RTCRay r;r.org_x=o.x;r.org_y=o.y;r.org_z=o.z;r.dir_x=d.x;r.dir_y=d.y;r.dir_z=d.z;r.tnear=2e-3f;r.tfar=tf;r.time=0;r.mask=1;r.flags=0;RTCOccludedArguments a;rtcInitOccludedArguments(&a);rtcOccluded1(sc,&r,&a);return r.tfar<0;}
 V bump(const Hit&h,float amp,float f)const{float e=.35f/f;auto g=[&](V p){return noise3(p*f)+.5f*noise3(p*(f*2.3f)+V(3,7,1));};float a=g(h.p);V G(g(h.p+X*e)-a,g(h.p+Y*e)-a,g(h.p+Z*e)-a);G=G*(amp/e);V n=unit(h.n-(G-h.n*dot(G,h.n)));return dot(n,h.ng)>.1f?n:h.n;}
 static float strata(float y){return .5f+.5f*sin(y*2.1f+1.7f*noise(y*.37f,1.3f))*.6f+.2f*sin(y*7.3f);}
 void surf(const Hit&h,V&a,V&n)const{V c=h.m->c;n=h.n;switch(h.m->k){
  case ROCK:{V P=h.p;float k=fbm3(P*.35f,4),sr=strata(P.y+1.5f*fbm3(P*.08f,3)),cr=ss(.62f,.7f,abs(noise3(P*V(.9f,.25f,.9f))));
   a=c*(.62f+.34f*k)*(.72f+.5f*sr)*(.88f+.16f*noise3(P*2.7f));a=a*(1-.45f*cr);
   a=mix(a,col(0x5f5e48),.45f*ss(.58f,.78f,noise3(P*.9f+V(5,1,2)))*ss(.35f,.85f,h.n.y));a=mix(a,c*V(1.15f,.82f,.66f),.35f*ss(.3f,.7f,noise3(P*.15f+V(9,2,4))));
   n=bump(h,.55f,3.2f);n=unit(n+V(0,.15f*(sr-.5f),0)*(1-abs(h.n.y)));break;}
  case GROUND:{float k=fbm(h.p.x*.05f,h.p.z*.05f,4),g=noise(h.p.x*.7f,h.p.z*.7f),gr=ss(.2f,.7f,noise(h.p.x*.11f+4,h.p.z*.11f));a=mix(c,c*V(.78f,.70f,.62f),sat(.5f+k))*(.82f+.3f*g);a=mix(a,col(0x5a5a36),.35f*gr*ss(.6f,.95f,h.n.y));n=bump(h,.3f,.6f);
   float st=ss(.82f,.55f,h.n.y);if(st>0){V P=h.p;float sr=strata(P.y*.45f+1.2f*fbm3(P*.05f,3)),kk=fbm3(P*.2f,4),cr=ss(.62f,.7f,abs(noise3(P*V(.4f,.12f,.4f))));
    V ra=c*V(1.05f,.92f,.85f)*(.62f+.34f*kk)*(.7f+.55f*sr)*(1-.4f*cr);a=mix(a,ra,st);n=unit(mix(n,bump(h,.9f,.35f),st)+V(0,.4f*(sr-.5f)*st,0));}break;}
  case CLOTH:a=c*(.9f+.15f*noise3(h.p*4.f));break;
  case HAIR:{float st=noise3(V(h.q.x*40,h.q.y*6,h.q.z*40));a=c*(.7f+.5f*st);break;}
  case METAL:{a=c*(.86f+.22f*noise3(h.p*9.f))*(1-.25f*ss(.55f,.8f,noise3(h.p*3.f+V(2,5,1))));n=bump(h,.05f,22.f);break;}
  case LAMEL:{V q=h.q;float row=q.y/.042f,fr=row-floor(row),ang=atan2(q.z,q.x)*.16f/.03f+.5f*floor(row),fc=ang-floor(ang);
   float edge=ss(.0f,.08f,fr)*ss(1.f,.9f,fr)*ss(0.f,.08f,fc)*ss(1.f,.92f,fc);a=c*(.55f+.55f*edge)*(.9f+.2f*noise3(h.p*12.f));
   float rv=floor(row)*3.1f+floor(ang)*7.7f;a=a*(.88f+.24f*frac(sin(rv)*43758.5f));n=unit(h.n+V(0,-.55f*(fr-.5f),0)+V(0,0,0));n=dot(n,h.ng)>.1f?n:h.n;break;}
  case CAPE:{float u=h.q.x,v=h.q.y;float bd=min(min(u,1-u),1-v);float border=ss(.032f,.022f,bd)+ss(.062f,.054f,bd)*ss(.044f,.052f,bd);
   float X=u*.78f,Yv=v*1.2f,med=0;for(int i=0;i<3;i++)for(int j=0;j<3;j++){float cx=(.2f+.3f*i)*.78f+(j&1?.08f:0),cy=(.28f+.27f*j)*1.2f;float dx=X-cx,dy=Yv-cy,r=sqrt(dx*dx+dy*dy),th=atan2(dy,dx);
     r*=1.35f;float ring=ss(.008f,.004f,abs(r-.075f)),pet=ss(.62f,.8f,cos(8*th+r*20))*ss(.022f,.03f,r)*ss(.064f,.056f,r),dot=ss(.016f,.01f,r),fl=ss(.005f,.002f,abs(r-.1f-.012f*sin(12*th)));med=max(med,max(max(ring,pet),max(dot,fl*.8f)));}
   float vine=ss(.006f,.002f,abs(bd-.09f-.012f*sin((u+v)*70.f)))*ss(.07f,.08f,bd);float m=sat(border+med+vine);
   a=mix(c*(.82f+.3f*noise3(h.p*4.f)),col(0xc0923a),m*.78f);break;}
  case STEEL:a=c;break;
  default:a=c*(1+.05f*noise3(h.p*2.f));}
  a=vmin(vmax(a,V(.004f)),V(.95f));}
 V emis(const Hit&h)const{return (h.m->tex>=0?tx[h.m->tex].at(h.q.x,h.q.y):V(1))*h.m->c*h.m->e;}
 static V cosd(V n,float r1,float r2){V t=unit(cross(n,abs(n.y)<.9f?Y:X)),s=cross(n,t);float a=TAU*r1,r=sqrt(r2);return unit(t*(cos(a)*r)+s*(sin(a)*r)+n*sqrt(max(0.f,1-r2)));}
 template<class R>V direct(V p,V n,V ng,bool two,R&rn)const{V L(0);
  if(E.sunC.x+E.sunC.y+E.sunC.z>0){V u=unit(cross(E.sun,abs(E.sun.y)<.9f?Y:X)),w=cross(u,E.sun);float an=TAU*rn(),r=sqrt(rn())*E.sunR;V d=unit(E.sun+u*(cos(an)*r)+w*(sin(an)*r));float c=dot(n,d);if(two&&c<0)c=-c*.55f;if(c>0&&dot(ng,d)*(two?0:1)>=0&&!occ(p,d,1e7f))L+=E.sunC*c;}
  for(auto&r:rl){float u=rn(),v=rn();V q=r.o+r.a*u+r.b*v;V d=q-p;float d2=norm2(d),dl=sqrt(d2);d=d/dl;float cl=-dot(r.n,d);if(cl<=0)continue;float c=dot(n,d);if(two&&c<0)c=-c*.55f;if(c<=0)continue;
   if(occ(p,d,dl-.03f))continue;V le=(r.tex>=0?tx[r.tex].at(u,v):V(1))*r.c*r.k;L+=le*(c*cl*r.area/(PI*max(d2,.05f)));}
  if(!pl.empty()){int i=min(int(rn()*pl.size()),int(pl.size())-1);const PL&l=pl[i];V d=l.p-p;float d2=norm2(d),dl=sqrt(d2);d=d/dl;float c=dot(n,d);if(two&&c<0)c=-c*.55f;if(c>0&&!occ(p,d,dl-.03f))L+=l.c*(c*pl.size()/max(d2,.3f));}
  return L;}
 static float tau(float K,float Hs,float y0,float oy,float dy,float dist){if(K<=0)return 0;float a=K*expf(-clip((oy-y0)/Hs,-6.f,60.f));float g=dy/Hs;if(abs(g*dist)<1e-4f)return a*dist;return a*(1-expf(-clip(g*dist,-30.f,60.f)))/g;}
 V hz(V c,V d,float dist,float oy)const{if(E.hazeK<=0&&E.dustK<=0)return c;float th=tau(E.hazeK,E.hazeHs,E.hazeY0,oy,d.y,dist),td=tau(E.dustK,E.dustHs,E.dustY0,oy,d.y,dist);float T=expf(-th-td);
  V fc=E.hazeF?E.hazeF(d):V(0);if(td>0)fc=(fc*th+E.dustC*(E.hazeF?E.hazeF(d).x*.0f+1:1)*td)/max(th+td,1e-6f);return c*T+fc*(1-T);}
 template<class R>V shade(const Hit&h,V a,V n,V d,R&rn)const{bool two=h.m->k==CLOTH||h.m->k==CAPE||h.m->k==HAIR;V L=direct(h.p,n,h.ng,two,rn)+E.amb;
  V b=cosd(n,rn(),rn());if(dot(b,h.ng)<0)b=unit(b-h.ng*(2*dot(b,h.ng)));Hit g=trace(h.p,b,600);
  if(!g.ok){if(E.sky)L+=E.skyF(b)*E.skyK;}else if(g.m->k==GLOW)L+=emis(g);else if(g.m->k!=SCREEN){V ga,gn;surf(g,ga,gn);L+=vmin(ga*(direct(g.p,gn,g.ng,g.m->k==CLOTH,rn)+E.amb),V(6));}
  V c=a*L;
  if(h.m->k==VELVET)c+=a*L*(1.4f*pow(1-sat(-dot(d,n)),3.f));
  if(h.m->k==CAPE||h.m->k==HAIR)c+=a*L*(.8f*pow(1-sat(abs(dot(d,n))),3.f));
  if(h.m->k==METAL||h.m->k==SKIN||h.m->k==LAMEL||h.m->k==STEEL){float rough=h.m->k==SKIN?.35f:h.m->k==LAMEL?.26f:h.m->k==STEEL?.1f:.2f;V r=d-n*(2*dot(d,n));V j=cosd(r,rn(),rn()*rough*rough);if(dot(j,h.ng)>0){Hit s=trace(h.p,j,2000);V R_;
    if(!s.ok)R_=E.sky?E.skyF(j)+E.sunC*(18.f*pow(sat(dot(j,E.sun)),200.f)):V(0);else if(s.m->k==GLOW||s.m->k==SCREEN)R_=emis(s);else{V sa,sn;surf(s,sa,sn);R_=sa*(direct(s.p,sn,s.ng,false,rn)+E.amb);}
    if(h.m->k!=SKIN)c=c*.35f+a*R_*1.1f;else{float F=.04f+.96f*pow(1-sat(-dot(d,n)),5.f);c=c*(1-F)+R_*F*.6f;}}}
  return c;}
 template<class R>V radiance(V o,V d,R&rn,V&al,V&nn,float&mk,float&dep,unsigned&grp)const{Hit h=trace(o,d);mk=0;dep=-1;grp=0;
  if(!h.ok){al=V(0);nn=-d;return V(0);}                       // background comes from the plate in compositing
  if(h.m->k==HOLD){al=V(0);nn=-d;dep=-1;grp=0;return V(0);}
  if(h.m->k==CATCH){float sv=0;{V u=unit(cross(E.sun,abs(E.sun.y)<.9f?Y:X)),w=cross(u,E.sun);float an=TAU*rn(),r=sqrt(rn())*E.sunR;V d2=unit(E.sun+u*(cos(an)*r)+w*(sin(an)*r));sv=occ(h.p,d2,1e7f)?0.f:1.f;}
   V b=cosd(h.n,rn(),rn());float ao=occ(h.p,b,1.2f)?0.f:1.f;mk=-(.65f*sv+.35f*ao)-1;dep=-1;grp=0;al=V(.5f);nn=h.n;return V(0);}
  dep=h.d;grp=h.g;
  if(h.m->k==SCREEN||h.m->k==GLOW){V e=emis(h);al=vmin(e,V(1));nn=h.ng;if(h.m->k==SCREEN)mk=1;return hz(e,d,h.d,o.y);}
  V a,n;surf(h,a,n);al=a;nn=n;return hz(shade(h,a,n,d,rn),d,h.d,o.y);}
 void render(const char*out,const char*mout=nullptr){size_t N=size_t(W)*Hh;vector<float> C(N*3),A(N*3),Nn(N*3),MK(N),AX(N*7);std::atomic<int> row{0},done{0};
  auto work=[&]{for(int j;(j=row++)<Hh;){for(int i=0;i<W;i++){size_t k=size_t(j)*W+i;V c(0),a(0),n(0);float mk=0,sk=0,dsum=0,dn=0,gk=0,ga=0,cc=0,cs=0;unsigned sd=hash32(unsigned(k)+77);float px=randf(unsigned(k)*7+1),py=randf(unsigned(k)*7+2);
    for(int s=0;s<spp;s++){int dm=0;auto rn=[&]{static const float g[8]={.8191725f,.6710436f,.5497005f,.4503f,.36887f,.302169f,.6180340f,.7548777f};int q=dm++;return frac(randf(sd+q*131)+s*g[q&7]);};
     float x=i+frac(px+s*.7548777f),y=j+frac(py+s*.5698403f);V dir=unit(cn+cu*((x/W-.5f)*2*tanH)-cv*((y-Hh*.5f-cyOff)/W*2*tanH));V al,nn;float m,dp;unsigned gg;V q=radiance(cp,dir,rn,al,nn,m,dp,gg);q=vmin(vmax(q,V(0)),V(clampV));c+=q;a+=al;n+=nn;if(m<0){cc+=1;cs+=-m-1;}else{mk+=m;if(dp<0)sk+=1;else{dsum+=dp;dn+=1;}}if(gg==1)gk+=1;if(gg==2)ga+=1;}
    float q=1.f/spp;c*=q;a*=q;n*=q;C[3*k]=c.x;C[3*k+1]=c.y;C[3*k+2]=c.z;A[3*k]=sat(a.x);A[3*k+1]=sat(a.y);A[3*k+2]=sat(a.z);Nn[3*k]=n.x;Nn[3*k+1]=n.y;Nn[3*k+2]=n.z;MK[k]=mk*q;AX[7*k]=sk*q;AX[7*k+1]=dn>0?dsum/dn:1e9f;AX[7*k+2]=gk*q;AX[7*k+3]=ga*q;AX[7*k+4]=mk*q;AX[7*k+5]=cc*q;AX[7*k+6]=cc>0?cs/cc:1;}
   int dd=++done;(void)dd;}};
  std::thread t1(work);work();t1.join();
  oidn::DeviceRef od=oidn::newDevice(oidn::DeviceType::CPU);od.set("numThreads",2);od.commit();oidn::BufferRef bc=od.newBuffer(N*12),ba=od.newBuffer(N*12),bn=od.newBuffer(N*12),bo=od.newBuffer(N*12);
  memcpy(bc.getData(),C.data(),N*12);memcpy(ba.getData(),A.data(),N*12);memcpy(bn.getData(),Nn.data(),N*12);
  oidn::FilterRef fl=od.newFilter("RT");fl.setImage("color",bc,oidn::Format::Float3,W,Hh);fl.setImage("albedo",ba,oidn::Format::Float3,W,Hh);fl.setImage("normal",bn,oidn::Format::Float3,W,Hh);fl.setImage("output",bo,oidn::Format::Float3,W,Hh);fl.set("hdr",true);fl.commit();fl.execute();
  const char*e;if(od.getError(e)!=oidn::Error::None)fprintf(stderr,"oidn %s\n",e);
  FILE*f=fopen(out,"wb");fwrite(bo.getData(),1,N*12,f);fclose(f);if(mout&&*mout){FILE*g=fopen(mout,"wb");if(g){fwrite(AX.data(),4,N*7,g);fclose(g);}}}
};
