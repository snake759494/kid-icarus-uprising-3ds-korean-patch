from lib import *
Wt=(255,255,255)
def ers(img,box):
    x0,y0,x1,y1=box; reg=img[y0:y1+1,x0:x1+1]; mn=reg[...,:3].min(-1)
    m=np.zeros(img.shape[:2],bool); m[y0:y1+1,x0:x1+1]=(mn>0.55)&(reg[...,3]>0.3)
    m=ndi.binary_dilation(m,iterations=2); cl=np.zeros_like(m); cl[y0:y1+1,x0:x1+1]=1
    return diffuse(img,m&cl)
BL=[(4868,'오럼 브레인'),(5130,'명부신 하데스'),(5292,'재생 히드라'),(5372,'명계여왕 메두사'),(5435,'오럼 라즈'),(5515,'성수 크라켄'),(5619,'마왕 가이너스'),(5815,'마신 타나토스'),(6056,'달의 신전 제어 코어'),(6283,'피트의 몸')]
for i,s in BL:
    img=load(i); img=ers(img,(10,11,255,51))
    img=text(img,s,(32,22,253,48),font='M',ink=22,fill=Wt,align='l',shadow=(1,1,(40,20,50),0.6))
    save(i,img)
for i in (5297,5534,5660,6451):
    img=load(i); img=ers(img,(0,9,63,51)); save(i,img)
