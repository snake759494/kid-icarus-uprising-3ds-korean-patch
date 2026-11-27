import k3,numpy as np
i=268; img=k3.load(i); img[:]=0
G=((1,1,1),1.5,4.5,1.0)
for txt,y0 in [('공중전',24),('지상전',87),('장비',151)]:
    k3.draw(img,txt,(40,y0,215,y0+30),font='H',fill=(0,0,0),glow=G)
k3.save(i,img)
