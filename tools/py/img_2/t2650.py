from k import *
a=load(2650); o=a.copy()
tops=[3,36,69,102,135,168]
lab=[('전체','격검'),('저격봉','발톱'),('신궁','파장'),('거탑','폭통'),('위성','강완'),('전체',None)]
for r,t in enumerate(tops):
    for c in range(2):
        s=lab[r][c]
        if s is None: continue
        X=c*128
        if s=='전체':
            x0,x1=X+14,X+116
        else:
            x0,x1=X+50,X+116
        o[t+2:t+31,x0:x1+1,:3]=0
        cx=X+65 if s=='전체' else (X+84 if c==0 else X+80)
        o=put(o,s,cx,t+10,fk='H',ink=16 if s=='전체' else 15,maxw=60,fill=(1,1,1),spacing=1)
save(2650,o); grid(o,(0,0,255,205),'r2650',3)
