// The illustrative film set at dusk: a crag prop, the actor king, a camera crane with a large-format camera,
// big lights, a diffusion frame, crew and a video-village monitor (texture 0 = monitor picture).
#pragma once
#include "people.hpp"
namespace st{
inline float ground(float x,float z){return .25f*noise(x*.05f,z*.05f)+.12f*noise(x*.3f,z*.3f)+max(0.f,z-60)*.05f+18*sat((z-120)/300)*(.6f+.4f*noise(x*.01f,3));}
inline V skyF(V d){float y=max(d.y,0.f);V c=mix(col(0xe4874e)*.9f,col(0x3a3a6e)*.7f,ss(0.f,.25f,y));c=mix(c,col(0x0e1430)*.6f,ss(.25f,.8f,y));float s=sat(dot(d,unit(V(-.6f,.02f,1))));c+=col(0xff9a55)*.6f*pow(s,4.f);if(d.y<0)c=col(0x3a2a24)*.5f;return c;}
struct Lt{V p,dir;};
inline void build(Mesh&m,Renderer&R,bool monitor){
 unsigned gr=m.mat(col(0x6e5a3c),GROUND),rk=m.mat(col(0x6a5646),ROCK),blk=m.mat(col(0x111113)),alu=m.mat(col(0x8a8c90),METAL),wh=m.mat(col(0xd8d6d0),CLOTH),hot=m.mat(col(0xfff0d8),GLOW,-1,14.f),cool=m.mat(col(0xd8e4ff),GLOW,-1,10.f),
  scr=m.mat(V(1),SCREEN,0,1.6f),tape=m.mat(col(0xd8b020));
 m.grid(160,160,-80,80,-30,130,ground,gr);m.grid(80,60,-800,800,125,1500,ground,gr);
 {unsigned prop=m.mat(col(0x7c6a5a));m.rock(V(0,1.4f,20),V(2.2f,2.4f,2.1f),prop,21,56,32,.11f);m.rock(V(.1f,3.55f,20),V(1.05f,.42f,.95f),prop,22,40,18,.1f);}
 Kit kk{m.mat(col(0x3a2414),CLOTH),m.mat(col(0xa8703a),METAL),m.mat(col(0x6a4028),SKIN),m.mat(col(0xcf9e44),METAL),m.mat(col(0xc9cbd2),METAL),m.mat(col(0x3a2414)),m.mat(col(0xd0922a),CLOTH)};
 Pose kp;kp.det=2;kp.weapon=2;kp.cape=true;kp.up=.0f;kp.wind=.6f;figure(m,V(0,3.95f,20),-PI/2+2.6f,1.f,kk,kp,1);
 // crane: base, column, arm, camera
 V base(-7,0,8),pivot(-7,3.2f,8),head(-2.6f,4.6f,12.f);m.box(base+V(0,.35f,0),V(1.2f,.35f,1.f),blk);m.tube(base+V(0,.7f,0),pivot,.18f,.16f,alu,10);m.tube(pivot-unit(head-pivot)*2.5f,head,.12f,.09f,alu,8);
 m.box(pivot-unit(head-pivot)*2.6f,V(.4f,.4f,.4f),blk);V cd=unit(V(0,3.95f,20)-head);Xf cam(head,atan2f(-cd.z,cd.x),asinf(cd.y));Xf T0=m.T;m.T=cam;
 m.box(V(-.1f,-.05f,0),V(.55f,.32f,.28f),blk);m.tube(V(.45f,0,0),V(1.15f,0,0),.17f,.2f,blk,16);m.tube(V(1.15f,0,0),V(1.22f,0,0),.21f,.21f,alu,16);m.box(V(-.2f,.38f,0),V(.35f,.06f,.18f),blk);
 m.T=T0;
 // big lights on stands, a diffusion frame
 Lt L[4]={{V(9,0,13),V(-1,.1f,.9f)},{V(-11,0,25),V(1,.05f,-.4f)},{V(7,0,31),V(-.4f,-.05f,-1)},{V(-4,0,32),V(.2f,0,-1)}};
 for(int i=0;i<4;i++){V p=L[i].p,top=p+V(0,5.2f,0);for(int a=0;a<3;a++){float an=a*TAU/3;m.tube(p+V(cos(an)*1.2f,0,sin(an)*1.2f),p+V(0,1.4f,0),.035f,.035f,alu,5,false);}m.tube(p+V(0,1.4f,0),top,.06f,.05f,alu,6);
  V d=unit(L[i].dir);V u=unit(cross(Y,d)),w=cross(d,u);V c=top+d*.3f;m.box(top,V(.5f,.4f,.5f),blk);m.quad(c-u*.42f-w*.36f,c+u*.42f-w*.36f,c+u*.42f+w*.36f,c-u*.42f+w*.36f,i==2?cool:hot);
  R.pl.push_back({c+d*.4f,(i==2?col(0xd8e4ff):col(0xfff0d8))*(i<2?55.f:40.f)});}
 {V c(5.5f,3.2f,17.5f);V u=unit(V(.55f,0,-.8f));m.quad(c-u*3+V(0,-3,0),c+u*3+V(0,-3,0),c+u*3+V(0,3,0),c-u*3+V(0,3,0),wh);for(int s:{-1,1}){m.tube(c+u*(3.1f*s)+V(0,-3.2f,0),c+u*(3.1f*s)+V(0,3.1f,0),.05f,.05f,alu,6);}}
 // crew
 Kit cr{m.mat(col(0x1c1c22),CLOTH),m.mat(col(0x26262c),CLOTH),m.mat(col(0x6a432c),SKIN),m.mat(col(0x151210),SKIN),m.mat(col(0x777777)),m.mat(col(0x333333)),m.mat(col(0x333333))};cr.helmet=false;
 V crew[12]={V(-1.8f,0,14.2f),V(1.6f,0,13.f),V(-10.5f,0,10.5f),V(-5.2f,0,9.5f),V(-8.4f,0,7.2f),V(3.5f,0,14.5f),V(-3,0,16.5f),V(6.8f,0,23),V(-9.5f,0,14),V(-6.3f,0,1.2f),V(-7.6f,0,.4f),V(2,0,24.5f)};
 for(int i=0;i<12;i++){Pose P;P.det=1;P.up=i==2?.45f:0;P.upL=i==3?.5f:-1;figure(m,crew[i]+V(0,ground(crew[i].x,crew[i].z),0),atan2f(-(20-crew[i].z),(0-crew[i].x))+(H(i)-.5f)*.4f,mix(.94f,1.05f,H(i+9)),cr,P,i+300);}
 // video village: cart, monitor (1.43), director's chair
 V mc(-6.1f,0,2.4f);m.box(mc+V(0,.45f,0),V(.55f,.45f,.38f),blk);for(int s:{-1,1})m.tube(mc+V(s*.45f,.9f,0),mc+V(s*.45f,1.15f,0),.02f,.02f,alu,5);
 {V c=mc+V(0,1.52f,-.02f);float w=.86f,h=w/1.43f;m.box(c+V(0,0,.04f),V(w/2+.04f,h/2+.04f,.035f),blk);if(monitor){R.rl.push_back(rectL(c+V(w/2,h/2,0),c+V(-w/2,h/2,0),c+V(w/2,-h/2,0),0,V(1),1.6f));}
  m.quadUV(c+V(w/2,-h/2,0),c+V(-w/2,-h/2,0),c+V(-w/2,h/2,0),c+V(w/2,h/2,0),scr);}
 m.box(V(-6.6f,.5f,.2f),V(.3f,.03f,.25f),m.mat(col(0x2a1a10)));m.quad(V(-6.9f,.55f,-.02f),V(-6.3f,.55f,-.02f),V(-6.3f,1.05f,-.02f),V(-6.9f,1.05f,-.02f),m.mat(col(0x101010),CLOTH));
 for(int i=0;i<14;i++)m.box(V(mix(-9.f,8.f,H(i+60)),.12f,mix(6.f,26.f,H(i+61))),V(.25f,.12f,.15f),m.mat(col(0x3a2a1a)));   // apple boxes
 for(float x=-12;x<10;x+=3.f)m.box(V(x,.02f,4.f+H(int(x)+90)*3),V(1.4f,.015f,.04f),tape);   // marks and cables
 R.E.sky=true;R.E.skyF=skyF;R.E.sun=unit(V(-.6f,.06f,1));R.E.sunC=col(0xff8a44)*.35f;R.E.skyK=1.f;R.E.amb=V(.01f,.012f,.02f);}
}
