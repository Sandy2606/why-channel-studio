// Step 2B experiment: master battlefield renders (B1/B2 share one camera) and the true-ratio theatre plate.
// Usage: exp m W H spp out.raw [aux.raw]   (env: EXP_UP, EXP_ARMY, EXP_T, EXP_NOARMY, EXP_Q)
//        exp th W H spp out.raw mask.raw screen.ppm   (theatre plate: the 26 m screen spans the full width)
#include "gorge.hpp"
#include "theatre.hpp"
#include <string>
int main(int argc,char**argv){initNoise();std::string shot=argv[1];int W=atoi(argv[2]),Hh=atoi(argv[3]),spp=atoi(argv[4]);const char*out=argv[5];const char*ax=argc>6?argv[6]:nullptr;
 auto ev=[](const char*k,float d){const char*v=getenv(k);return v?float(atof(v)):d;};
 Renderer R(W,Hh,spp);for(int i=7;i<argc;i++)R.tx.push_back(loadPPM(argv[i]));Mesh m;
 if(shot=="m"){gz::Anim a;a.up=ev("EXP_UP",0);a.army=ev("EXP_ARMY",0);a.t=ev("EXP_T",0);a.armyOn=ev("EXP_NOARMY",0)==0;gz::aim(R);gz::setup(R);
  gz::Stats s=gz::build(m,R,a,int(ev("EXP_Q",1)));
  fprintf(stderr,"STATS friendly %d standards %d skipped %d tilted %d enemy %d riders %d flags %d\n",s.friendly,s.standards,s.skipped,s.tilted,s.enemy,s.riders,s.flags);
  auto P=[&](const char*nm,V p){float x,y;R.project(p,x,y);fprintf(stderr,"PROJ %s %.2f %.2f\n",nm,x,y);};
  P("king_feet",gz::KING);P("king_head_top",gz::KING+V(0,1.8f,0));P("sun",R.cp+gz::sunDir()*1e5f);{float x,y;R.project(V(0,0,0),x,y);}P("horizon_ahead",R.cp+V(0,0,1e5f));
  fprintf(stderr,"CAM pos %.3f %.3f %.3f dir %.5f %.5f %.5f hfov %.2f W %d H %d band_bottom_row %.2f limit_row %.2f\n",R.cp.x,R.cp.y,R.cp.z,R.cn.x,R.cn.y,R.cn.z,gz::HFOV,W,Hh,Hh*gz::BAND_BOT_FRAC,Hh*(gz::BAND_BOT_FRAC+gz::MARGIN_FRAC));}
 else if(shot=="top"){gz::Anim a;gz::aim(R);gz::setup(R);gz::build(m,R,a,1);R.aim(V(0,520,140),V(0,0,140.01f),60);}
 else if(shot=="side"){gz::Anim a;a.up=1;a.army=1;gz::aim(R);gz::setup(R);gz::build(m,R,a,1);R.aim(V(-160,40,60),V(20,-20,90),50);}
 else if(shot=="th"){float k=ev("EXP_K",3.f),D=ev("EXP_D",17.36f),cy=ev("EXP_CY",75.5f);th::warm=true;V cam(0,5.2f,-D);th::build(m,th::SIT,k,cam);th::lights(R,k);R.aim(cam,cam+V(0,0,1),73.6f);R.cyOff=cy*Hh/1920.f;R.clampV=40;
  V c[4]={V(-th::SW/2,th::SY+th::SH,0),V(th::SW/2,th::SY+th::SH,0),V(th::SW/2,th::SY,0),V(-th::SW/2,th::SY,0)};fprintf(stderr,"CORNERS");for(auto&p:c){float x,y;R.project(p,x,y);fprintf(stderr," %.2f %.2f",x,y);}fprintf(stderr,"\n");}
 R.build(m);R.render(out,ax);return 0;}
