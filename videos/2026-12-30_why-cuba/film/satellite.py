import rasterio,numpy as np,cv2
from rasterio.warp import reproject,Resampling,transform_bounds
from rasterio.transform import from_bounds
from rasterio.windows import from_bounds as wfb
U='/vsicurl/https://sentinel-cogs.s3.us-west-2.amazonaws.com/sentinel-s2-l2a-cogs/17/Q/LF/2026/2/S2B_17QLF_20260216_0_L2A/TCI.tif'
def get(b,wd,name):
    X=transform_bounds(4326,3857,*b);h=int(wd*(X[3]-X[1])/(X[2]-X[0]));o=np.zeros((3,h,wd),np.uint8)
    with rasterio.open(U) as s:
        print(s.bounds,transform_bounds(s.crs,4326,*s.bounds))
        q=transform_bounds(4326,s.crs,*b);w=wfb(*q,s.transform);f=max(1,int(w.width/wd));a=s.read(window=w,boundless=False,out_shape=(3,int(w.height/f),int(w.width/f)));win=s.window_transform(w)*rasterio.Affine.scale(w.width/a.shape[2],w.height/a.shape[1])
        reproject(a,o,src_transform=win,src_crs=s.crs,dst_transform=from_bounds(*X,wd,h),dst_crs=3857,resampling=Resampling.cubic)
    cv2.imwrite(name,o.transpose(1,2,0)[...,::-1]);print(name,o.shape)
get((-82.52,23.02,-82.20,23.30),3300,'hav.png')
