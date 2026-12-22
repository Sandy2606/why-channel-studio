import sys;sys.argv=[sys.argv[0],sys.argv[1],'still']
exec(open('film.py').read().split("# ---- captions")[0])
im=ghost(A0,1.0);im=np.clip(im.astype(np.float32)*1.06,0,255).astype(np.uint8)
gr=np.clip((YY-1080)/420,0,1)*np.clip((1920-YY)/200+.55,0,1);im=(im*(1-.80*gr[...,None])).astype(np.uint8)
def line(s,y,px,col):
    f=ImageFont.truetype(FT['d'],px,layout_engine=ImageFont.Layout.RAQM)
    while f.getlength(s)>940: px-=2;f=ImageFont.truetype(FT['d'],px,layout_engine=ImageFont.Layout.RAQM)
    m,_=tim(s,px,col);p=cv2.copyMakeBorder(m,24,24,24,24,cv2.BORDER_CONSTANT);sh=np.clip(cv2.GaussianBlur(p,(0,0),9)*1.7,0,1);x=W//2-p.shape[1]//2;blit(im,sh,INK,x,y-24+5,.9);blit(im,cv2.dilate(p,np.ones((9,9))),INK,x,y-24);blit(im,p,col,x,y-24);return y+m.shape[0]
y=line(T_('A TEMPLE INSIDE','కొండ లోపల'),1235,120 if TE else 100,CRM);line(T_('A MOUNTAIN?','దాగిన గుడి!'),y+34,190 if TE else 150,AMB)
av=cv2.resize(AVT,(150,150),interpolation=cv2.INTER_AREA);av=cv2.resize(rd(R+f"brand/avatars/{'why_telugu_profile_2160.png' if TE else 'why_profile_2160.png'}"),(150,150),interpolation=cv2.INTER_AREA);cm=np.zeros((150,150),np.float32);cv2.circle(cm,(75,75),74,1.,-1,cv2.LINE_AA);cm=cm[...,None];r_=im[270:420,60:210].astype(np.float32);im[270:420,60:210]=(r_*(1-cm)+av*cm).astype(np.uint8)
chip(im,T_('ELLORA','ఎల్లోరా'),235,305,56,1,AMB,bar=False)
cv2.imwrite(f'../cover_Kailasa_{LG.upper()}.jpg',im,[1,94])
