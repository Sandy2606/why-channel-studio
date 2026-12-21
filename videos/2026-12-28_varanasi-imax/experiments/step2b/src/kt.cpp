#include "king3.hpp"
int main(int argc,char**argv){initNoise();int W=atoi(argv[1]),Hh=atoi(argv[2]),spp=atoi(argv[3]);float up=atof(argv[4]);float yawc=argc>6?atof(argv[6]):0;
 Renderer R(W,Hh,spp);Mesh m;KingMats3 k=kingMats(m);king3(m,V(0,0,0),-PI/2,up,0,k);
 m.grid(40,40,-5,5,-5,5,[](float,float){return 0.f;},m.mat(col(0x6a5e50),ROCK));
 R.E.sky=true;R.E.sun=unit(V(-.465f,.2f,.877f));R.E.sunC=col(0xffb070)*3.2f;R.E.sunR=.02f;R.E.skyK=1;R.E.skyF=[](V d){return mix(col(0x6a5a7a)*.5f,col(0xffc080)*.9f,sat(.5f-d.x*.5f));};R.E.amb=V(.01f);
 float cy=cos(yawc),sy=sin(yawc);V c(sy*3.2f,1.2f,-cy*3.2f);R.aim(c,V(0,1.05f,0),38);R.build(m);R.render(argv[5]);}
