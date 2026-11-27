from lib import *
import sys
def r107():
    a=load(107); clear(a,(0,0,127,63),'c',(0,0,0))
    draw(a,'플레이 방법',(3,10,124,38),fill=(255,255,255)); return a
def r201():
    a=load(201); clear(a,(0,0,255,127))
    st=dict(fill=(0,0,0),outline=(255,255,255),t=2,glow=((255,255,255),1.2,1.2,0,0))
    draw(a,'플레이 방법',(20,6,236,36),**st)
    draw(a,'AR 피규어 배틀',(4,47,251,77),**st)
    draw(a,'돌아가기',(50,92,206,122),**st); return a
def r287():
    a=load(287); clear(a,(0,0,255,127))
    st=dict(fill=(255,255,255),outline=(20,20,20),t=1,glow=((0,0,0),2.5,1.8,1,1))
    draw(a,'장비',(18,20,104,52),**st)
    draw(a,'하트로',(136,6,248,30),**st)
    draw(a,'바꾸기',(136,33,248,57),**st)
    draw(a,'받기',(10,84,118,116),**st)
    draw(a,'융합',(140,86,240,120),**st); return a
def r712():
    a=load(712); clear(a,(48,0,255,31))
    draw(a,'‘다같이’ 전적',(54,7,230,29),fill=(0,0,0),outline=(255,255,255),t=2); return a
for k in sys.argv[1:]:
    i=int(k); a=globals()['r%d'%i](); preview(i,a,3,(200,60,160)); save(i,a)
