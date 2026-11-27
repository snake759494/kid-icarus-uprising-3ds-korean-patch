from k import *
rs=[]
a=load(1571); o=a.copy(); o[5:26,:,:3]=0; o=put(o,'당해버렸다',126,9,fk='EB',ink=12,fill=(1,1,1),spacing=2); save(1571,o); rs.append(o)
gold=lambda v:(1,1,0.42) if v<0.35 else ((1,0.85,0.15) if v>0.75 else (1,0.95,0.3))
a=load(3674); o=a.copy(); o[2:30,4:124]=0
o=put(o,'컴플리트!!',61,9,ink=16,maxw=106,fill=lambda v:np.array([1,1-0.25*np.clip(v,0,1),0.42-0.35*np.clip(v,0,1)]),outline=(0.29,0.16,0.04),t=1.6)
save(3674,o); rs.append(np.pad(o,((0,0),(0,128),(0,0))))
for i,s in [(3896,'산책'),(3900,'격렬'),(3904,'전무후무!!!')]:
    a=load(i); o=a.copy(); o[...,:3]=0
    o=put(o,s,64,12,fk='EB',ink=14,maxw=110,fill=(1,1,1)); save(i,o); rs.append(np.pad(o,((0,0),(0,128),(0,0))))
a=load(4185)
o=erase2(a,[(23,3,116,28)],lambda r:((r[...,:3].min(-1)>0.75)|(lum(r[...,:3])<0.5))&(r[...,3]>0.3),2)
o=put(o,'접속 리스트',67,7,ink=15,maxw=88,fill=(0.62,0.25,0.08),outline=(1,1,1),t=1.6); save(4185,o); rs.append(np.pad(o,((0,0),(0,128),(0,0))))
prev(np.concatenate(rs),'st2',3)
