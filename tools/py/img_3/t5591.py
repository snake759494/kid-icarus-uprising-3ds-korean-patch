import k3
i=5591; img=k3.load(i); W=(1,1,1)
for b in [(8,146,93,177),(107,146,181,177),(12,213,72,251),(99,213,152,251),(140,86,180,111)]: k3.clear(img,b)
k3.draw(img,'표시 끄기',(9,155,92,174),font='M',fill=W)
k3.draw(img,'표시하기',(108,155,180,174),font='M',fill=W)
k3.draw(img,'재개',(13,223,71,247),font='M',fill=W)
k3.draw(img,'퇴각',(100,223,151,247),font='M',fill=W)
k3.draw(img,'퇴각',(141,96,179,110),font='M',fill=W)
k3.save(i,img)
