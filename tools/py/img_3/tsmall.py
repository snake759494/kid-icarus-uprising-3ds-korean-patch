import k3,numpy as np
from scipy import ndimage as ndi
K=(0,0,0);W=(1,1,1)
i=1939; img=k3.load(i); k3.clear(img,(0,48,63,79))
k3.draw(img,'빛',(5,54,26,73),fill=K,ol=W,t=1.5)
k3.draw(img,'어둠',(35,55,60,72),fill=W,ol=K,t=1.5)
k3.save(i,img)
i=2139; img=k3.load(i); k3.clear(img,(17,12,31,30))
k3.draw(img,'위',(18,15,30,27),fill=W,ol=K,t=1.2,shadow=((0,0,0),1,1,0.8,0))
k3.save(i,img)
i=2147; img=k3.load(i)
L=k3.lum(img[...,:3]); A=img[...,3]
bm=k3.bmask(img.shape,(4,23,56,44))
txt=bm&(A>0.05)&((L<0.12)|((L>0.8)&(k3.sat(img)<0.15)))
txt=ndi.binary_dilation(txt,iterations=1)&bm
# outside wing pixels: transparent
img=k3.nfill(img,txt,~txt&(A>0.5),1.5)
outside=txt&(ndi.binary_erosion(k3.load(i)[...,3]>0.5,iterations=0)==False)
k3.draw(img,'어둠 팀',(6,27,54,40),fill=K,ol=W,t=1.3)
k3.save(i,img)
