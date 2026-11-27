import k3
for i,t in [(4791,'미지의 침략자'),(4908,'3년의 세월'),(4991,'혼돈의 틈새'),(5068,'결전! 하데스')]:
    img=k3.load(i); k3.clear(img,(0,12,255,63),(0,0,0,1))
    k3.draw(img,t,(2,23,250,39),font='M',fill=(1,1,1),align='l')
    k3.save(i,img)
