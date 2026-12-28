import json
def load(LG):
    J=json.load(open(f'film/time_{LG}.json'));te=LG=='te';S=lambda k:J['p'][k][1];E=lambda k:J['p'][k][2];W=lambda k,i:J['w'][k][i][1]
    N='hand light tilt edge why trust no real date place shop four pay susp police seized n495 ifnot loss bank noret nomon three got take lets one lift blank see gandhi noink cotton pulp thin pass_ pic two thread green tiltn blue copy nochg three3 eyes finger g1 g2 g3 all5 f500 blind only noo ahm thats all3 stat so notd prot pass3 comm share unsure again'.split()
    T=[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,54,56,57,58,60,61,62,64,65,66,67,68,69,70,72]
    G=[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66]
    A={n:S((T if te else G)[i]) for i,n in enumerate(N)};A.update({n+'E':E((T if te else G)[i]) for i,n in enumerate(N)});A['end']=J['dur']+.25
    if te:A.update(stamp=W(20,6),five=S(53),paper=S(59),lakh=S(63),thick=W(35,2),noteX=W(21,0),cashX=W(22,0),last=S(72))
    else:A.update(stamp=W(19,9),five=W(51,3),paper=W(55,6),lakh=W(58,6),thick=W(34,7),noteX=W(20,1),cashX=W(21,1),last=S(67))
    return A,J
if __name__=='__main__':
    for l in('te','en'):
        A,J=load(l);T=lambda n:next((x[3] for x in J['p'] if x[1]==A[n]),'?')
        print(l,A['end'],[(n,T(n)[:14]) for n in A if not n.endswith('E')and n!='end'])
