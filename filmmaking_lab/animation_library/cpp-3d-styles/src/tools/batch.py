import subprocess as sp,json,time,glob,sys
n,binn,W,H,N=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
r=json.load(open(f'/tmp/ex/{n}/recipe.json'));L=r['id'][-1];d=glob.glob(f'/tmp/ex/{n}/src/*/')[0]
t=time.perf_counter();b=sp.run([d+binn,L,str(W),str(H),'48',str(N)],capture_output=True).stdout;dt=time.perf_counter()-t
assert len(b)==W*H*3*N;print(n,binn,W,H,N,'frames total',round(dt,2),'per frame',round(dt/N,3))
