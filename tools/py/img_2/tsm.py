from k import *
rs=[]
def blk(o,y0,y1): o[y0:y1+1,:,:3]=0; return o
a=load(1065); o=blk(a.copy(),0,34); o=put(o,'조작',64,5,fk='M',ink=26,maxw=100,outline=(1,1,1),t=1); save(1065,o); rs.append(o)
a=load(1115); o=blk(a.copy(),0,34); o=put(o,'기타',64,5,fk='M',ink=26,maxw=100,outline=(1,1,1),t=1); save(1115,o); rs.append(o)
a=load(1157); o=blk(a.copy(),0,31); o=put(o,'지상전',64,8,fk='M',ink=21,maxw=96,outline=(1,1,1),t=0.8); save(1157,o); rs.append(np.pad(o,((0,0),(0,0),(0,0))))
a=load(1093); o=a.copy(); o[...,:3]=0; save(1093,o); rs.append(o)
a=load(1120); o=a.copy(); o[...,:3]=0; o=put(o,'가나다라마',32,2,fk='EB',ink=11,maxw=62); save(1120,o); rs.append(np.pad(o,((0,0),(0,64),(0,0))))
prev(np.concatenate(rs),'sm',4)
