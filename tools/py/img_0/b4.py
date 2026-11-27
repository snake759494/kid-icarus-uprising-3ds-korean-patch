from lib import *
import sys
K=(0,0,0); Wt=dict(fill=(255,255,255))
def r1710():
    a=load(1710); clear(a,(0,10,46,31))
    draw(a,'핸디',(1,13,45,30),fill=(55,55,40),outline=(255,255,255),t=1.5,glow=((0,0,0),1.0,0.6,1,1)); return a
def rank(i):
    a=load(i); clear(a,(14,9,31,31))
    draw(a,'위',(17,17,30,30),fill=(255,255,255),outline=(0,0,0),t=1.2); return a
def r2136(): return rank(2136)
def r2140(): return rank(2140)
def r3687():
    a=load(3687); L=a[...,0]
    m=np.zeros(a.shape[:2],bool); m[20:39,9:54]=True; inpaint(a,m,400)
    draw(a,'바치기',(15,23,49,35),fill=(110,0,0)); return a
def r2144():
    a=load(2144); clear(a,(62,8,116,25),'v')
    draw(a,'나가기',(64,9,113,26),fill=(10,10,10)); return a
def lt(i,box,s,clr=(0,0,127,31)):
    a=load(i); clear(a,clr,'c',K); draw(a,s,box,**Wt); return a
def r3898(): return lt(3898,(30,13,100,29),'강하게')
def r3902(): return lt(3902,(18,13,110,29),'승천필지!')
def r3906(): return lt(3906,(18,13,100,29),'진심도',(0,0,108,31))
def r2460():
    a=load(2460); clear(a,(0,0,127,31),'c',K); draw(a,'이름',(10,3,118,29),font='M',outline=(255,255,255),t=0.7,**Wt); return a
def r2151():
    a=load(2151); clear(a,(0,0,255,31))
    draw(a,'스페셜 보상',(14,2,244,29),grad=[(0,(255,255,90)),(0.5,(240,200,20)),(1,(190,120,0))],outline=(103,35,0),t=1.6); return a
def r2494():
    a=load(2494); clear(a,(0,0,511,63))
    draw(a,'「씨앗 융합」이나 「씨앗 목록」으로 신기로!',(20,24,492,48),fill=(178,35,4),outline=(255,212,178),t=1.5,glow=((90,60,40),1.0,1.0,2,2)); return a
def r3226():
    a=load(3226)
    for (x0,x1,s) in [(35,80,'돌리기'),(99,145,'옮기기'),(161,198,'다가가기'),(217,255,'당기기')]:
        clear(a,(x0,0,x1,17))
        draw(a,s,(x0,1,x1,15),align='l',fill=(30,30,30),outline=(255,255,255),t=1.2)
    return a
for k in sys.argv[1:]:
    i=int(k); a=globals()['r%d'%i](); preview(i,a,4 if a.shape[1]<=128 else 3,(200,60,160)); save(i,a)
