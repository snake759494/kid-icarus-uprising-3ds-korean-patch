from lib import *
import sys
K=(0,0,0); Wt=dict(fill=(255,255,255))
BW=dict(fill=(0,0,0),outline=(255,255,255),t=2)
def r1465():
    a=load(1465); clear(a,(50,0,210,31),'c',K); draw(a,'먼 사람과',(62,8,194,28),**Wt); return a
def r1584():
    a=load(1584); clear(a,(70,0,190,31),'c',K); draw(a,'룰',(100,6,156,27),**Wt); return a
def r1480():
    a=load(1480); clear(a,(0,0,255,127))
    draw(a,'배틀 로얄',(4,14,251,60),**BW); draw(a,'천사의 강림',(14,80,242,124),**BW); return a
def r1503():
    a=load(1503); m=np.zeros(a.shape[:2],bool); m[2:30,24:112]=True
    m&=a[...,3]>0.5; inpaint(a,m)
    draw(a,'친구 목록',(30,8,108,23),fill=(255,255,255),outline=(205,95,10),t=1.2); return a
def banner(i,box,s,rb):
    a=load(i); m=textmask(a,box); x0,y0,x1,y1=rb; m[y0:y1+1,x0:x1+1]=True; inpaint(a,m,400)
    x0,y0,x1,y1=box
    draw(a,s,(x0,y0+6,x1,y1),align='r',**BW); return a
def r1588(): return banner(1588,(98,24,254,63),'찜솥의 분화구',(100,23,252,34))
def r1592(): return banner(1592,(172,28,252,63),'은하성',(176,26,252,37))
def r1596(): return banner(1596,(98,26,252,63),'작은 경기장',(100,24,252,37))
for k in sys.argv[1:]:
    i=int(k); a=globals()['r%d'%i](); preview(i,a,3,(200,60,160)); save(i,a)
