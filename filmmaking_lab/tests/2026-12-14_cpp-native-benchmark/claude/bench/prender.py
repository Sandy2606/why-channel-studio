#!/usr/bin/env python3
"""Parallel frame-range render: prender.py BIN LETTER W H START COUNT WORKERS OUT.mp4 [cwd]"""
import subprocess as sp,sys,time,os,tempfile
b,L,W,H,S,N,K,out=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]),int(sys.argv[7]),sys.argv[8]
cwd=sys.argv[9] if len(sys.argv)>9 else None
t=time.perf_counter(); td=tempfile.mkdtemp(dir='/home/claude/work'); ps=[]
chunk=(N+K-1)//K
for k in range(K):
    s=S+k*chunk; c=min(chunk,S+N-s)
    if c<=0: break
    seg=f'{td}/s{k}.mp4'
    r=sp.Popen(([b] if L=='-' else [b,L])+[str(W),str(H),str(s),str(c)],stdout=sp.PIPE,stderr=sp.DEVNULL,cwd=cwd)
    f=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-framerate','24','-i','-','-c:v','libx264','-preset','fast','-crf','16','-pix_fmt','yuv420p','-threads','1',seg],stdin=r.stdout); r.stdout.close(); ps.append((r,f,seg))
for r,f,_ in ps: r.wait(); f.wait()
open(f'{td}/l.txt','w').write(''.join(f"file '{seg}'\n" for *_,seg in ps))
sp.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',f'{td}/l.txt','-c','copy','-movflags','+faststart',out],check=True)
dt=time.perf_counter()-t; print(f'{out} {W}x{H} frames={N} workers={K} wall={dt:.2f}s per_frame={dt/N:.3f}s fps={N/dt:.2f}')
