import k3,numpy as np
from scipy import ndimage as ndi
K=(0,0,0);W=(1,1,1)
def job(i,inner,txt,box,font='H'):
    img=k3.load(i)
    bm=k3.bmask(img.shape,inner)
    yel=(k3.sat(img)>=0.2)&bm
    fill=bm&~ndi.binary_erosion(yel,iterations=1)
    # keep the dark border ring: fill only pixels that are not part of border (connected to outside of inner box)
    dark=(k3.lum(img[...,:3])<0.35)
    lab,n=ndi.label(dark); edge=set(np.unique(lab[~bm]))-{0}
    ring=np.isin(lab,list(edge))
    ring=ndi.binary_dilation(ring,iterations=1)&~yel
    fill&=~ring
    img=k3.nfill(img,fill,yel&~ring,2.0)
    k3.draw(img,txt,box,font=font,fill=K,ol=W,t=1.3)
    k3.save(i,img)
job(1475,(4,3,123,28),'내 친구까지',(11,9,116,24))
job(1490,(4,3,123,28),'누구든 OK',(11,9,116,24))
job(2143,(12,4,114,26),'하트로 바꾸기',(16,8,110,23))
