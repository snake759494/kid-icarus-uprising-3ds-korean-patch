import sys,os,collections,json;sys.path.insert(0,'scripts');import kiu
c=collections.Counter();idx=[]
os.makedirs('ex',exist_ok=True)
def walk(d,chain):
    for n,o,s in kiu.darc(d):
        b=d[o:o+s]
        if b[:4]==b'darc': walk(b,chain+[n]); continue
        if b[:1]==b'\x11':
            try:
                x=kiu.lz11(b)
                if x[:4] in (b'darc',b'MsgS',b'CFNT'):
                    if x[:4]==b'darc': walk(x,chain+[n+'#lz']); continue
                    b=x; n=n+'#lz'
            except Exception: pass
        m=b[:4]; c[m]+=1
        if m in (b'MsgS',b'CFNT',b'CLIM',b'FLIM'):
            fn='ex/%04d_%s'%(len(idx),m.decode()); open(fn,'wb').write(b); idx.append((fn,chain+[n]))
for r,_,fs in os.walk('romfs/jp'):
  for f in fs:
    if f.endswith(('.bcstm','.moflex')): continue
    p=os.path.join(r,f).replace(os.sep,'/')
    d=kiu.load(p)
    if d[:4]==b'darc': walk(d,[p])
json.dump(idx,open('ex/index.json','w'),ensure_ascii=False,indent=0)
print(c.most_common(40))
