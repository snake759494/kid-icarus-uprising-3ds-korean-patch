import k3
i=3218; img=k3.load(i); k3.clear(img,(102,183,212,255),(0,0,0,1))
k3.draw(img,'예',(105,188,212,216),font='EB',fill=(1,1,1))
k3.draw(img,'아니요',(105,224,212,252),font='EB',fill=(1,1,1))
k3.save(i,img)
