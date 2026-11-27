from k import *
a=load(1474)
m=outlined_mask(a,(8,68,186,119),0.8,1)|outlined_mask(a,(16,318,164,356),0.8,1)
o=diffuse(a,m)
K=dict(fill=(0.02,0.02,0.02),outline=(1,1,1),t=3)
o=put(o,'천사의 강림',97,82,ink=28,maxw=170,**K)
o=put(o,'배틀 로얄',90,326,ink=23,maxw=140,**K)
save(1474,o); c=np.concatenate([o[50:125,0:200],o[300:360,0:200]]); grid(c,(0,0,199,134),'r1474',3)
