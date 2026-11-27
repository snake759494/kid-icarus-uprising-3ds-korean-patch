from lib import *
Wt=(255,255,255)
def clr(img,y0,y1,x0=0,x1=None):
    x1=x1 or img.shape[1]
    if (img[...,3]>0.99).all(): img[y0:y1,x0:x1,:3]=0
    else: img[y0:y1,x0:x1]=0
for i,s in [(4364,'파르테나 재림'),(4444,'사신의 시선'),(4538,'심해에 잠든 신전'),(4630,'소원의 씨앗'),(4716,'달의 정적'),(4972,'여신의 혼'),(5023,'불타 버린 날개')]:
    img=load(i); print(i,(img[...,3]>0.99).all())
    clr(img,11,64)
    img=text(img,s,(2,16,253,38),font='M',ink=18,fill=Wt,align='l')
    save(i,img)
