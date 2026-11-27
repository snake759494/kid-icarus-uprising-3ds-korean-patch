import k3,numpy as np
from scipy import ndimage as ndi
i=1575; img=k3.load(i)
K=(0,0,0);W=(1,1,1)
rows=[(2,8,18,'스테이지'),(28,37,47,'제한 시간'),(54,63,73,'아이템 출현'),(80,86,96,'핸디'),(132,141,151,'팀 파워 핸디'),(158,166,177,'팀 파워 핸디'),(184,189,199,'CP 레벨'),(210,215,225,'CP 핸디')]
def erase(img,b):
    bm=k3.bmask(img.shape,b); org=(k3.sat(img)>0.3)&(k3.lum(img[...,:3])>0.6)&(img[...,3]>0.95)
    L=k3.lum(img[...,:3]); t=bm&((k3.sat(img)<0.3)|(L<0.3)); t=ndi.binary_dilation(t,iterations=1)&bm
    return k3.nfill(img,t,~t&org,2)
for top,y0,y1,t in rows:
    img=erase(img,(4,top,133,y1+3))
for top,y0,y1,t in rows:
    k3.draw(img,t,(13,y0,95 if top in(132,158) else 132,y1),font='H',fill=K,ol=W,t=1.2,align='l')
k3.draw(img,'빛',(98,141,122,151),font='H',fill=K,ol=W,t=1.2)
k3.draw(img,'어둠',(98,166,128,177),font='H',fill=K,ol=W,t=1.2)
img=erase(img,(169,6,198,100))
k3.draw(img,'팀 파워 게이지',(176,8,191,98),font='H',fill=K,ol=W,t=1.2,rot=1)
k3.save(i,img)
