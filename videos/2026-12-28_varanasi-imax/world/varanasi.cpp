// Varanasi IMAX Short: key stills. Usage: vara <shot> W H spp out.raw [mask.raw] [texture.ppm ...]
#include "battle.hpp"
#include "theatre.hpp"
#include "set.hpp"
#include "event.hpp"
#include <map>
#include <string>
int main(int argc,char**argv){initNoise();if(argc<6){fprintf(stderr,"usage: vara shot W H spp out.raw [mask.raw] [tex...]\n");return 1;}
 std::string shot=argv[1];int W=atoi(argv[2]),Hh=atoi(argv[3]),spp=atoi(argv[4]);const char*out=argv[5];const char*mk=argc>6?argv[6]:nullptr;
 Renderer R(W,Hh,spp);for(int i=7;i<argc;i++)R.tx.push_back(loadPPM(argv[i]));Mesh m;
 if(shot=="b1"||shot=="b2"||shot=="b1noarmy"||shot=="bt"){bf::Anim a;auto ev=[](const char*k,float d){const char*v=getenv(k);return v?float(atof(v)):d;};
  a.up=shot=="b2"?1.f:ev("VARA_UP",0);a.army=shot=="b2"?1.f:ev("VARA_ARMY",0);a.t=ev("VARA_T",0);a.push=ev("VARA_PUSH",0);a.armyOn=shot!="b1noarmy"&&ev("VARA_NOARMY",0)==0;
  bf::build(m,a);bf::setup(R);bf::aim(R,a.push);if(getenv("VARA_CROP"))R.aim(V(0,0,-a.push),V(0,0,-a.push)+V(0,100*tan(bf::PITCH),100),2*atan(540.f/1299.04f)*180/PI);}
 else if(shot=="a1"||shot=="a2"||shot=="d2"||shot=="c1"){float k=shot=="d2"?6.5f:shot=="a2"?6.5f:3.3f;V cam,at;float fov;th::Crowd cr=th::SIT;
  if(shot=="a1"){cam=V(0,th::rowY(14)+1.4f,th::rowZ(14)-.55f);at=V(0,3.2f,0);fov=57;}
  else if(shot=="a2"){cam=V(-6.2f,th::rowY(5)+1.3f,th::rowZ(5)-.6f);at=V(2,13.5f,0);fov=78;cr=th::LOOKUP;}
  else if(shot=="d2"){cam=V(1.2f,th::rowY(17)+1.9f,th::rowZ(17)-.9f);at=V(0,8.6f,0);fov=70;cr=th::STAND;}
  else{cam=V(0,8.6f,-13.f);at=V(0,10.1f,0);fov=72;}
  th::build(m,cr,k,cam);th::lights(R,k);R.aim(cam,at,fov);R.clampV=40;
  V c[4]={V(-th::SW/2,th::SY+th::SH,0),V(th::SW/2,th::SY+th::SH,0),V(th::SW/2,th::SY,0),V(-th::SW/2,th::SY,0)};fprintf(stderr,"CORNERS");for(auto&p:c){float x,y;R.project(p,x,y);fprintf(stderr," %.2f %.2f",x,y);}fprintf(stderr,"\n");}
 else if(shot=="bth"){   // theatre surround for the B phone layout: camera square to the screen; the 26 m screen spans x -210..1290, rows 296..1345 of a 1080x1920 frame
  float k=getenv("VARA_K")?float(atof(getenv("VARA_K"))):3.f;th::warm=true;V cam(0,5.2f,-12.5f);th::build(m,th::SIT,k,cam);th::lights(R,k);R.aim(cam,cam+V(0,0,1),73.6f);R.cyOff=177.f*Hh/1920.f;R.clampV=40;
  V c[4]={V(-th::SW/2,th::SY+th::SH,0),V(th::SW/2,th::SY+th::SH,0),V(th::SW/2,th::SY,0),V(-th::SW/2,th::SY,0)};fprintf(stderr,"CORNERS");for(auto&p:c){float x,y;R.project(p,x,y);fprintf(stderr," %.2f %.2f",x,y);}fprintf(stderr,"\n");}
 else if(shot=="setwide"){st::build(m,R,true);R.aim(V(-11.f,5.f,.4f),V(.2f,3.6f,19),60);}
 else if(shot=="c2"){st::build(m,R,true);R.aim(V(-6.42f,1.92f,1.2f),V(-6.05f,1.5f,2.4f),48);R.clampV=30;
  float w=.86f,h=w/1.43f;V c=V(-6.1f,1.52f,2.38f);V q[4]={c+V(w/2,h/2,0),c+V(-w/2,h/2,0),c+V(-w/2,-h/2,0),c+V(w/2,-h/2,0)};fprintf(stderr,"CORNERS");for(auto&p:q){float x,y;R.project(p,x,y);fprintf(stderr," %.2f %.2f",x,y);}fprintf(stderr,"\n");}
 else if(shot=="d1"){ev::build(m,R);R.aim(V(3,5.5f,-47),V(0,10.5f,0),60);R.clampV=40;
  V q[4]={V(-ev::WW/2,ev::WY+ev::WH,0),V(ev::WW/2,ev::WY+ev::WH,0),V(ev::WW/2,ev::WY,0),V(-ev::WW/2,ev::WY,0)};fprintf(stderr,"CORNERS");for(auto&p:q){float x,y;R.project(p,x,y);fprintf(stderr," %.2f %.2f",x,y);}fprintf(stderr,"\n");}
 else{fprintf(stderr,"unknown shot\n");return 1;}
 R.build(m);R.render(out,mk);return 0;}
