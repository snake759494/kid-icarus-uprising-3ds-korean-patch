from lib import *
K=(0,0,0);Wt=(255,255,255)
img=load(1504)
x0,x1,y0,y1=47,127,11,31
img=erase(img,(47,14,127,28),'all',0,0,method='cols')
img=text(img,'게임 만들기',(49,12,127,30),font='H',ink=14,fill=(60,115,45),outline=Wt,t=1.4,align='l')
save(1504,img)
img=load(1711); img[30:64,:,:3]=0
img=text(img,'빛 팀',(2,32,61,45),font='H',ink=12,fill=Wt)
img=text(img,'어둠 팀',(2,50,61,63),font='H',ink=12,fill=Wt)
save(1711,img)
for i in (2137,2141):
    img=load(i); img[8:31,17:32]=0
    img=text(img,'위',(16,11,31,29),font='H',ink=13,fill=Wt,outline=K,t=1.3)
    save(i,img)
