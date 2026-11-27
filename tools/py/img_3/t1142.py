import k3,numpy as np
from scipy import ndimage as ndi
i=1142; img=k3.load(i); L=k3.lum(img[...,:3])
for b in [(158,10,251,68),(284,22,372,107)]:
    m=k3.bmask(img.shape,b)&(L<0.95); img[m]=(1,1,1,1)
K=(0,0,0)
for t,y in [('파르테나',12),('님~!',32),('위기예요',52)]:
    k3.draw(img,t,(162,y,250,y+14),font='B',fill=K,align='l')
for t,y in [('힘내세요,',38),('피트.',72)]:
    k3.draw(img,t,(287,y,372,y+19),font='H',fill=K,align='l')
k3.save(i,img)
