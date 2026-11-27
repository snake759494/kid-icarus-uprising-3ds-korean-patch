from k import *
a=load(1708)
m=outlined_mask(a,(129,4,204,57),0.8,1)|outlined_mask(a,(195,3,224,18),0.8,1)
m|=outlined_mask(a,(36,97,82,123),0.8,1)|outlined_mask(a,(126,97,172,123),0.8,1)
o=diffuse(a,m)
for b in [(191,59,211,127),(213,84,231,127),(235,59,253,127)]:
    x0,y0,x1,y1=b; o[y0:y1+1,x0:x1+1]=0
K=dict(fill=(0.03,0.03,0.03),outline=(1,1,1),t=2)
o=put(o,'출격',168,12,ink=32,maxw=74,**K)
R=dict(fill=(0.6,0.15,0.12),outline=(1,1,1),t=1.5)
o=put(o,'신기',58,103,ink=13,maxw=40,**R)
o=put(o,'기적',148,103,ink=13,maxw=40,**R)
o=put(o,'장비 맡기기',200.5,93,ink=11,rot=-1,maxw=62,**R)
o=put(o,'룰',221.5,100,ink=12,rot=-1,fill=(0.01,0.37,0.46))
o=put(o,'참가자',243.5,94,ink=12,rot=-1,maxw=56,fill=(0.04,0.45,0.13))
save(1708,o); grid(o,(0,0,255,127),'r1708',3)
