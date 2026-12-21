// The king-and-army battlefield, v2 (our own illustration). Camera eye at (0,0,-push), looking down +z, pitch -3 deg.
// The 2.39 band sees the king on his crag and the enemy across the valley; the king's army stands on a hillside that only
// the taller 1.43 frame can see. Every soldier and standard is checked against the band's lower edge from the farthest
// camera position of the push-in, so nothing of the army enters the band before the reveal.
#pragma once
#include "hero.hpp"
namespace bf{
const float PITCH=-3*PI/180,HFOV=60,TB=.2975f+.012f,PUSHMAX=1.2f;
inline float ground(float x,float z){float s=-3.f-.355f*max(z,-2.f)-.25f*abs(noise(x*.03f+1,z*.03f));
 float fl=-36.f+.7f*noise(x*.015f+5,z*.015f)+.35f*noise(x*.06f,z*.06f);
 float rise=-36.f+max(0.f,z-320.f)*.03f+60.f*sat((z-1400.f)/2600.f)*(.55f+.45f*fbm(x*.0012f+2,z*.0009f,4));return smoother(max(fl,rise),s,4.f);}
inline V sunDir(){return unit(V(-.34f,.155f,1.f));}
inline V skyF(V d){V sun=sunDir();float y=d.y,a=max(y,0.f),s=sat(dot(d,sun));
 V zen=col(0x16224a)*.9f,mid=col(0x4a4a72)*.7f,hor=mix(col(0x6e5a6c)*.4f,col(0xffb066)*1.05f,pow(s,10.f)),mh=mix(mid,hor,.35f);
 V c=y<0?mix(hor*.6f,col(0x221a18),ss(0.f,-.2f,y)):(a<.1f?mix(hor,mh,a/.1f):mix(mh,zen,ss(.1f,.55f,a)));
 if(y>-.01f){float k=1.f/(a+.06f),u=d.x*k,w=d.z*k,warp=fbm(u*.3f+7,w*.3f,3);
  float low=ss(.08f,.6f,fbm(u*.35f+warp,w*.09f,5))*ss(0.f,.03f,y)*(1-ss(.08f,.16f,a)),hi=ss(.28f,.78f,fbm(u*.9f+2*warp,w*.4f+3,5))*ss(.06f,.14f,a)*(1-ss(.4f,.7f,a));
  float cl=max(low,hi*.85f),edge=pow(s,6.f);V cc=mix(col(0x352c44)*.8f,col(0xffa36a)*(1.1f+2.4f*edge),sat(.2f+.8f*pow(s,2.f))*(.6f+.4f*fbm(u*2+5,w*2,2)));c=mix(c,cc,cl*.92f);}
 c+=col(0xffc27a)*(.3f*pow(s,12.f)+1.6f*pow(s,90.f));if(s>.99993f)c+=V(42,34,22);return c;}
inline V hazeF(V d){float s=sat(dot(d,sunDir()));return mix(col(0x4c4a60)*.3f,col(0xffbe78)*1.f,pow(s,14.f));}
struct Anim{float up=0,army=0,t=0,push=0;bool armyOn=true;};
inline float raiseOf(float A,int n,float z){float d=.22f*H(n+20)+z/420.f;return ss(0.f,1.f,sat((A-d)/.55f));}
inline void build(Mesh&m,const Anim&an){float t=an.t;
 unsigned gr=m.mat(col(0x564a3a),GROUND),gp=m.mat(col(0x4c4436),GROUND),rk=m.mat(col(0x6a5e54),ROCK);
 m.grid(170,170,-90,90,-2,200,ground,gr);m.grid(70,50,-420,-89,-2,200,ground,gr);m.grid(70,50,89,420,-2,200,ground,gr);m.grid(220,280,-2600,2600,196,7000,ground,gp);
 m.rock(V(2.75f,-4.7f,12.5f),V(1.25f,3.2f,1.3f),rk,11,56,34,.3f);m.rock(V(2.45f,-1.98f,12.f),V(.95f,.46f,.85f),rk,12,40,20,.2f);m.rock(V(3.6f,-7.2f,13.4f),V(1.3f,1.6f,1.2f),rk,13,36,20,.35f);
 for(int i=0;i<70;i++){float x=mix(-120.f,120.f,H(i+500)),z=mix(100.f,124.f,H(i+600));float r=mix(.3f,1.1f,H(i+700));m.rock(V(x,ground(x,z)+r*.25f,z),V(r,r*.6f,r),rk,i+20,12,8,.4f);}
 KingMats km{m.mat(col(0xa26a34),METAL),m.mat(col(0xd6a645),METAL),m.mat(col(0x2e1d12)),m.mat(col(0x1a120c)),m.mat(col(0x7c4a14),CLOTH),m.mat(col(0x2a120a),CLOTH),m.mat(col(0xd8a642),METAL),m.mat(col(0xd4c4a8),METAL),m.mat(col(0x6a4028),SKIN),m.mat(col(0xe6d4a4),CLOTH)};
 king(m,V(2.45f,-1.47f,12.f),-PI/2+.18f,an.up,t,km);
 if(an.armyOn){unsigned brz=m.mat(col(0x8e5c2c),METAL),gld=m.mat(col(0xc8963e),METAL),lth=m.mat(col(0x2e2014)),skn=m.mat(col(0x5e3a24),SKIN),stl=m.mat(col(0xbcaa8e),METAL),shf=m.mat(col(0x3a2816)),crm=m.mat(col(0xe0cfa0),CLOTH),crg=m.mat(col(0xd8a63a),CLOTH);
  FK kA[3]={{brz,gld,m.mat(col(0x8a6530),CLOTH),lth,skn,stl,shf,crm,m.mat(col(0x8a5a2a),METAL),gld,gld,m.mat(col(0x8a5a1e),CLOTH)},
            {brz,gld,m.mat(col(0xbfa77a),CLOTH),lth,skn,stl,shf,crm,m.mat(col(0x8a5a2a),METAL),gld,gld,m.mat(col(0x6e4a1c),CLOTH)},
            {m.mat(col(0x6e4a26),METAL),gld,m.mat(col(0x5a4a2a),CLOTH),lth,skn,stl,shf,crg,m.mat(col(0x7a4e24),METAL),gld,gld,m.mat(col(0x8a5a1e),CLOTH)}};
  unsigned pole=m.mat(col(0x3a2816)),sgold=m.mat(col(0xd6a645),METAL),scloth=m.mat(col(0xe8b030),CLOTH),semb=m.mat(col(0x6a3a12));
  int n=0,kept=0,std_=0;for(float z=22;z<97;z+=1.35f){float half=.47f*(z+PUSHMAX)+4;for(float x=-half;x<half;x+=1.15f,n++){
   if(fmod(abs(x+3.f),15.f)<1.3f||fmod(z,24.f)>22.4f)continue;float jx=x+(H(n*3)-.5f)*.45f,jz=z+(H(n*3+1)-.5f)*.45f,y=ground(jx,jz),K=.95f+.1f*H(n+5);
   TP P;P.det=jz<34?2:jz<62?1:0;bool front=jz<46;P.weapon=(front&&H(n+8)<.5f)||(!front&&H(n+8)<.3f)?2:1;P.shield=front?H(n+9)<.85f:H(n+9)<.35f;P.cloak=H(n+10)<.45f;P.tilt=(H(n+11)-.5f)*.5f;P.raise=raiseOf(an.army,n,jz);P.t=t;
   float hmax=(-y-TB*(jz+PUSHMAX))/K;if(hmax<(P.weapon==1?3.3f:2.2f))continue;
   trooper(m,V(jx,y,jz),-PI/2+(H(n+2)-.5f)*.3f,K,kA[int(H(n+17)*3)%3],P,n);kept++;
   if(H(n*7+1)<(jz<40?.03f:.05f)){float sx=jx+.55f,sz=jz+.2f,sy=ground(sx,sz),smax=-sy-TB*(sz+PUSHMAX)-.5f;float Hp=min(7.2f,smax)-mix(0.f,1.8f,H(n+14));if(Hp>3.6f){standard(m,V(sx,sy,sz),Hp+2.2f*raiseOf(an.army,n+7,jz),t,n,pole,scloth,sgold,semb);std_++;}}}}
  fprintf(stderr,"king's army: %d soldiers, %d standards\n",kept,std_);}
 {unsigned arm=m.mat(col(0x1c1a1c),METAL),trm=m.mat(col(0x4a2420),METAL),lth=m.mat(col(0x161210)),skn=m.mat(col(0x4a3020),SKIN),stl=m.mat(col(0x8a8a92),METAL),shf=m.mat(col(0x1a120c)),
   pc=m.mat(col(0x9a1222),CLOTH),pe=m.mat(col(0x120c0c)),pp=m.mat(col(0x141010));
  FK kE[2]={{arm,trm,m.mat(col(0x6a0c16),CLOTH),lth,skn,stl,shf,m.mat(col(0x6a0c14),CLOTH),m.mat(col(0x4a0c12)),m.mat(col(0x8a1420),CLOTH),m.mat(col(0x3a3232),METAL),m.mat(col(0x3a080c),CLOTH)},
            {arm,trm,m.mat(col(0x241416),CLOTH),lth,skn,stl,shf,m.mat(col(0x6a0c14),CLOTH),m.mat(col(0x4a0c12)),m.mat(col(0x8a1420),CLOTH),m.mat(col(0x3a3232),METAL),m.mat(col(0x3a080c),CLOTH)}};
  struct Blk{float cx,cz,w,d;};vector<Blk> B;float fx[7]={-150,-95,-40,15,70,125,180};
  for(int i=0;i<7;i++)B.push_back({fx[i]+(H(i+800)-.5f)*10,130+8*H(i+801),mix(24.f,34.f,H(i+802)),mix(10.f,15.f,H(i+803))});
  for(int i=0;i<6;i++)B.push_back({-122+55*i+(H(i+810)-.5f)*12,182+14*H(i+811),mix(28.f,40.f,H(i+812)),mix(12.f,18.f,H(i+813))});
  for(int i=0;i<9;i++)B.push_back({-230+58*i+(H(i+820)-.5f)*20,250+120*H(i+821),mix(30.f,46.f,H(i+822)),mix(14.f,22.f,H(i+823))});
  int n=0,np=0;for(size_t b=0;b<B.size();b++){const Blk&k=B[b];float z0=k.cz-k.d/2;int row=0;
   for(float z=z0;z<k.cz+k.d/2;z+=1.5f,row++)for(float x=k.cx-k.w/2;x<k.cx+k.w/2;x+=1.25f,n++){float uu=(x-k.cx)/(k.w/2),ww=(z-k.cz)/(k.d/2);if(uu*uu*.5f+ww*ww*.6f+.3f*noise(x*.2f,z*.2f)>1.1f)continue;
    float jx=x+(H(n+40000)-.5f)*.55f+.05f*sin(t*1.3f+n),jz=z+(H(n+41000)-.5f)*.55f;TP P;P.det=k.cz<170?1:0;P.shield=row<3?H(n+42000)<.9f:H(n+42000)<.4f;P.tilt=row<2?.55f+.1f*sin(t*.8f+n*.3f):(H(n+42100)-.5f)*.2f;P.t=t;P.raise=.03f*sin(t*1.1f+n);
    trooper(m,V(jx,ground(jx,jz),jz),PI/2+(H(n+43000)-.5f)*.3f,mix(.97f,1.05f,H(n+44000)),kE[int(H(n+45000)*2)%2],P,n+50000);}
   for(float x=k.cx-k.w/2+2;x<k.cx+k.w/2-1;x+=mix(4.f,6.5f,H(np+46000)),np++){float jz=z0-.6f;pennant(m,V(x,ground(x,jz),jz),mix(5.6f,7.4f,H(np+47000)),mix(3.2f,4.4f,H(np+47100)),t,np,pp,pc,pe);}
   pennant(m,V(k.cx,ground(k.cx,k.cz),k.cz),9.5f,5.f,t,np+900,pp,pc,pe);if(b<7)for(int s2=-1;s2<=1;s2+=2){float bx=k.cx+s2*k.w/3;pennant(m,V(bx,ground(bx,z0+2),z0+2),8.5f,4.6f,t,np+950+s2,pp,pc,pe);}}
  fprintf(stderr,"enemy: %d soldiers, %d pennants\n",n,np);}}
inline void setup(Renderer&R){R.E.sky=true;R.E.skyF=skyF;R.E.sun=sunDir();R.E.sunC=col(0xffb470)*3.4f;R.E.sunR=.012f;R.E.skyK=.85f;
 R.E.hazeK=1.f/5200;R.E.hazeY0=-36;R.E.hazeHs=200;R.E.hazeF=hazeF;R.E.dustK=.0035f;R.E.dustHs=5;R.E.dustY0=-36;R.E.dustC=col(0x8a7058)*.38f;R.E.amb=V(.010f,.010f,.013f);}
inline void aim(Renderer&R,float push=0){V c(0,0,-push);R.aim(c,c+V(0,100*tan(PITCH),100),HFOV);}
}
