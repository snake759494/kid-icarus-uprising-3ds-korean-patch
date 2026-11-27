import k3
i=1709; img=k3.load(i); B=(0,0,0,1); W=(1,1,1)
for b in [(129,4,232,41),(129,42,217,56),(38,100,80,123),(128,100,168,123),(193,60,208,127)]: k3.clear(img,b,B)
col=k3.load(i)[40:57,125].copy()
img[40:57,129:218]=col[:,None,:]
img[2:14,129:233]=k3.load(i)[2:14,129][:,None,:]
k3.draw(img,'출격!!',(132,15,229,48),font='H',fill=W)
k3.draw(img,'신기',(40,104,78,118),font='H',fill=W)
k3.draw(img,'기적',(129,104,167,118),font='H',fill=W)
k3.draw(img,'장비 맡기기',(195,63,206,125),font='H',fill=W,rot=-1)
k3.save(i,img)
