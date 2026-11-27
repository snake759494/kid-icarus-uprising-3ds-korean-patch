import sys,os,json;sys.path.insert(0,'scripts');import kiu,lzfast,cgfx
from PIL import Image
os.makedirs('ex_img',exist_ok=True); idx=[]
def walk(d,chain):
    for i,p,o,s in kiu.darc_idx(d):
        b=d[o:o+s]
        if b[:4]==b'darc': walk(b,chain+[p]); continue
        if b[:1]==b'\x11':
            try:
                x=lzfast.lz11_dec(b)
                if x[:4]==b'darc': walk(x,chain+[p+'#lz']); continue
                b=x; p=p+'#lz'
            except Exception: continue
        if b[:4]==b'CGFX':
            for t in cgfx.textures(b):
                if t[1]*t[2]<32*32: continue
                try: im=cgfx.decode(b,t)
                except Exception as e: continue
                fn='ex_img/%05d_%s.png'%(len(idx),t[0][:40].replace('/','_'))
                Image.fromarray(im).save(fn); idx.append((fn,chain+[p],t[0]))
roots=sys.argv[1:]
for r in roots:
    for dp,_,fs in os.walk(r) if os.path.isdir(r) else [(os.path.dirname(r),0,[os.path.basename(r)])]:
        for f in sorted(fs):
            p=os.path.join(dp,f).replace(os.sep,'/')
            if not p.endswith(('.arc','.zrc')): continue
            d=open(p,'rb').read(); d=lzfast.lz11_dec(d) if d[0]==0x11 else d
            if d[:4]==b'darc': walk(d,[p])
json.dump(idx,open('ex_img/index.json','w'))
print(len(idx))
