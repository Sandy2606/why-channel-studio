"""A real inaudible mark: tiny (about 1 dB) loudness changes in a secret pattern across time and pitch. Read back WITHOUT the original."""
import numpy as np,subprocess,sys,soundfile as sf
from scipy.signal import stft,istft
SR=48000;N=1024;F0,F1=14,190;GF,GT=4,3
def ld(p,a=''):return np.frombuffer(subprocess.run(f'ffmpeg -v error -i {p} {a} -ac 1 -ar {SR} -f f32le -'.split(),capture_output=True,check=True).stdout,np.float32).copy()
from scipy.signal import stft as _s
NT=_s(ld('/home/claude/leak/marks/demo.wav'),SR,nperseg=N,noverlap=N*3//4)[2].shape[1]
BITS=[int(b) for b in format(472,'012b')]
def grid(nt):
    r=np.random.default_rng(20160506);nf=(F1-F0)//GF;nT=nt//GT;pn=r.integers(0,2,(nf,nT))*2-1;who=r.integers(0,len(BITS),(nf,nT));return pn,who
def embed(x,d=1.1):
    f,t,Z=stft(x,SR,nperseg=N,noverlap=N*3//4);pn,who=grid(Z.shape[1]);g=np.zeros(Z.shape)
    s=np.array(BITS)*2-1;c=np.kron(pn*s[who],np.ones((GF,GT)))*d;g[F0:F0+c.shape[0],:c.shape[1]]=c;_,y=istft(Z*10**(g/20),SR,nperseg=N,noverlap=N*3//4);return y[:len(x)]
def read(y):
    best=None
    for o in range(0,768,64):           # find the start
        f,t,Z=stft(y[o:],SR,nperseg=N,noverlap=N*3//4);pn,who=grid(NT);L=20*np.log10(np.abs(Z)+1e-7);nf,nT=pn.shape
        if Z.shape[1]<nT*GT:L=np.pad(L,((0,0),(0,nT*GT-Z.shape[1])),mode='edge')
        A=L[F0:F0+nf*GF,:nT*GT].reshape(nf,GF,nT,GT).mean((1,3))
        k=np.ones(5)/5
        A=A-np.apply_along_axis(lambda v:np.convolve(np.pad(v,2,'edge'),k,'valid'),0,A);A=A-np.apply_along_axis(lambda v:np.convolve(np.pad(v,2,'edge'),k,'valid'),1,A);A=np.clip(A,-6,6)
        z=np.array([(A*pn)[who==b].sum()/np.sqrt((A[who==b]**2).sum()+1e-9) for b in range(len(BITS))]);q=np.abs(z).sum()
        if best is None or q>best[0]:best=(q,z,o)
    z=best[1];return int(''.join('1' if v>0 else '0' for v in z),2),z
if __name__=="__main__":
    R='/home/claude/why-channel-studio/'
    for name,src,ss in(('crowd','sfx/amb/court.mp3',20),('score','music/the_last_threshold.m4a',40),('rain','sfx/rain_light_loop.wav',2)):
        x=ld(R+src,f'-ss {ss} -t 3.4');x*=.25/np.abs(x).max()
        NT=stft(x,SR,nperseg=N,noverlap=N*3//4)[2].shape[1];y=embed(x);sf.write(f'{name}_m.wav',y,SR);sf.write(f'{name}_o.wav',x,SR)
        dd=20*np.log10(np.sqrt(((y-x)**2).mean())/np.sqrt((x**2).mean()));out=[]
        for lab,cmd in(('aac256','-c:a aac -b:a 256k a.m4a'),('aac256+opus96','-c:a libopus -b:a 96k b.webm'),('then aac64','-c:a aac -b:a 64k c.m4a')):
            i={'aac256':f'{name}_m.wav','aac256+opus96':'a.m4a','then aac64':'b.webm'}[lab];subprocess.run(f'ffmpeg -v error -y -i {i} {cmd}'.split(),check=True);v,z=read(ld(cmd.split()[-1]));out.append((lab,v,round(float(np.abs(z).min()),1)))
        print(name,'change',round(dd,1),'dB below the sound |',out,'| unmarked reads',read(x)[0],'weakest',round(float(np.abs(read(x)[1]).min()),1))
