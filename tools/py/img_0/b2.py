from lib import *
import sys
K=(0,0,0); Wt=dict(fill=(255,255,255))
def r747():
    a=load(747); clear(a,(0,0,127,127),'c',K)
    for s,y in [('조작',8),('음량',50),('기타',94)]: draw(a,s,(12,y-2,116,y+30),font='M',outline=(255,255,255),t=0.7,**Wt)
    return a
def r1101():
    a=load(1101); clear(a,(0,0,127,15),'c',K); draw(a,'음량',(40,3,88,12),font='B',**Wt); return a
def btn(a,box,s,ink):
    clear(a,box,'c',K); x0,y0,x1,y1=box; cy=(y0+y1)/2
    draw(a,s,(x0+3,int(cy-ink/2),x1-3,int(cy-ink/2)+ink-1),font='H',**Wt)
def r1117():
    a=load(1117); clear(a,(29,0,124,31),'c',K)
    draw(a,'언제든 통신',(34,9,122,25),**Wt)
    btn(a,(128,4,188,26),'있음',15); btn(a,(193,4,253,26),'없음',15); return a
def r1137():
    a=load(1137); clear(a,(43,0,118,63),'c',K)
    draw(a,'대화',(46,9,108,28),align='l',**Wt); draw(a,'홈',(46,39,108,58),align='l',**Wt)
    btn(a,(121,4,181,26),'있음',15); btn(a,(186,4,246,26),'없음',15)
    btn(a,(121,37,181,59),'파르테나',12); btn(a,(186,37,246,59),'나츄레',12); return a
def r1153():
    a=load(1153); clear(a,(0,0,127,31),'c',K); draw(a,'상하좌우 반전',(1,4,126,30),font='M',outline=(255,255,255),t=0.6,**Wt); return a
def r1072():
    a=load(1072)
    rows=['버튼 배치','상하좌우 반전','추가 옵션','자동 발사','방향 가이드','조준 보조','탄 유도']
    for k,s in enumerate(rows):
        y=32*k
        if k<3: clear(a,(46,y,255,y+31),'c',K); x0=50; x1=250
        else: clear(a,(23,y,151,y+31),'c',K); x0=30; x1=150
        draw(a,s,(x0,y+11,x1,y+27),align='l',**Wt)
    for k in range(4):
        y0=102+32*k; btn(a,(154,y0,201,y0+21),'있음',13); btn(a,(206,y0,253,y0+21),'없음',13)
    clear(a,(18,224,90,255),'c',K); draw(a,'시험',(22,231,88,249),**Wt); return a
for k in sys.argv[1:]:
    i=int(k); a=globals()['r%d'%i](); preview(i,a,3,(200,60,160)); save(i,a)
