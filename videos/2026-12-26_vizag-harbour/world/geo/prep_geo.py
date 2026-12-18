"""Real Vizag for the miniature: terrain heights (AWS Terrain Tiles / SRTM), coastline (Sentinel-2 NDWI, Feb 2026) with the post-1970s outer harbour removed by hand
to the shoreline on the Admiralty chart (1885, corrected to 1952). Model axes: x = north, z = east, scale S horizontally, V vertically; origin at the old river mouth."""
import numpy as np,cv2,json,rasterio,math
from rasterio.warp import transform_bounds
from rasterio.windows import from_bounds
from pyproj import Transformer
S,VV=.5,.60
B='https://sentinel-cogs.s3.us-west-2.amazonaws.com/sentinel-s2-l2a-cogs/44/Q/QE/2026/2/S2C_44QQE_20260220_0_L2A/'
bb=(83.17,17.60,83.42,17.80)
def band(n):
    with rasterio.open(B+n) as d: return d.read(1,window=from_bounds(*transform_bounds('EPSG:4326',d.crs,*bb),d.transform)).astype(np.float32)
t=json.load(open('s2t.json'))['t']; E0,N0=t[2],t[5]
try: ndwi=np.load('ndwi.npy')
except Exception:
    g,n=band('B03.tif'),band('B08.tif'); ndwi=(g-n)/(g+n+1); np.save('ndwi.npy',ndwi)
water=(ndwi>0.0).astype(np.uint8); H_,W_=water.shape
C=lambda p:np.array([[1000+x/2.6,1050+y/2.6] for x,y in p]); 
# natural shore of the 1930s around the entrance (crop coordinates of the working map)
fill=lambda p,v:cv2.fillPoly(water,[np.round(C(p)).astype(np.int32)],v)
fill([(868,475),(905,400),(935,352),(1000,285),(1085,205),(1160,150),(1235,100),(1330,120),(1330,560),(862,548)],1)      # fishing harbour, ore and container berths -> sea
fill([(862,560),(858,600),(866,640),(884,690),(900,735),(1010,800),(1420,800),(1420,560)],1)                             # spit and modern breakwaters -> sea
fill([(830,480),(868,475),(862,530),(830,530)],0)
sea=np.zeros((H_+2,W_+2),np.uint8); w2=water.copy()
cv2.floodFill(w2,sea,(W_-50,H_-300),2); seaM=(w2==2).astype(np.uint8)
# close the entrance: the sea stops at the old mouth
m=C([(850,470),(850,580)]); x=int(m[0][0]); seaM[:,:x][1180:1330,:]*=0 if False else 1
gate=np.zeros_like(seaM); cv2.fillPoly(gate,[np.round(C([(300,300),(850,300),(850,620),(300,620)])).astype(np.int32)],1); seaM[gate==1]=0
seaM[:1100,:1200]=0
n,l,st,_=cv2.connectedComponentsWithStats(seaM); k=1+np.argmax(st[1:,4]); seaM=(l==k).astype(np.uint8); seaM=cv2.medianBlur(seaM,5)
land=1-seaM; n,l,st,_=cv2.connectedComponentsWithStats(land)
for i in range(1,n):
    if st[i,4]<4000: land[l==i]=0
sd=cv2.distanceTransform((1-land).astype(np.uint8),cv2.DIST_L2,5)-cv2.distanceTransform(land.astype(np.uint8),cv2.DIST_L2,5); sd=cv2.GaussianBlur(sd.astype(np.float32),(0,0),1.6)*10*S   # + = seaward, model metres
mo=C([(850,537)])[0]; Em,Nm=E0+mo[0]*10,N0-mo[1]*10; print('mouth UTM',Em,Nm)
# kink where the hand-drawn shore meets the satellite shore: ease it
b=cv2.GaussianBlur(sd,(0,0),11); wm=np.zeros_like(sd); cv2.circle(wm,tuple(int(v) for v in C([(1245,105)])[0]),42,1,-1); wm=cv2.GaussianBlur(wm,(0,0),14); sd=sd*(1-wm)+b*wm
# model raster
CELL=6.; X0,X1,Z0,Z1=-2600.,4600.,-5200.,3400.; nx=int((X1-X0)/CELL)+1; nz=int((Z1-Z0)/CELL)+1
gx,gz=np.meshgrid(X0+np.arange(nx)*CELL,Z0+np.arange(nz)*CELL); Eg=Em+gz/S; Ng=Nm+(gx+8)/S
pxs=((Eg-E0)/10-.5).astype(np.float32); pys=((N0-Ng)/10-.5).astype(np.float32)
SD=cv2.remap(sd,pxs,pys,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
tf=Transformer.from_crs('EPSG:32644','EPSG:4326',always_xy=True); lo,la=tf.transform(Eg,Ng)
dm=json.load(open('dem.json')); Z=dm['Z']; tx=(lo+180)/360*2**Z; ty=(1-np.arcsinh(np.tan(np.radians(la)))/math.pi)/2*2**Z
D=np.load('dem.npy'); D=np.clip(D,0,None); Ds=cv2.GaussianBlur(D,(0,0),9); Dm=cv2.GaussianBlur(D,(0,0),1.6); a=np.clip((Ds-14)/22,0,1); D=Ds*(1-a)+Dm*a
DE=cv2.remap(D.astype(np.float32),((tx-dm['x0'])*256).astype(np.float32),((ty-dm['y0'])*256).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=0)*VV
DE[SD>6]*=0; DE=np.clip(DE,0,None)
print('grid',nx,nz,'max h',DE.max(),'nose',DE[(gx<-300)&(gx>-900)&(gz>-200)].max())
with open('vizag_geo.bin','wb') as f: np.array([nx,nz],np.int32).tofile(f); np.array([X0,Z0,CELL],np.float32).tofile(f); np.round(DE*32).astype(np.int16).tofile(f); np.round(np.clip(SD,-3000,3000)*8).astype(np.int16).tofile(f)
im=cv2.imread('s2.png'); im=im[...,::-1].copy(); 
with open('vizag_sat.bin','wb') as f: np.array([im.shape[1],im.shape[0]],np.int32).tofile(f); np.array([E0,N0,10,Em,Nm,S],np.float64).tofile(f); im.astype(np.uint8).tofile(f)
# preview: north up
v=np.clip(DE/160,0,1); c=cv2.applyColorMap((v*255).astype(np.uint8),cv2.COLORMAP_TURBO); c[SD>0]=(110,70,20); c=np.transpose(c,(1,0,2))[::-1].copy(); 
def mk(x,z,s):
    p=(int((z-Z0)/CELL),int((X1-x)/CELL)); cv2.circle(c,p,5,(255,255,255),-1); cv2.putText(c,s,(p[0]+7,p[1]),0,.6,(255,255,255),2)
mk(-8,0,'mouth'); mk(-175,205,'breakwater'); e=lambda LA,LO:(lambda q:((q[1]-Nm)*S-8,(q[0]-Em)*S))(Transformer.from_crs('EPSG:4326','EPSG:32644',always_xy=True).transform(LO,LA))
for n,LA,LO in(('RK/submarine',17.7176,83.3297),('lighthouse1957',17.6764,83.2927),('Kailasagiri',17.749,83.3422)): q=e(LA,LO); print(n,q); mk(*q,n)
cv2.imwrite('geo.jpg',c[500:,250:])
