from k import *
T={4385:'마왕과 마그나',4476:'판도라의 함정',4568:'하늘을 나는 성적선',4654:'자연왕 나츄레',4750:'전광석화의 격돌',4870:'신생 오럼',5133:'싸움에 종지부를'}
res=[]
for i,s in T.items():
    a=load(i); o=a.copy(); o[12:,:,:3]=0; o[12:,:,3]=1
    L,p=text(s,'M',ink=18,fill=(1,1,1),maxw=248)
    o=place(o,L,p,3,21,'l'); save(i,o); res.append(o[:44])
prev(np.concatenate(res),'cp',3)
