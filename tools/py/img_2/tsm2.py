from k import *
rs=[]
K=dict(fill=(0.03,0.03,0.03),outline=(1,1,1),t=1.5)
a=load(1489); o=erase2(a,[(8,5,121,28)],DARK(0.5),3); o=put(o,'참가자의 친구까지',64,11,ink=13,maxw=108,**K); save(1489,o); rs.append(o)
a=load(2179); o=a.copy(); o[10:,:]=0; o=put(o,'하트로 바꾸기!',62,13,ink=15,maxw=120,fill=(0.03,0.03,0.03),outline=(0.85,0.85,0.85),t=2); save(2179,o); rs.append(o)
a=load(2142); o=erase2(a,[(28,7,102,27)],DARK(0.5),3); o=put(o,'받기',64,11,ink=14,**K); save(2142,o); rs.append(o)
a=load(1938); o=a.copy(); o[12:,0:47]=0; o=put(o,'핸디',3,16,'l',ink=12,fill=(1,1,1),outline=(0.15,0.15,0.15),t=1.3); save(1938,o)
b=load(2138); p=b.copy(); p[12:,18:]=0; p=put(p,'위',25,15,ink=12,fill=(1,1,1),outline=(0,0,0),t=1.3); save(2138,p)
c=load(2146); m=np.zeros(c.shape[:2],bool); x0,y0,x1,y1=(4,22,60,46)
r=c[y0:y1+1,x0:x1+1]; D=(lum(r[...,:3])<0.3)&(r[...,3]>0.5); F=ndi.binary_fill_holes(D)
m[y0:y1+1,x0:x1+1]=F; m=ndi.binary_dilation(m,iterations=1)
q=diffuse(c,m); q=put(q,'빛 팀',31,26,ink=14,fill=(1,1,1),outline=(0,0,0),t=1.5); save(2146,q)
mix=np.zeros((64,128,4),np.float32); mix[:32,:64]=o; mix[32:,:32]=p; mix[:,64:]=q
rs.append(mix)
prev(np.concatenate(rs),'sm2',4)
