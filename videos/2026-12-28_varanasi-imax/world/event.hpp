// Illustrative recreation of the Hyderabad launch: an open-air night venue with an LED wall about 130 x 100 ft
// (39.6 x 30.5 m) flanked by replicas of Varanasi's temples and ghats, tens of thousands of fans, phone lights
// and fireworks. Texture 0 is the wall picture (our own illustration, not the film's teaser).
#pragma once
#include "people.hpp"
namespace ev{
const float WW=39.6f,WH=30.5f,WY=3.f;
inline V skyF(V d){float y=max(d.y,0.f);V c=mix(col(0x241a2c)*.5f,col(0x05070f)*.6f,ss(0.f,.35f,y));if(d.y<0)c=col(0x0a0808);float st=frac(sin(dot(d,V(127.1f,311.7f,74.7f))*43758.5f));if(y>.08f&&st>.9993f)c+=V(.6f);return c;}
inline void tower(Mesh&m,V b,float w,float h,unsigned mt,unsigned lamp,int seed){int n=9;for(int i=0;i<n;i++){float t0=i/float(n),t1=(i+1)/float(n);auto r=[&](float t){return w*.5f*(1-t*t*.92f)*(1+.06f*(i%2));};
  m.box(b+V(0,h*(t0+t1)*.5f,0),V(r(t0),h/(2*n)+.02f,r(t0)),mt);if(i%2==0)for(int s:{-1,1})m.box(b+V(s*r(t0)*1.01f,h*t0+.4f,0),V(.06f,.12f,r(t0)*.8f),lamp);}
 m.tube(b+V(0,h,0),b+V(0,h*1.12f,0),w*.06f,0,mt,8,false);}
inline void build(Mesh&m,Renderer&R){
 unsigned gr=m.mat(col(0x2a241e),GROUND),scr=m.mat(V(1),SCREEN,0,2.6f),truss=m.mat(col(0x1a1a1e),METAL),stone=m.mat(col(0x9a8266)),stone2=m.mat(col(0x7a6450)),lamp=m.mat(col(0xffa040),GLOW,-1,5.f),
  phone=m.mat(col(0xdfe8ff),GLOW,-1,3.2f),fw1=m.mat(col(0xffc060),GLOW,-1,18.f),fw2=m.mat(col(0xff5a8a),GLOW,-1,14.f),fw3=m.mat(col(0x9ad0ff),GLOW,-1,14.f);
 m.grid(120,120,-260,260,-260,40,[](float x,float z){return .1f*noise(x*.05f,z*.05f);},gr);
 m.quadUV(V(-WW/2,WY,0),V(WW/2,WY,0),V(WW/2,WY+WH,0),V(-WW/2,WY+WH,0),scr);R.rl.push_back(rectL(V(-WW/2,WY+WH,0),V(WW/2,WY+WH,0),V(-WW/2,WY,0),0,V(1),2.6f));
 m.box(V(0,WY*.5f,.6f),V(WW/2+1,WY*.5f,.5f),truss);m.box(V(0,WY+WH/2,.6f),V(WW/2+.8f,WH/2+.8f,.4f),truss);
 for(int s:{-1,1}){float x0=s*(WW/2+3);   // the replica city on both sides: stepped ghats, buildings, temple towers
  for(int k=0;k<7;k++)m.box(V(x0+s*14,k*.9f+.45f,-2-k*1.4f),V(14.5f,.45f,9-k*.7f),k%2?stone:stone2);
  for(int b=0;b<6;b++){float x=x0+s*(2+b*4.6f),h=mix(9.f,17.f,H(b+s*10+200)),w=mix(3.5f,4.6f,H(b+s*10+300));m.box(V(x,h/2,3+b%2*2),V(w/2,h/2,2.4f),b%2?stone:stone2);
   for(int f=1;f<h/3;f++)for(int q=-1;q<=1;q++)if(H(b*31+f*7+q+s*5)<.6f)m.box(V(x+q*w*.28f,f*3.f,.5f+b%2*2),V(.35f,.5f,.05f),lamp);
   if(b%2==0)tower(m,V(x,h,3+b%2*2),w*.9f,mix(8.f,13.f,H(b+s*20+400)),stone,lamp,b);}
  R.pl.push_back({V(x0+s*12,6,-18),col(0xffa040)*260.f});}
 Kit kt[4];V cl[4]={col(0x1a1a1e),col(0x2c2622),col(0x3a2a46),col(0x5a1e1e)};for(int i=0;i<4;i++){kt[i]={m.mat(cl[i],CLOTH),m.mat(cl[(i+1)%4],CLOTH),m.mat(col(0x5a3622),SKIN),m.mat(col(0x100c0a),SKIN),m.mat(col(0x777777)),m.mat(col(0x333333)),m.mat(cl[i])};kt[i].helmet=false;}
 int n=0;for(float z=-16;z>-230;z-=.95f)for(float x=-.55f*(-z)-20;x<.55f*(-z)+20;x+=.8f,n++){float jx=x+(H(n+1)-.5f)*.5f,jz=z+(H(n+2)-.5f)*.5f;Pose P;P.det=jz>-60?1:0;float r=H(n+3);
  if(r<.28f){P.up=mix(.75f,1.f,H(n+4));m.box(Xf(V(jx,0,jz),PI/2)(V(.08f,2.05f+.1f*H(n),-.22f)),V(.008f,.03f,.016f),phone);}else if(r<.45f){P.up=mix(.8f,1.f,H(n+5));P.upL=mix(.8f,1.f,H(n+6));}
  figure(m,V(jx,0,jz),-PI/2+(H(n+7)-.5f)*.5f,mix(.92f,1.05f,H(n+8)),kt[n%4],P,n+9000);}
 fprintf(stderr,"crowd: %d\n",n);
 float fx[4]={-44,38,-20,52},fy[4]={52,58,66,47};for(int b=0;b<4;b++){V c(fx[b],fy[b],18+b*6.f);unsigned mt=b%3==0?fw1:b%3==1?fw2:fw3;float r=mix(6.f,9.f,H(b+703));
  for(int i=0;i<70;i++){V d=unit(V(H(b*100+i)*2-1,H(b*100+i+50)*2-1,H(b*100+i+90)*2-1));m.tube(c+d*r*.6f,c+d*r+V(0,-1.2f*H(i),0),.05f,.012f,mt,3,false);}
  R.pl.push_back({c,(b%3==0?col(0xffc060):b%3==1?col(0xff5a8a):col(0x9ad0ff))*700.f});}
 R.E.sky=true;R.E.skyF=skyF;R.E.skyK=1;R.E.amb=V(.003f);}
}
