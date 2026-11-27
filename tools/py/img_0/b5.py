from lib import *
import sys
K=(0,0,0); Wt=dict(fill=(255,255,255))
CH={4413:('히드라의 머리'),4502:'검은 피트',4594:'결전! 메두사',4686:'초기화 폭탄의 공포',4830:'오럼의 위협',4939:'빛의 전차',5106:'세 가지 시련'}
def chap(i):
    a=load(i); clear(a,(0,13,255,50),'c',K); clear(a,(70,6,255,13),'c',K)
    draw(a,CH[i],(3,22,250,41),font='M',align='l',outline=(255,255,255),t=0.4,**Wt); return a
BL={5017:'혼을 먹는 괴물',5188:'명부신 하데스',5348:'사신 판도라',5502:'강력의 로카',5533:'가짜 파르테나',5561:'진·삼종의 신기',
    5659:'히드라의 머리',5698:'빅 사신',6055:'정적의 아론',6185:'오럼 요새 리액터',6450:'여전사 판도라'}
def blmask(a,x0,x1):
    m=np.zeros(a.shape[:2],bool)
    r=a[10:49,x0:x1]
    m[10:49,x0:x1]=(r[...,3]>0.55)&(r[...,:3].mean(-1)>0.7)
    return ndi.binary_dilation(m,iterations=1)
def blmask2(a):
    m=np.zeros(a.shape[:2],bool); r=a[14:49,0:30]
    m[14:49,0:30]=(r[...,3]>0.55)&(r[...,:3].mean(-1)>0.7)
    return ndi.binary_dilation(m,iterations=1)
def bl(i):
    a=load(i); m=blmask(a,26,256)|blmask2(a); inpaint(a,m,300)
    draw(a,BL[i],(30,19,252,45),font='M',outline=(255,255,255),t=0.4,glow=((40,20,60),1.0,0.6,1,1),**Wt); return a
def r5296():
    a=load(5296); m=blmask(a,0,64); inpaint(a,m,300); return a
def r4363():
    a=load(4363); clear(a,(90,20,127,42)); draw(a,'이거',(97,25,127,37),align='l',cond_min=1,**Wt); return a
for k in sys.argv[1:]:
    i=int(k)
    if i in CH: a=chap(i)
    elif i in BL: a=bl(i)
    else: a=globals()['r%d'%i]()
    preview(i,a,2 if a.shape[0]>=128 else 3,(200,60,160)); save(i,a)
