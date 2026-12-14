import subprocess as sp, json, time, sys, statistics as st, os, glob
def info(n):
    r=json.load(open(f'/tmp/ex/{n}/recipe.json')); return r['id'][-1], glob.glob(f'/tmp/ex/{n}/src/*/')[0]
def frame(binp,L,W,H,f):
    t=time.perf_counter(); b=sp.run([binp,L,str(W),str(H),str(f),'1'],capture_output=True).stdout; dt=time.perf_counter()-t
    assert len(b)==W*H*3; return dt,b
res={}
for n in sys.argv[2:]:
    L,d=info(n); binp=d+sys.argv[1]
    for W,H in [(540,960),(720,1280),(1080,1920)]:
        ts=[frame(binp,L,W,H,f)[0] for f in (24,72,120)]
        res[f'{n}_{W}x{H}']=[round(x,3) for x in ts]; print(n,W,H,[round(x,2) for x in ts],'mean',round(st.mean(ts),2),flush=True)
json.dump(res,open(f'res_{sys.argv[1]}.json','w'),indent=1)
