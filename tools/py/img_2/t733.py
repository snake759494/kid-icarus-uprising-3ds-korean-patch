from k import *
a=load(733)
boxes=[(10,42,88,69),(100,68,194,104),(0,120,96,150),(138,116,224,152),(8,222,100,255),(125,222,254,255)]
m=np.zeros(a.shape[:2],bool)
for b in boxes: m|=outlined_mask(a,b,0.8,1)
o=diffuse(a,m)
K=dict(fill=(0.03,0.03,0.03),outline=(1,1,1),t=2)
o=put(o,'바치기',49,49,ink=16,maxw=70,**K)
o=put(o,'기적 패널',148,83,ink=16,maxw=86,**K)
o=put(o,'피규어 뽑기',47,128,ink=16,maxw=92,**K)
o=put(o,'싸움의 기록',181,131,ink=16,maxw=80,**K)
o=put(o,'피규어',54,231,ink=20,maxw=84,**K)
o=put(o,'사운드 테스트',190,232,ink=19,maxw=122,**K)
save(733,o); grid(o,(0,30,255,255),'r733',3)
