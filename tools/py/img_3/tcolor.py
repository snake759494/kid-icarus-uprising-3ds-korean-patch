import k3,numpy as np
c=lambda *v:tuple(x/255 for x in v)
i=2493; img=k3.load(i); img[:]=0
k3.draw(img,'무선 스위치',(50,27,221,51),grad=[(0,c(215,60,25)),(1,c(165,25,0))],ol=c(250,218,185),t=1.6,shadow=(c(90,20,0),1.5,1.5,0.6,0.6))
k3.save(i,img)
i=3676; img=k3.load(i); img[:]=0
k3.draw(img,'컴플리트!!',(14,13,240,47),grad=[(0,c(255,255,110)),(0.45,c(240,200,20)),(1,c(190,130,0))],ol=c(62,28,0),t=2.2)
k3.save(i,img)
