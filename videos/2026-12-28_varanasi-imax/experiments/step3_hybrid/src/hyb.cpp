// Step 3 hybrid motion test: renders the 3D elements of every frame in ONE process, reusing the static mesh and the army
// mesh whenever the army is not moving. Usage:
//   hyb frames W H spp first last outdir     (writes f%03d.raw + f%03d_ax.raw, prints per-frame timings)
//   hyb th W H spp out.raw aux.raw screen.ppm (theatre plate whose 26 m screen spans the full width)
#include "hybrid.hpp"
#include "theatre.hpp"
#include <string>
#include <chrono>
using clk=std::chrono::steady_clock;static double secs(clk::time_point a,clk::time_point b){return std::chrono::duration<double>(b-a).count();}
const float FPS=12;
// timeline (s): voice line 8 starts 0.25 | raise 0.95-2.2 with anticipation and settle | silence | open 3.70-4.40 | army from 4.35
float upAt(float t){float s=(t-.95f)/1.25f;if(s<0)return -.035f*ss(.6f,.95f,t);if(s>1){float k=t-2.2f;return 1+.035f*exp(-k*5.f)*sin(k*11.f);}
 float e=s*s*s*(s*(6*s-15)+10);return e+.06f*sin(PI*s)*s*s;}
int main(int argc,char**argv){initNoise();std::string mode=argv[1];int W=atoi(argv[2]),Hh=atoi(argv[3]),spp=atoi(argv[4]);
 if(mode=="th"){Renderer R(W,Hh,spp);R.tx.push_back(loadPPM(argv[7]));Mesh m;float k=3.f,D=17.377f,cy=75.5f;th::warm=true;V cam(0,5.2f,-D);th::build(m,th::SIT,k,cam);th::lights(R,k);
  R.aim(cam,cam+V(0,0,1),73.6f);R.cyOff=cy*Hh/1920.f;R.clampV=40;R.build(m);R.render(argv[5],argv[6]);return 0;}
 int f0=atoi(argv[5]),f1=atoi(argv[6]);std::string od=argv[7];
 auto T0=clk::now();Renderer R(W,Hh,spp);hy::aim(R);hy::setup(R);Mesh base;hy::Mats M=hy::mats(base);hy::buildStatic(base,R,M);auto T1=clk::now();
 fprintf(stderr,"STATIC %zu tris, %.2f s\n",base.t.size(),secs(T0,T1));
 Mesh army;float lastKey=-99;double tb=0,tr=0,ta_=0;
 for(int i=f0;i<f1;i++){float t=i/FPS,ta=t-4.35f;auto a=clk::now();
  float key=ta<=0?-1:(ta>1.6f?1.6f:ta);bool rebuilt=false;hy::Stats st;
  if(key!=lastKey){army=Mesh();army.m=base.m;st=hy::buildArmy(army,R,M,ta);lastKey=key;rebuilt=true;}
  Mesh f=base;hy::append(f,army);int ns=hy::buildStandards(f,R,M,ta,t);king3(f,hy::KING,-PI/2+.06f,upAt(t),t,M.km);
  auto b=clk::now();R.build(f);auto c=clk::now();char o[512],x[512];snprintf(o,512,"%s/f%03d.raw",od.c_str(),i);snprintf(x,512,"%s/f%03d_ax.raw",od.c_str(),i);R.render(o,x);auto d=clk::now();
  tb+=secs(a,b);ta_+=secs(b,c);tr+=secs(c,d);
  fprintf(stderr,"FRAME %d t=%.3f up=%.3f mesh %.2fs%s bvh %.2fs trace+denoise %.2fs tris %zu standards %d%s\n",i,t,upAt(t),secs(a,b),rebuilt?" (army rebuilt)":"",secs(b,c),secs(c,d),f.t.size(),ns,
   rebuilt?(" friendly "+std::to_string(st.friendly)+" swapped "+std::to_string(st.swapped)+" skipped "+std::to_string(st.skipped)).c_str():"");
  {float x0,y0,x1,y1;R.project(hy::KING,x0,y0);R.project(hy::KING+V(0,1.8f,0),x1,y1);if(i==f0)fprintf(stderr,"PROJ king_feet %.2f %.2f head_top %.2f %.2f\n",x0,y0,x1,y1);}}
 fprintf(stderr,"TOTAL static %.2f mesh %.2f bvh %.2f render %.2f all %.2f s for %d frames\n",secs(T0,T1),tb,ta_,tr,secs(T0,clk::now()),f1-f0);return 0;}
