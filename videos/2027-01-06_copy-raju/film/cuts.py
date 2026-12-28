# One cut list for both languages: named moments (A) from the voice, then the shots. load(lg) -> A, SHOTS, J
import json
def load(LG):
    J=json.load(open(f'film/time_{LG}.json'));S=lambda k:J['p'][k][1];E=lambda k:J['p'][k][2];W=lambda k,i:J['w'][k][i][1];te=LG=='te'
    K=json.load(open('film/v1/time_te.json'));s=lambda k:K['p'][k][1];e=lambda k:K['p'][k][2];w=lambda k,i:K['w'][k][i][1]   # v1 = the timing the opening poses were made for
    D=J['dur']
    N=dict(lift=(2,1),tL=(3,2),rem=(4,4),bank=(8,8),nocopy=(9,9),draw=(10,10),num=(11,11),beaut=(12,12),but=(13,13),name=(14,14),sees=(15,15),two=(17,16),which=(18,17),cant=(19,18),vis=(20,19),hide=(22,20),
        inside0=(23,22),noink=(25,23),thick=(26,24),thin=(27,25),look=(29,26),blank=(30,27),up=(32,29),reveal=(33,30),more=(34,31),less=(35,32),wmk=(37,33),giveup=(38,34),fdraw=(39,35),here=(41,36),shop=(42,37),rnd=(43,38),win=(44,39),
        now=(45,40),tri=(46,41),photo=(47,42),ptilt=(48,43),friend=(49,44),turn=(50,45),no=(51,46),thats=(52,47),notnote=(53,48),pnote=(54,49),thr=(55,50),blueS=(59,52),rnote=(61,53),any=(62,54),still=(63,55),
        won=(64,56),dark=(65,57),know=(68,58),lines=(69,59),touch=(71,60),n1=(72,61),n2=(73,62),n3=(74,63),n4=(75,64),n5=(76,65),five=(77,66),finger=(79,67),see=(80,68),notlook=(81,69),test=(82,70),fooled=(83,71),
        lifts=(85,72),bends=(86,73),feels=(87,74),clook=(88,75),does=(90,76),game=(92,77),three=(93,78),nums=(95,79),so=(97,80),memo=(98,81),real=(99,82),fake=(100,83),comm=(101,84),dont=(102,85),then=(103,86),again=(104,87))
    A={k:S(v[0 if te else 1]) for k,v in N.items()};A.update({k+'E':E(v[0 if te else 1]) for k,v in N.items()});A['end']=D
    if te:A.update(q0=S(1),tR=W(3,1),lq=S(5),rq=W(5,2),tell=S(6),tellW=W(6,2),CZ=E(6)+.22,BW=W(8,3),CR=W(14,2)-.12,rj=W(14,3),fl2=W(14,1),copied=S(16),mari=S(21),hideE=E(22),inside=W(24,4),knowA=S(67),green=S(58),greenS=S(57),blue=S(60),lady=S(66)+.45,cnt=S(96),mark=S(91),wont=S(84),pnE=E(54))
    else:A.update(q0=2.12,tR=S(3),lq=S(6),rq=S(7),tell=E(7)-.12,tellW=E(7)+.12,CZ=E(7)+.40,BW=W(8,10),CR=W(14,1)-.12,rj=W(14,2),fl2=W(14,0),copied=W(15,5),mari=S(20),hide=S(21),hideE=E(21),inside=W(22,10),knowA=S(58),green=W(51,2),greenS=S(51),blue=W(52,2),lady=W(57,5),cnt=W(79,8),mark=E(76)-.30,wont=W(71,4),pnE=E(49))
    A.update(C2=A['tL']-.38,CD=A['nocopy']-.28,CO=A['but']-.22);a=A;R=[]
    def sh(name,t0,src,keys,z=(1.,1.04),c=(.5,.5),c1=None,**k):R.append(dict(n=name,t0=t0,src=src,keys=keys,z=z,c=c,c1=c1 or c,**k))
    o3,o4,o5r,o6=s(3),s(4),w(5,2),s(6)
    sh('o1',0,'shop1',[(0,0),(1.15,1.15)],(1,1.03));sh('sniff',1.15,'sniff',[(1.15,0),(2.10,1.0)],(1.10,1.16),(.5,.52))
    sh('o2',2.10,'shop1',[(2.10,s(1)-.05),(a['lift']-.06,s(2)-.06),(a['lift']+.6,s(2)+.6),(a['C2'],s(3)-.39)],(1.08,1.0))
    sh('o3',a['C2'],'shop2',[(a['C2'],o3-.38),(a['tL'],o3),(a['tR'],w(3,1)),(a['tR']+.45,w(3,1)+.45),(a['rem']-.05,o4-.05)]+([(a['remE'],e(4)),(a['lq']-.12,s(5)-.12),(a['rq']-.05,o5r-.05)] if te else [(a['lq']-.13,s(5)-.13),(a['lq']+.2,s(5)+.2),(a['rq']-.05,o5r-.05),(a['tell']-.15,o6-.15)])+[(a['tell'],o6),(a['tellW'],w(6,2)),(a['CZ'],e(6)+.2)],special='shop2')
    sh('zoom',a['CZ']+.42,None,[],special='zoom')
    sh('desk',a['CD'],'desk',[(a['CD'],s(9)-.28),(a['CD']+.5,s(9)+.22),(a['draw']-.6,s(10)-.6),(a['draw']-.05,s(10)-.05),(a['drawE']+.2,e(10)+.25),(a['num'],s(11)),(a['num']+.45,s(11)+.45),(a['beaut']-.05,s(12)-.05),(a['beaut']+.4,s(12)+.4)],special='desk')
    sh('opp',a['CO'],'opp',[(a['CO'],s(13)-.22),(a['but']+.46,s(13)+.46),(a['name']-.1,s(14)-.1),(a['fl2']-.05,w(14,1)-.05),(a['CR'],w(14,2)-.13)],special='opp')
    sh('raju',a['CR'],'raju',[(a['CR'],w(14,2)-.12),(a['rj']-.08,w(14,3)-.08),(a['sees']-.1,max(w(14,3)+.6,w(14,3)+a['sees']-.1-a['rj']))],special='raju')
    sh('rcopy',a['sees']-.1,'rcopy',[(a['sees']-.1,0),(a['copied']-.03,.70),(a['two']-.03,1.36),(a['two']+.65,2.03),(a['two']+1.1,2.4)],(1.0,1.07),(.5,.62))
    sh('shuffle',a['which']-.08,'shuffle',[(a['which']-.08,0),(a['which']+1.0,1.4)],(1.22,1.34),(.5,.44))
    sh('fan',a['vis']-.12,'fan',[(a['vis']-.12,0),(a['vis']+.62,.9)],(1.0,1.08),(.5,.45))
    sh('peek',a['hide']-.05,'peek',[(a['hide']-.05,0),(a['hide']+.55,.6)],(1.05,1.15),(.5,.42))
    sh('relief',a['inside0']-.12,'relief',[(a['inside0']-.12,0),(a['inside']-.08,.05),(a['inside']+.80,1.)],(1.02,1.10),(.5,.42),special='relief')
    sh('hold',a['look']-.10,'hold',[(a['look']-.1,0),(a['look']+.25,.36),(a['blank']+.35,1.0),(a['up']-.02,1.6),(a['up']+.36,1.95),(a['reveal']-.05,2.11)],(1.0,1.10),(.5,.45))
    sh('light',a['reveal']-.05,'light',[(0,0)],(1.30,1.0),(.5,.36),special='light')
    sh('hold2',a['wmk']-.08,'hold',[(a['wmk']-.08,2.14),(a['wmk']+.3,2.75)],(1.25,1.36),(.5,.27))
    sh('rthink',a['giveup']-.12,'rthink',[(a['giveup']-.12,0),(a['fdraw']-.08,1.45)],(1.05,1.12),(.5,.4))
    sh('rdraw',a['fdraw']-.08,'rdraw',[(a['fdraw']-.08,0),(a['fdraw']+1.45,1.05),(a['fdraw']+1.8,1.4)],(1.16,1.24),(.42,.44))
    sh('nod',a['here']-.08,'nod',[(a['here']-.08,0),(a['shop']-.05,.36),(a['shop']+.95,1.25)],(1.0,1.08),(.5,.42))
    sh('laugh',a['rnd']-.10,'laugh',[(a['rnd']-.1,0),(a['win']-.12,.01),(a['now']-.12,1.2)],(1.08,1.2),(.5,.36))
    sh('phone',a['now']-.12,'phone',[(a['now']-.12,0),(a['tri']-.03,.02),(a['photo']-.02,.45),(a['photoE']-.18,1.15),(a['ptilt'],1.35),(a['ptilt']+.45,1.80),(a['ptilt']+.95,2.40),(a['friend']+.1,2.6),(a['turn']-.05,2.84),(a['turn']+.32,3.18),(a['turn']+.45,3.4),(a['turn']+.85,3.82)],(1.0,1.05),(.55,.45),punch=[(a['no']-.05,1.55,(.60,.50))])
    sh('photo',a['thats']-.08,'photo',[(a['thats']-.08,0),(a['thats']+.35,.3),(a['pnote']-.02,.94),(a['pnote']+.35,1.32),(a['thr']-.12,1.75)],(1.02,1.10),(.5,.44))
    sh('thread',a['thr']-.12,'thread',[(a['thr']-.12,0),(a['greenS']-.25,.98),(a['greenS'],1.15),(a['green']+.15,1.5),(a['blueS']-.02,1.94),(a['blue']+.2,2.45),(a['rnote']-.1,2.74)],(1.0,1.12),(.45,.45))
    sh('two',a['rnote']-.1,'two',[(a['rnote']-.1,0),(a['any']-.1,.55),(a['still'],1.9),(a['still']+.15,2.1)],(1.0,1.05),(.5,.45),punch=[(a['still']-.03,1.32,(.45,.60))])
    sh('rsad',a['still']+.42,'rsad',[(a['still']+.42,.12),(a['won']-.12,.95)],(1.18,1.24),(.5,.38))
    sh('won',a['won']-.12,'three',[(a['won']-.12,0),(a['won']+.4,.7)],(1.05,1.14),(.5,.46))
    sh('black',a['dark']-.02,None,[],special='black')
    sh('lady',a['lady'],'lady',[(a['lady'],.18),(a['knowA']-.1,.95),(a['knowA']+1.1,2.0),(a['lines']-.1,2.4)],(1.0,1.10),(.5,.5))
    sh('touch',a['lines']-.10,'touch',[(a['lines']-.1,0),(a['touch']+.1,.05)]+[(a[f'n{i+1}'],.5*i+.42) for i in range(5)]+[(a['n5']+.35,2.8),(a['n5']+.72,3.2)],(1.0,1.08),(.4,.5))
    sh('smile',a['finger']-.10,'ladysmile',[(a['finger']-.1,0),(a['finger']+.8,.9),(a['finger']+1.3,.9),(a['finger']+1.31,.45),(a['finger']+1.8,.9)],(1.10,1.16),(.5,.36))
    sh('eyes',a['see']-.10,'shop2',[(a['see']-.1,o4),(a['notlook'],o4+.5),(a['test']-.05,o4+1.),(a['test']-.04,o6),(a['test']+.1,w(6,2)),(a['fooled']-.1,w(6,2)+.5)],(1.10,1.24),(.5,.47))
    sh('fooled',a['fooled']-.10,'laugh',[(a['fooled']-.1,.0),(a['wont']-.08,1.1)],(1.1,1.16),(.5,.36),memory=True)
    sh('wont',a['wont']-.08,'shop1',[(a['wont']-.08,s(1)-.1),(a['lifts']-.1,s(1)+1.0)],(1.14,1.22),(.5,.5))
    sh('c1',a['lifts']-.10,'shop1',[(a['lifts']-.1,s(2)-.02),(a['lifts']+.7,s(2)+.75)],(1.0,1.05),(.5,.4))
    sh('c2',a['bends']-.10,'shop2',[(a['bends']-.1,s(3)-.03),(a['bends']+.22,s(3)+.3),(a['bends']+.55,w(3,1)+.32)],(1.05,1.10),(.5,.6))
    sh('c3',a['feels']-.10,'feel',[(a['feels']-.1,0),(a['feels']+.6,.85)],(1.12,1.24),(.62,.6))
    sh('clook',a['clook']-.12,'rcopy',[(a['clook']-.12,.25),(a['clook']+1.15,2.02),(a['clook']+1.5,2.4)],(1.02,1.10),(.5,.6))
    sh('jam',a['does']-.10,'rjam',[(a['does']-.1,0),(a['mark']-.12,1.5 if te else 1.25)],(1.08,1.2),(.5,.55))
    sh('mark',a['mark']-.12,'mark',[(a['mark']-.12,0),(a['mark']+.05,.27),(a['mark']+.62,.9)],(1.0,1.08),(.5,.45))
    sh('three',a['game']-.12,'three',[(a['game']-.12,0),(a['game']+.5,.7)],(1.0,1.05),(.5,.455))
    sh('pile',a['nums']-.10,'pile',[(a['nums']-.1,0),(a['cnt']-.1,.72),(a['cnt']+.1,.95)],(1.0,1.10),(.5,.45))
    sh('memo',a['so']-.10,'shop1',[(a['so']-.1,s(2)-.05),(a['so']+.6,s(2)+.6),(a['real']-.2,s(2)+.9)],(1.0,1.06),(.5,.4),memory=True)
    sh('eyes2',a['real']-.14,'shop2',[(a['real']-.14,s(5)-.12),(a['real']+.15,s(5)+.17),(a['fake']-.08,o5r-.05),(a['fake']+.2,o5r+.23),(a['comm']-.1,o6-.13),(a['dont']-.1,o6+.3),(a['dont']+.05,w(6,2)),(a['then'],w(6,2)+.5)],(1.12,1.18),(.5,.5))
    sh('back',a['then']-.06,'shop1',[(a['then']-.06,.95),(D-.52,.72),(D-.10,0.)],(1.08,1.0))
    R.sort(key=lambda r:r['t0'])
    for r in R:                                         # drop key times that the new pace has overtaken
        k=[]
        for q in r['keys']:
            if not k or q[0]>k[-1][0]+.02:k.append(q)
        r['keys']=k
    for i,r in enumerate(R):r['t1']=R[i+1]['t0'] if i+1<len(R) else D
    return A,R,J
if __name__=='__main__':
    import sys
    for l in('te','en'):
        A,R,J=load(l);print(l,J['dur'],len(R))
        for r in R:
            ks=[k[0] for k in r['keys']];bad=[i for i in range(1,len(ks)) if ks[i]<=ks[i-1]]
            print(' ',r['n'],round(r['t0'],2),round(r['t1']-r['t0'],2),'BAD keys' if bad else '','SHORT' if r['t1']-r['t0']<.5 else '')
