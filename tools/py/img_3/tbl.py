import k3,numpy as np
from scipy import ndimage as ndi
L_=[(4410,'세머리용 히드라'),(4498,'블랙피트'),(4592,'명계 가디언'),(4682,'초기화 폭탄'),(5159,'명부신 하데스'),
    (5294,'재생 히드라'),(5489,'성조 피닉스'),(5532,'여신 파르테나'),(5658,'히드라의 머리'),(6010,'초기화 폭탄 제너레이터'),
    (6098,'전광의 엘레카'),(6449,'사신 판도라')]
def erase(img,boxes):
    L=k3.lum(img[...,:3]); A=img[...,3]
    m=np.zeros(A.shape,bool)
    for b in boxes: m|=k3.bmask(img.shape,b)
    t=m&(L>np.where(np.arange(A.shape[0])[:,None]<21,0.72,0.55))&(A>0.4)&(k3.sat(img)<0.25)
    t=ndi.binary_dilation(t,iterations=1)&m
    return k3.nfill(img,t,~t,1.5)
for i,t in L_:
    img=k3.load(i)
    img=erase(img,[(13,9,255,21),(0,21,255,49)])
    k3.draw(img,t,(9,22,252,46),font='M',fill=(1,1,1),align='l')
    k3.save(i,img)
for i in (5316,5408,5536,5662):
    img=k3.load(i); img=erase(img,[(0,9,63,49)]); k3.save(i,img)
