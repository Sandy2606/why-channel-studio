import subprocess,numpy as np,json,re,difflib
from faster_whisper import WhisperModel
P=["Your movie comes out tomorrow!","You've put millions into it.","But...","what if somebody copies it at the very first show?","Your movie itself has to tell you...","which theater it was copied in.","How?","Here's a challenge for you too!","We've hidden a secret number in this video.","The moment you spot it, comment it!","Okay...","first, you have to send the movie to the theaters.","So what if someone steals the file on the way?","So you... lock the file.","Now even if they steal it... there's nothing to see.","But there's a catch.","The theaters can't see it either!","So you send","a separate digital key to each screen.","It won't work on the screen next door.","And once its time is up...","it won't work here either!","The lights go down.","Your movie begins!","Phew...","so you're safe now?","Look...","somebody just took out a phone!","Now what do you do?","Write the theater's name right on the screen?","Hey... it's blocking the movie!","And the thief...","will just wipe it off.","So you hide","a mark nobody can see.","All the while the movie plays... the machine there keeps mixing its own number, and the time, into the picture.","It's called... a forensic watermark.","Here.","We've hidden a mark in this picture.","Can you see it?","And if the phone shakes and ruins the picture?","That's why","the mark isn't in just one frame...","it keeps coming back, through the whole movie.","Okay...","and what if there's no picture at all?","Now listen.","We hid a mark in this sound too!","You heard it...","you just couldn't tell.","The next day.","Your movie...","is on everyone's phones!","Now pull the mark out of that copy.","No name.","No city.","A machine number,","and a time.","But... your list says where every machine is!","Which of these three... did your stolen copy come from?","Not the first...","different machine.","The third?","Right machine...","wrong time.","So...","it's the second!","You got it!","Think we made all this up?","In 2016, it really happened... to the Indian film 24, starring Suriya!","And in a report by a company called Qube...","it was Bengaluru, screen three,","the 9:45 morning show!","So...","which seat was he in?","That, nobody can tell.","Everyone in the hall watched the same screen.","The mark gives away the theater...","not the person.","As for the thief...","he thought he was taking home a movie.","It was... evidence!","So...","did you find the number we hid?","If you did, comment it!","Didn't find it?","You saw it...","you just didn't notice.","Here's a small clue...","not on the screen...","look on the seats!"]
assert len(P)==91
m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=2);nz=lambda s:re.sub(r"[^a-z0-9]","",s.lower());out=[];words=[]
for tk,(f,lo,hi) in enumerate((('raw_en.mp3',0,46),('raw_en2.mp3',46,91))):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
    r,_=m.transcribe(a,beam_size=5,word_timestamps=True,condition_on_previous_text=False,initial_prompt="Suriya, Qube, Bengaluru, forensic watermark.")
    w=[(nz(x.word),x.start,x.end) for s in r for x in s.words if nz(x.word)];print(' '.join(x[0] for x in w))
    T=[(nz(x),i) for i in range(lo,hi) for x in P[i].split() if nz(x)];sm=difflib.SequenceMatcher(None,[x[0] for x in T],[x[0] for x in w],autojunk=False);mp={}
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op=='equal' or (op=='replace'):
            for q in range(i1,i2):mp[q]=min(j2-1,j1+int((q-i1)*(j2-j1)/(i2-i1)))
        if op!='equal':print('DIFF',[x[0] for x in T[i1:i2]],[x[0] for x in w[j1:j2]])
    db=20*np.log10(np.sqrt((a[:len(a)//160*160].reshape(-1,160)**2).mean(1))+1e-9)
    sp=[]
    for i in range(lo,hi):
        q=[mp[k] for k,x in enumerate(T) if x[1]==i and k in mp];sp.append([w[min(q)][1],w[max(q)][2]])
    # put each cut in the quietest place between the two phrases
    n=len(sp);cut=[]
    for j in range(n-1):
        c0=int((sp[j][1]-.18)*100);c1=int((sp[j+1][0]+.18)*100);c1=max(c1,c0+8);e=np.convolve(db,np.ones(3)/3,'same')[c0:c1];th=max(-44,e.min()+3);low=np.where(e<th)[0]
        # longest low run
        runs=np.split(low,np.where(np.diff(low)>1)[0]+1);b=max(runs,key=len);cut.append((c0+b[0],c0+b[-1]+1))
    on=np.where(db>-41)[0]
    for j in range(n):
        s=(cut[j-1][1] if j else on[0])/100;e=(cut[j][0] if j<n-1 else on[-1]+1)/100;out.append([lo+j,s,e,P[lo+j]])
    words+= [[tk]+list(x) for x in w]
json.dump(out,open('chunks_en.json','w'));json.dump(words,open('words_en.json','w'))
for i,(k,s,e,t) in enumerate(out):
    nx=out[i+1][1]-e if i<90 else 0;print(k,round(s,2),round(e,2),'gap',round(nx,2),t[:44])
