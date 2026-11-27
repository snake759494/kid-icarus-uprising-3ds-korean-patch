from lib import *
img=load(220)
img=erase(img,(68,83,160,123),'all',0,0,method='rows')
img=text(img,'출격!!',(64,88,162,121),font='H',ink=24,fill=(255,255,255),shadow=(1,1,(20,30,110),0.8))
save(220,img)
