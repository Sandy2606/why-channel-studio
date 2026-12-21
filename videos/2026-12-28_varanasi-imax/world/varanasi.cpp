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
 if(shot=="b1"||shot=="b2"||shot=="b1noarmy"){bf::build(m,shot=="b2",shot!="b1noarmy");bf::setup(R);bf::aim(R);}
 else if(shot=="a1"||shot=="a2"||shot=="d2"||shot=="c1"){float k=shot=="d2"?6.5f:shot=="a2"?6.5f:3.3f;V cam,at;float fov;th::Crowd cr=th::SIT;
  if(shot=="a1"){cam=V(0,th::rowY(14)+1.4f,th::rowZ(14)-.55f);at=V(0,3.2f,0);fov=57;}
  else if(shot=="a2"){cam=V(-6.2f,th::rowY(5)+1.3f,th::rowZ(5)-.6f);at=V(2,13.5f,0);fov=78;cr=th::LOOKUP;}
  else if(shot=="d2"){cam=V(1.2f,th::rowY(17)+1.9f,th::rowZ(17)-.9f);at=V(0,8.6f,0);fov=70;cr=th::STAND;}
  else{cam=V(0,8.6f,-13.f);at=V(0,10.1f,0);fov=72;}
  th::build(m,cr,k,cam);th::lights(R,k);R.aim(cam,at,fov);R.clampV=40;
  V c[4]={V(-th::SW/2,th::SY+th::SH,0),V(th::SW/2,th::SY+th::SH,0),V(th::SW/2,th::SY,0),V(-th::SW/2,th::SY,0)};fprintf(stderr,"CORNERS");for(auto&p:c){float x,y;R.project(p,x,y);fprintf(stderr," %.2f %.2f",x,y);}fprintf(stderr,"\n");}
 else if(shot=="setwide"){st::build(m,R,true);R.aim(V(-11.f,5.f,.4f),V(.2f,3.6f,19),60);}
 else if(shot=="c2"){st::build(m,R,true);R.aim(V(-6.42f,1.92f,1.2f),V(-6.05f,1.5f,2.4f),48);R.clampV=30;
  float w=.86f,h=w/1.43f;V c=V(-6.1f,1.52f,2.38f);V q[4]={c+V(w/2,h/2,0),c+V(-w/2,h/2,0),c+V(-w/2,-h/2,0),c+V(w/2,-h/2,0)};fprintf(stderr,"CORNERS");for(auto&p:q){float x,y;R.project(p,x,y);fprintf(stderr," %.2f %.2f",x,y);}fprintf(stderr,"\n");}
 else if(shot=="d1"){ev::build(m,R);R.aim(V(3,5.5f,-47),V(0,10.5f,0),60);R.clampV=40;
  V q[4]={V(-ev::WW/2,ev::WY+ev::WH,0),V(ev::WW/2,ev::WY+ev::WH,0),V(ev::WW/2,ev::WY,0),V(-ev::WW/2,ev::WY,0)};fprintf(stderr,"CORNERS");for(auto&p:q){float x,y;R.project(p,x,y);fprintf(stderr," %.2f %.2f",x,y);}fprintf(stderr,"\n");}
 else{fprintf(stderr,"unknown shot\n");return 1;}
 R.build(m);R.render(out,mk);return 0;}
