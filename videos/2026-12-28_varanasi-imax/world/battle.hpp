// The king-and-army battlefield (our own illustration). Camera eye at the origin, looking down +z, pitch -3 deg.
// The 2.39 band sees the king on his crag and the enemy on the plain; the king's army stands on a hillside that only the
// taller 1.43 frame can see. Every soldier is checked against the band's bottom edge, so B1 shows none of them.
#pragma once
#include "people.hpp"
namespace bf{
const float PITCH=-3*PI/180,HFOV=60,TB=.2975f+.012f;   // TB: tan of the band's lower edge below horizontal, plus a safety margin
inline float ground(float x,float z){float s=-3.f-.33f*max(z,-2.f)-.30f*abs(noise(x*.03f+1,z*.03f));float p=-60.f+1.1f*noise(x*.012f+5,z*.012f)+.6f*noise(x*.05f,z*.05f);
 float far=-60.f+max(0.f,z-750.f)*.028f+55.f*sat((z-1400.f)/2600.f)*(.55f+.45f*fbm(x*.0012f+2,z*.0009f,4));return smoother(max(p,far),s,5.f);}
inline V sunDir(){return unit(V(-.34f,.155f,1.f));}
inline V skyF(V d){V sun=sunDir();float y=d.y,a=max(y,0.f);float s=sat(dot(d,sun));V hor=mix(col(0xa0603e)*.55f,col(0xf0a25a)*1.1f,pow(s,5.f)),mid=col(0x5c3f58)*.8f,zen=col(0x1a2240)*.8f;
 V c=y<0?mix(hor*.7f,col(0x2a1e1a),ss(0.f,-.25f,y)):(a<.12f?mix(hor,mid,pow(a/.12f,.7f)):mix(mid,zen,ss(.12f,.55f,a)));
 if(y>-.02f){float k=1.f/(max(y,0.f)+.07f);float u=d.x*k,w=d.z*k;float cl=ss(.02f,.55f,fbm(u*.55f+3,w*.18f,5)+.18f*fbm(u*2.2f,w*.9f,3)-.05f);float lit=.55f+1.6f*pow(s,5.f);
  V cc=mix(col(0x3e2c3e),col(0xff9e66)*lit,ss(.0f,.25f,.5f+.5f*fbm(u*.9f+9,w*.35f,3)));c=mix(c,cc,cl*ss(-.02f,.05f,y)*.9f);}
 c+=col(0xffc27a)*(.7f*pow(s,7.f)+2.2f*pow(s,60.f));if(s>.99993f)c+=V(48,38,24);return c;}
inline V hazeF(V d){float s=sat(dot(d,sunDir()));return mix(col(0xa86a48)*.55f,col(0xffb870)*1.9f,pow(s,8.f));}
struct Out{V kingAt;};
inline void build(Mesh&m,bool raised,bool army,bool enemy=true){
 unsigned gr=m.mat(col(0x6e5a39),GROUND),gp=m.mat(col(0x5a4932),GROUND),rk=m.mat(col(0x5e4c3f),ROCK);
 m.grid(150,195,-90,90,-2,232,ground,gr);m.grid(80,60,-420,-89,-2,232,ground,gr);m.grid(80,60,89,420,-2,232,ground,gr);m.grid(200,270,-2600,2600,226,7000,ground,gp);
 m.rock(V(2.75f,-4.7f,12.5f),V(1.25f,3.2f,1.3f),rk,11,48,30,.3f);m.rock(V(2.45f,-1.98f,12.f),V(.95f,.46f,.85f),rk,12,36,18,.2f);m.rock(V(3.6f,-7.2f,13.4f),V(1.3f,1.6f,1.2f),rk,13,32,18,.35f);
 for(int i=0;i<40;i++){float x=mix(-40.f,40.f,H(i+500)),z=mix(5.f,30.f,H(i+600));float r=mix(.4f,1.4f,H(i+700));m.blob(V(x,ground(x,z)+r*.3f,z),V(r,r*.7f,r),rk,i+20,.4f,8,5);}
 Kit kk{m.mat(col(0x3a2414),CLOTH),m.mat(col(0xa8703a),METAL),m.mat(col(0x6a4028),SKIN),m.mat(col(0xcf9e44),METAL),m.mat(col(0xc9cbd2),METAL),m.mat(col(0x3a2414)),m.mat(col(0xd0922a),CLOTH)};
 Pose kp;kp.det=2;kp.weapon=2;kp.cape=true;kp.up=raised?1.f:0.f;kp.upL=raised?.25f:.1f;kp.wind=1.1f;figure(m,V(2.45f,-1.5f,12.f),-PI/2+.18f,1.02f,kk,kp,1);
 if(army){Kit ka2{m.mat(col(0x7a2e1c),CLOTH),m.mat(col(0x8f5e2e),METAL),m.mat(col(0x5e3a24),SKIN),m.mat(col(0x9c6c36),METAL),m.mat(col(0xa6a6ae),METAL),m.mat(col(0x3a2816)),m.mat(col(0xd8a22a),CLOTH)};
  Kit ka3{m.mat(col(0xb9a27a),CLOTH),m.mat(col(0x6e4a28),METAL),m.mat(col(0x5e3a24),SKIN),m.mat(col(0x9c6c36),METAL),m.mat(col(0xa6a6ae),METAL),m.mat(col(0x3a2816)),m.mat(col(0xe0aa30),CLOTH)};
  Kit ka{m.mat(col(0x4a3020),CLOTH),m.mat(col(0x8f5e2e),METAL),m.mat(col(0x5e3a24),SKIN),m.mat(col(0x9c6c36),METAL),m.mat(col(0xa6a6ae),METAL),m.mat(col(0x3a2816)),m.mat(col(0xd8a22a),CLOTH)};
  int n=0,kept=0;for(float z=22;z<168;z+=1.35f){float half=.47f*z+4;for(float x=-half;x<half;x+=1.15f,n++){
   if(fmod(abs(x+3.f),15.f)<1.3f||fmod(z,26.f)>24.4f)continue;float jx=x+(H(n*3)-.5f)*.45f,jz=z+(H(n*3+1)-.5f)*.45f,y=ground(jx,jz),K=.95f+.1f*H(n+5);
   Pose P;bool front=jz<50;P.weapon=front?2:1;P.det=jz<60?1:0;P.shield=front?H(n+9)<.8f:jz<70&&H(n+9)<.3f;P.up=raised?mix(.78f,1.f,H(n+11)):0;P.wind=.9f+.3f*H(n);
   float hmax=(-y-TB*jz)/K;   // tallest point that stays below the band's edge at rest
   P.flag=jz>52&&H(n*7+1)<.10f&&hmax>4.3f;if(P.flag){P.fh=min(5.8f,hmax-.15f)-mix(0.f,1.6f,H(n+14));P.fs=mix(1.2f,1.7f,H(n+13));if(P.fh<3.6f)P.flag=false;}
   if(hmax<(P.flag?P.fh+.1f:P.weapon==1?3.25f:2.1f))continue;
   int kv=int(H(n+17)*3);figure(m,V(jx,y,jz),-PI/2+(H(n+2)-.5f)*.3f,K,kv==0?ka:kv==1?ka2:ka3,P,n);kept++;}}
  fprintf(stderr,"king's army: %d soldiers\n",kept);}
 if(enemy){Kit ke{m.mat(col(0x171313),CLOTH),m.mat(col(0x241e1d)),m.mat(col(0x4a3020),SKIN),m.mat(col(0x1c1817)),m.mat(col(0x5a5a62),METAL),m.mat(col(0x1a120c)),m.mat(col(0x700b16),CLOTH)};
  int n=0;for(int b=0;b<70;b++){float cx=mix(-230.f,230.f,(b%10+H(b+900))/10.f),cz=mix(212.f,500.f,(b/10+H(b+901)*.8f)/7.f);float bw=mix(18.f,46.f,H(b+902)),bd=mix(10.f,26.f,H(b+903)),sk=(H(b+904)-.5f)*.5f;
   for(float z=cz-bd/2;z<cz+bd/2;z+=1.5f)for(float x=cx-bw/2;x<cx+bw/2;x+=1.3f,n++){float u=(x-cx)/(bw/2),w=(z-cz)/(bd/2);if(u*u*.6f+w*w*.9f+.35f*noise(x*.15f,z*.15f)>1.05f)continue;float jx=x+sk*(z-cz)+(H(n+40000)-.5f)*.7f,jz=z+(H(n+41000)-.5f)*.7f;
    Pose P;P.weapon=1;P.det=0;P.flag=w<-.55f&&H(n+42000)<.16f;P.wind=1.2f;P.fs=mix(2.f,2.8f,H(n+42500));P.fh=mix(5.5f,7.f,H(n+42600));
    figure(m,V(jx,ground(jx,jz),jz),PI/2+(H(n+43000)-.5f)*.3f,mix(.95f,1.05f,H(n+44000)),ke,P,n+50000);}}
  fprintf(stderr,"enemy: %d soldiers\n",n);}}
inline void setup(Renderer&R){R.E.sky=true;R.E.skyF=skyF;R.E.sun=sunDir();R.E.sunC=col(0xffb06c)*3.6f;R.E.sunR=.012f;R.E.skyK=.9f;R.E.hazeK=1.f/2600;R.E.hazeY0=-60;R.E.hazeHs=160;R.E.hazeF=hazeF;R.E.amb=V(.012f,.010f,.010f);}
inline void aim(Renderer&R){R.aim(V(0,0,0),V(0,100*tan(PITCH),100),HFOV);}
}
