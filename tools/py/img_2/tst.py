from k import *
K=dict(fill=(0.02,0.02,0.02),outline=(1,1,1),t=2)
rs=[]
for i,s,x0 in [(1586,'잊혀진 거리',100),(1590,'정령의 동굴',120),(1594,'천공 원반',140)]:
    a=load(i); m=outlined_mask(a,(x0,24,254,63),0.82,1)
    o=diffuse(a,m)
    o=put(o,s,248,39,'r',ink=20,maxw=150,**K)
    save(i,o); rs.append(o)
a=load(1140)
m=outlined_mask(a,(4,88,110,124),0.82,1)|outlined_mask(a,(128,88,240,124),0.82,1)
o=diffuse(a,m)
o=put(o,'파르테나',57,98,ink=21,maxw=96,fill=(0.1,0.35,0.9),outline=(1,1,1),t=2)
o=put(o,'나츄레',185,98,ink=21,maxw=96,fill=(0.8,0.05,0.08),outline=(1,1,1),t=2)
save(1140,o); rs.append(o)
prev(np.concatenate(rs),'st',2)
