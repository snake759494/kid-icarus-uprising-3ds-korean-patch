import k3,numpy as np
i=200; img=k3.load(i); img[:]=0
G=((1,1,1),1.5,4.5,1.0)
for txt,y0 in [('혼자서',9),('다같이',60),('엇갈림 통신',112),('컬렉션',162),('옵션',213)]:
    k3.draw(img,txt,(14,y0,241,y0+32),font='H',fill=(0,0,0),glow=G)
k3.save(i,img)
