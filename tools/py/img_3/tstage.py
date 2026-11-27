import k3,numpy as np
from scipy import ndimage as ndi
K=(0,0,0);W=(1,1,1)
def job(i,ebox,txt,box):
    img=k3.load(i); L=k3.lum(img[...,:3]); s=k3.sat(img)
    bm=k3.bmask(img.shape,ebox)
    m=bm&(((L>0.85)&(s<0.12))|(L<0.1))
    m=ndi.binary_closing(m,iterations=1)
    m=ndi.binary_dilation(ndi.binary_closing(m,iterations=2),iterations=2)&bm
    img=k3.nfill(img,m,~m,2.5)
    k3.draw(img,txt,box,fill=K,ol=W,t=2,align='r')
    k3.save(i,img)
job(1587,(74,4,252,63),'휘몰아치는 황야',(80,39,247,61))
job(1591,(100,4,252,63),'모래바람의 신전',(104,39,247,61))
job(1595,(96,4,252,63),'나선의 탑',(110,39,247,61))
