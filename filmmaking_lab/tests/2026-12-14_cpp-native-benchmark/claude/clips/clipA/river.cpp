// WHY? Filmmaking Lab · Clip A · "River valley at sunrise"
// Built on the C++ 3D Styles engine of #615 "Aerial wildlife tracking" (lens.hpp rasteriser, canopy
// building, layered receding ranges, range haze) with the paired-lens water reflection of #503
// "Wet streets at night". Original work Copyright (c) 2026 petergpt and contributors, MIT (see LICENSE).
// WHY? changes: new meandering river valley height field, sunrise sky and sun, shadow-mapped trees,
// valley fog layers, mirror-camera reflections with ripples and glitter, clip plane in lens.hpp,
// slow drone move downstream into the sun, 9:16 framing.
// Usage: ./river W H FIRST COUNT > rgb24 frames (24 fps; 192 frames = 8 s)
#include "flight.hpp"
static const V SUN=unit(V(-.10f,.12f,-1.f));
static const float WATER_Y=-18.f;
enum{GROUND=40,RIVERBANK,RANGE};
static float cen(float z){return 9.f*sin(.031f*z+.4f)+4.f*sin(.083f*z+1.3f);}
static float riverW(float z){return 6.2f+1.4f*sin(.05f*z);}
static float terrain(float x,float z){
 float dc=abs(x-cen(z));
 float w=riverW(z);
 float bed=WATER_Y-1.2f*ss(w,0.f,dc);
 float flood=WATER_Y+.35f+.25f*fbm(x*.09f,z*.09f,3);
 float hills=11.f*ss(w+6.f,w+60.f,dc)+16.f*ss(w+40.f,w+120.f,dc);
 hills*=.75f+.5f*fbm(x*.012f+3.f,z*.012f,4);
 hills+=3.f*fbm(x*.05f,z*.05f,4)*ss(w+4.f,w+20.f,dc);
 float y=dc<w?bed:mix(flood,flood+hills,ss(w,w+8.f,dc));
 return mix(bed,y,ss(w-.6f,w+.6f,dc));
}
struct Cam{V from,at;float width;};
static Cam camera(float t){
 float u=ss(-1.f,9.f,t);
 float z=mix(30.f,-6.f,u);
 V from(cen(z)*.85f+cen(z-12.f)*.15f-2.2f*u,-15.4f+5.2f*u*u,z);
 float zt=z-80.f;
 V at(cen(z-35.f)*.6f+cen(zt)*.4f,-21.5f+1.f*u,zt);
 return {from,at,mix(58.f,64.f,u)};
}
static V skyCol(V d,float t){
 float y=d.y,sd=sat(dot(d,SUN));
 V c=mix(col(0xffc48e),col(0xf1aeb0),ss(.0f,.1f,y));
 c=mix(c,col(0x7c9cc8),ss(.06f,.3f,y));
 c=mix(c,col(0x46679f),ss(.28f,.7f,y));
 c+=V(1.3f,.8f,.38f)*powf(sd,12.f)*.6f+V(1.f,.55f,.25f)*powf(sd,120.f)*.8f;
 c+=V(6.f,4.4f,2.6f)*ss(.99962f,.99988f,sd);
 float cl=fbm(d.x*5.f+.015f*t,y*16.f,5);
 float band=ss(.15f,.75f,cl)*ss(.02f,.07f,y)*ss(.45f,.15f,y);
 float wisp=ss(.3f,.9f,fbm(d.x*2.2f/max(.08f,y+.1f),y*3.f+.01f*t,5))*ss(.1f,.25f,y)*ss(.75f,.3f,y);
 V cloudCol=mix(col(0x9a7088),col(0xffd2a0),powf(sd,4.f)*.8f+.2f);
 c=mix(c,cloudCol,band*.6f+wisp*.45f);
 return c;
}
struct Valley{
 Stage&S;float t;RNG rng{90210};
 void ranges(){
  bool c=S.cast;S.cast=false;
  for(int i=0;i<5;++i){
   S.mesh(260,10,[&](float u,float v){
    float x=(u-.5f)*900.f;
    float z=-260.f-i*95.f-30.f*v;
    float y=WATER_Y+12.f+11.f*i+(13.f+5.f*i)*fbm(.012f*x+7*i,1.3f*i,5)-40.f*v;
    return Point{V(x,y,z),col(0x26412c),V(float(i),0,0),RANGE};
   });
  }
  S.cast=c;
 }
 void ground(){
  S.mesh(300,330,[&](float u,float v){
   float z=mix(-280.f,46.f,v);
   float x=cen(z)+(u-.5f)*420.f*(.35f+.65f*(1-v));
   float y=terrain(x,z);
   float dc=abs(x-cen(z))-riverW(z);
   return Point{V(x,y,z),col(0x4c6a2c),V(dc,0,0),dc<1.5f?RIVERBANK:GROUND};
  });
 }
 void tree(V p,float s,bool conifer){
  V e=S.eye.scan(p);float pad=s*4.f*S.eye.f/max(.01f,e.z);
  V shade=mix(col(0x1d3f22),col(0x4f6e2a),rng.r());float r2=rng.r();
  V off[12];V rad[12];float tint[12];
  for(int j=0;j<12;++j){off[j]=rng.v();rad[j]=V(rng.span(.55f,.85f));tint[j]=rng.span(.75f,1.2f);}
  bool vis=!(e.z<-4*s||e.x<-pad||e.x>S.w+pad||e.y<-pad||e.y>S.h+pad);
  // Trees outside the frame still cast shadows if they are near the camera's ground footprint.
  if(!vis&&(e.z<-30.f||e.z>220.f))return;
  S.pipe(2,5,[&](float u){return Point{p+Y*(s*u),col(0x2a2018),V(.12f*s),BARK};});
  if(conifer){
   for(int j=0;j<8;++j){
    float b=s*(.3f+.24f*j),rd=s*(.62f-.068f*j);
    S.mesh(18,3,[&](float u,float v){
     float a=u*TAU;V n(cos(a),.55f,sin(a));
     float jag=.22f*noise(a*9+r2*40,j*3.f+v)+.12f*sin(a*13.f+j);
     V q=p+Y*(b+v*s*.42f-.12f*s*(1-v))+V(cos(a),0,sin(a))*rd*(1-v)*(1+jag);
     return Point{q,shade*.8f,unit(n),TREE};
    });
   }
  }else{
   for(int j=0;j<12;++j){
    V h=p+Y*s*1.f+off[j]*V(.7f,.5f,.65f)*s;V r=V(.55f,.45f,.55f)*rad[j]*s;
    V c=shade*tint[j];
    S.mesh(16,10,[&](float u,float v){
     float a=u*TAU,b=(v-.5f)*PI;V n(cos(a)*cos(b),sin(b),sin(a)*cos(b));
     return Point{h+n*r*(1+.3f*noise3(n*4.2f+p)+.22f*noise3(n*12.f+p)+.12f*noise3(n*27.f+p)),c,n,TREE};
    });
   }
  }
 }
 void forest(){
  for(int i=0;i<7000;++i){
   float z=rng.span(-260.f,40.f),side=rng.r()<.5f?-1.f:1.f;
   float dc=riverW(z)+2.0f+powf(rng.r(),2.2f)*170.f;
   float x=cen(z)+side*dc;
   float dens=fbm(x*.03f,z*.03f,3);
   float s=rng.span(1.3f,3.4f)*(1+.012f*dc);bool con=rng.r()<.55f;
   float keep=rng.r();
   if(dens+.25f<keep*.9f)continue;
   tree(V(x,terrain(x,z)-.2f,z),s,con);
  }
 }
 void build(){ranges();ground();forest();}
};
struct Look{
 float t;
 V paint(const Stage&St,int k,V p,V N,V E,Film a)const{
  float d=St.z[k];V c=a.c;
  float lit=St.shade(p,.12f,1.5f);
  float nl=sat(dot(N,SUN));
  float back=powf(1-sat(dot(N,E)),3.f)*sat(dot(-E,SUN));
  if(a.tag==RANGE){
   float i=a.s.x;
   V far=mix(col(0x8e7f98),col(0xd8b6aa),ss(0.f,4.f,i));
   float mistBase=fbm(p.x*.02f+.02f*t,i*3.f,3);
   V cc=mix(far,col(0xffd8b0),.25f*powf(sat(dot(-E,SUN)),2.f));
   float low=ss(WATER_Y+28.f+6.f*i,WATER_Y+6.f+4.f*i+6.f*mistBase,p.y);
   return mix(cc*(.82f+.06f*i),col(0xf3d6c4),low*.85f);
  }
  if(a.tag==GROUND||a.tag==RIVERBANK){
   float f=fbm(p.x*.21f,p.z*.21f,4),g=fbm(p.x*1.3f,p.z*1.3f,3);
   c=mix(col(0x3e5a25),col(0x7a7a3a),ss(-.3f,.8f,f))*(.8f+.25f*g);
   c=mix(c,col(0x3b3326),ss(1.4f,.2f,a.s.x)*.75f);
   c=mix(c,col(0x24371a),ss(1.f,6.f,a.s.x)*ss(10.f,4.f,a.s.x)*.6f);   // reeds and wet grass
   c=mix(c,col(0x5d6b3e),ss(.6f,.95f,N.y)*.2f);
  }
  float ao=1.f;
  if(a.tag==TREE){float f=fbm3(p*V(3.f,4.f,3.f),3),g=fbm3(p*7.f,2);c*=.65f+.45f*f+.25f*g;ao=1-.75f*St.occlusion(k,N,.9f);}
  if(a.tag==BARK)c=col(0x2a2018);
  V sky=V(.15f,.16f,.23f)*(.6f+.4f*N.y);
  V sun=V(1.75f,1.08f,.58f)*nl*lit;
  V rim=V(1.3f,.75f,.38f)*back*(.4f+.6f*lit)*(a.tag==TREE?1.4f:.6f);
  V trans=a.tag==TREE?V(.55f,.6f,.12f)*powf(sat(dot(-E,SUN)),3.f)*sat(-dot(N,SUN)+.3f)*lit:V(0);
  c=(c*(sky+sun)+c*rim*1.5f)*ao+c*trans;
  return air(c,p,E,d);
 }
 V air(V c,V p,V E,float d)const{
  float toward=powf(sat(dot(-E,SUN)),2.5f);
  V haze=mix(col(0xa5a2bd),col(0xffcf9c),toward);
  float ext=.92f*(1-expf(-max(0.f,d-12.f)*.0058f));
  float drift=fbm(.035f*p.x+.05f*t,.03f*p.z,4);
  float top=WATER_Y+2.6f+3.2f*drift+2.f*fbm(.09f*p.x-.04f*t,.08f*p.z,3);
  float fog=ss(top,WATER_Y-.2f,p.y)*ss(22.f,110.f,d)*(.55f+.45f*sat(drift+.5f));
  V fogCol=mix(col(0xdccbd0),col(0xffe2bc),.35f+.65f*toward);
  V o=mix(c,haze,ext);
  o=mix(o,fogCol,fog*.62f);
  float slant=p.x+.35f*p.y-.05f*p.z;
  float beam=.06f*bell(slant,-30.f,8.f)+.05f*bell(slant,6.f,5.f)+.04f*bell(slant,40.f,9.f);
  o+=V(1.f,.72f,.4f)*beam*ss(20.f,120.f,d)*toward*1.6f;
  return o;
 }
};
static void setup(Stage&S,float t,bool mirror){
 Cam c=camera(t);
 if(mirror){c.from.y=2*WATER_Y-c.from.y;c.at.y=2*WATER_Y-c.at.y;S.clipOn=true;S.clipY=WATER_Y;}
 S.aim(c.from,c.at,c.width);
 S.light(SUN,V(c.from.x,WATER_Y,c.from.z-95.f),260.f,mirror?1024:2048);
}
int main(int argc,char**argv){
 if(argc!=5)return 1;
 initNoise();
 int w=atoi(argv[1]),h=atoi(argv[2]),f=atoi(argv[3]),count=atoi(argv[4]);
 for(int i=0;i<count;++i){
  float t=(f+i)/24.f;Look L{t};
  Stage M(w/2,h/2,1);setup(M,t,true);Valley mv{M,t};mv.build();
  M.resolve([&](int k,V p,V N,V E,Film a){return L.paint(M,k,p,N,E,a);},[&](V d){return skyCol(d,t);});
  Frame refl=M.image;refl.blur(1,1);
  Stage S(w,h,2);setup(S,t,false);Valley v{S,t};v.build();
  S.resolve([&](int k,V p,V N,V E,Film a){
   if(p.y>WATER_Y+.005f)return L.paint(S,k,p,N,E,a);
   {V o=S.eye.p;float s=(WATER_Y-o.y)/min(-1e-4f,p.y-o.y);p=o+(p-o)*s;}   // true water-surface hit
   float d=length(p-S.eye.p);
   float r1=fbm(p.x*.7f,p.z*.28f+1.1f*t,4),r2=fbm(p.x*.25f+4.f,p.z*.1f+.4f*t,3);
   V Nw=unit(V(.06f*r1+.03f*r2,1.f,.1f*r1-.04f*r2));
   V q=M.eye.scan(V(p.x,WATER_Y,p.z));
   float k2=1.f/max(1.f,d*.05f);
   float sc=M.w/540.f;
   V mir=q.z>.01f?refl.sample(q.x+Nw.x*150.f*k2*sc,q.y+Nw.z*260.f*k2*sc):skyCol(reflect(-E,Nw),t);
   float F=.04f+.96f*powf(1-sat(dot(E,Nw)),5.f);
   V body=col(0x1b3a3a)*.5f;
   V c=mix(body,mir,clip(.5f+F,0,.92f));
   float glint=powf(sat(dot(reflect(-E,Nw),SUN)),300.f);
   float spark=ss(.5f,.95f,fbm(p.x*2.6f,p.z*1.1f+2.6f*t,2));
   c+=V(5.f,3.4f,1.8f)*glint*(.25f+1.8f*spark)*S.shade(p,.12f,1.f);
   return L.air(c,p,E,d);
  },[&](V d){return skyCol(d,t);});
  S.print(0,0,14,.18f,.010f,.40f,1.05f).write(.0039f,f+i);
 }
 return 0;
}
