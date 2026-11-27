from k import *
rs=[]
for i,s in [(5278,'【공중전】'),(5283,'【기적】'),(5287,'【원하는 조작】')]:
    a=load(i); o=a.copy(); o[13:,:]=0; o[0:13,48:]=0
    o=put(o,s,128,17,ink=27,maxw=246,fill=(1,1,1),shadow=(2,2,(0,0,0),0.55,0.7))
    save(i,o); rs.append(o)
prev(np.concatenate(rs),'tut',2)
