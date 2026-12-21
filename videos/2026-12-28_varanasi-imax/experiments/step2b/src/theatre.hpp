// A premium large-format auditorium (our own design): a 26 x 18.2 m screen (1.43) at z = 0 facing -z,
// 20 stadium rows, side aisles with electric-blue step lights, gold wall sconces, navy velvet seats.
// The screen is both visible geometry and a textured area light (texture 0).
#pragma once
#include "people.hpp"
namespace th{
const float SW=26,SH=26/1.43f,SY=1.6f;
inline float rowZ(int i){return -7.f-i*1.15f;}
inline float rowY(int i){return i<2?0.f:(i-1)*.48f;}
enum Crowd{SIT,LOOKUP,STAND};
inline bool warm=false;   // warm palette: obsidian room, burgundy seats, antique gold, a faint deep-teal accent instead of electric blue
inline void build(Mesh&m,Crowd crowd,float screenK,V skip=V(1e9f)){
 unsigned dk=m.mat(col(warm?0x0a0b0e:0x0e0d12)),wall=m.mat(col(warm?0x120f10:0x17151b)),fin=m.mat(col(warm?0x1a1516:0x221e26)),carpet=m.mat(col(warm?0x1e1214:0x1d1820)),riser=m.mat(col(warm?0x140e10:0x15131a)),
  seat=m.mat(col(warm?0x401b24:0x14204a),VELVET),seatD=m.mat(col(warm?0x2c1219:0x0c1230),VELVET),arm=m.mat(col(warm?0x120c0c:0x101014)),gold=m.mat(col(warm?0xd9a441:0xffb24a),GLOW,-1,warm?3.5f:5.f),blue=m.mat(col(warm?0x17434a:0x2a66ff),GLOW,-1,warm?1.f:11.f),
  scr=m.mat(V(1),SCREEN,0,screenK),mask=m.mat(col(0x050506));
 // screen, masking and the room
 m.quadUV(V(-SW/2,SY,0),V(SW/2,SY,0),V(SW/2,SY+SH,0),V(-SW/2,SY+SH,0),scr);
 m.quad(V(-17,0,.05f),V(17,0,.05f),V(17,26,.05f),V(-17,26,.05f),mask);
 m.quad(V(-17,0,0),V(-17,0,-34),V(17,0,-34),V(17,0,0),carpet);           // floor
 m.quad(V(-17,26,0),V(17,26,0),V(17,26,-34),V(-17,26,-34),dk);           // ceiling
 m.quad(V(-17,0,-33),V(17,0,-33),V(17,26,-33),V(-17,26,-33),wall);       // back wall
 for(int s:{-1,1}){float x=s*17;m.quad(V(x,0,0),V(x,26,0),V(x,26,-34),V(x,0,-34),wall);
  for(float z=-.8f;z>-33;z-=1.25f)m.box(V(x-s*.18f,13,z),V(.18f,13,.22f),fin);                          // acoustic fins
  for(float z=-4;z>-31;z-=6.5f){m.box(V(x-s*.42f,9.5f,z),V(.04f,2.2f,.09f),gold);}                         // gold sconces
  m.box(V(x-s*.40f,21.5f,-17),V(.03f,.05f,16.5f),blue);}                                                   // blue cove line
 for(float z=-3;z>-32;z-=5.f)m.box(V(0,25.6f,z),V(15.5f,.25f,1.6f),fin);                                   // ceiling clouds
 m.box(V(0,.32f,-.6f),V(14.f,.02f,.02f),blue);m.box(V(0,SY-.12f,-.04f),V(13.2f,.015f,.015f),gold);   // stage edge and screen sill
 {unsigned star=m.mat(col(0xffc987),GLOW,-1,9.f);for(int i=0;i<520;i++){float x=mix(-16.5f,16.5f,H(i+3000)),z=mix(-1.f,-32.5f,H(i+3100));m.box(V(x,25.45f,z),V(.035f,.02f,.035f),star);}}   // star ceiling
 int fig=0;Kit kits[6];V cl[6]={col(0x1a1a1e),col(0x2c2622),col(0x3a3a46),col(0x47301f),col(0x461a1c),col(0x8c8a86)},sk[4]={col(0x6a432c),col(0x5a3622),col(0x7a5038),col(0x4a2c1c)};
 for(int i=0;i<6;i++){kits[i]={m.mat(cl[i],CLOTH),m.mat(cl[(i+2)%6],CLOTH),m.mat(sk[i%4],SKIN),m.mat(col(0x120e0c),SKIN),m.mat(col(0x777777)),m.mat(col(0x333333)),m.mat(cl[i])};kits[i].helmet=true;}
 for(int i=0;i<20;i++){float z0=rowZ(i),y=rowY(i);
  m.box(V(0,y/2-.01f,z0-.575f),V(16.9f,y/2+.01f,.575f),riser);
  m.box(V(0,y+.01f,z0-.02f),V(12.2f,.012f,.018f),blue);                                                     // LED line on every riser nose
  for(int s:{-1,1})for(int k=0;k<2;k++){float zs=z0-k*.575f,ys=y+(k?.24f:0);m.box(V(s*14.4f,ys/2,zs-.29f),V(2.1f,ys/2+.01f,.29f),riser);m.box(V(s*14.4f,ys+.012f,zs-.01f),V(2.0f,.01f,.012f),blue);}
  for(float x=-11.8f;x<11.9f;x+=.62f){float zc=z0-.55f;m.box(V(x,y+.42f,zc),V(.27f,.07f,.25f),seat);m.box(V(x,y+.78f,zc-.38f),V(.27f,.36f,.06f),seatD);m.box(V(x+.31f,y+.62f,zc-.05f),V(.03f,.06f,.26f),arm);
   int id=i*64+int((x+12)*3);if(length(V(x,y+1.f,zc)-skip)>(crowd==STAND?1.5f:.9f)&&H(id+5)<(crowd==STAND?.82f:.74f)){Kit&k=kits[crowd==STAND?int(H(id+6)*5)%5:int(H(id+6)*6)];k.helmet=false;Pose P;P.det=1;
    if(crowd==STAND){P.up=mix(.7f,1.f,H(id+7));P.upL=H(id+8)<.6f?mix(.6f,1.f,H(id+9)):.1f;figure(m,V(x,y,zc+.18f),-PI/2+(H(id+10)-.5f)*.3f,mix(.92f,1.06f,H(id+11)),k,P,id);}
    else{P.seated=true;P.lean=crowd==LOOKUP?-.25f:mix(-.05f,.12f,H(id+12));P.up=crowd==LOOKUP&&H(id+13)<.12f?.55f:0;figure(m,V(x,y+.02f,zc-.08f),-PI/2+(H(id+10)-.5f)*.15f,mix(.92f,1.06f,H(id+11)),k,P,id);}
    // hair on top of heads
    fig++;}}}
 fprintf(stderr,"audience: %d\n",fig);}
inline void lights(Renderer&R,float screenK){R.rl.push_back(rectL(V(-SW/2,SY+SH,0),V(SW/2,SY+SH,0),V(-SW/2,SY,0),0,V(1),screenK));
 for(int s:{-1,1})for(float z=-4;z>-31;z-=6.5f)R.pl.push_back({V(s*16.4f,9.5f,z),col(0xffb24a)*(warm?.55f:.9f)});
 R.E.amb=V(.004f,.0042f,.0055f);}
}
