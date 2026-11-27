# 이미지 패치: img_ko/<texname>.png (원본과 같은 크기 RGBA) 를 해당 이름+원본픽셀이 같은 모든 CGFX 텍스처에 적용
# 원본 판별용 img_ko/<texname>.orig.png 를 함께 둠. 결과는 out_romfs 에 반영(텍스트 패치 결과 위에).
import sys,os,json,glob,hashlib;sys.path.insert(0,'scripts')
import numpy as np,kiu,lzfast,cgfx
from PIL import Image
os.chdir('D:/3ds/키드이카루스_파르테나의거울/_work')
specs={}
for p in glob.glob('img_ko/*.png'):
    if p.endswith('.orig.png'): continue
    n=os.path.basename(p)[:-4]; o=p[:-4]+'.orig.png'
    specs.setdefault(n.split('@')[0],[]).append((np.array(Image.open(o).convert('RGBA')),np.array(Image.open(p).convert('RGBA'))))
uniq=json.load(open('ex_img/uniq.json')); idx=json.load(open('ex_img/index.json'))
names=set(specs)
# 어떤 최상위 파일에 해당 텍스처가 있는지: index.json의 chain[0]
tops=sorted(x for x in {c[0] for fn,c,n in idx if n in names}|set(sys.argv[1:])|({p.replace(os.sep,'/') for p in glob.glob('romfs/jp/stage/*.zrc')+glob.glob('romfs/jp/demo/*.zrc')+glob.glob('romfs/jp/minidemo/*.zrc')} if 'all' in sys.argv else set()) if x!='all')
def patch_cgfx(b):
    c=bytearray(b); hit=0
    for t in cgfx.textures(c):
        if t[0] not in specs: continue
        cur=cgfx.decode(c,t)
        for o,n in specs[t[0]]:
            if o.shape==cur.shape and np.abs(o.astype(int)-cur.astype(int)).max()<=2:
                cgfx.replace(c,t,n); hit+=1; break
    return bytes(c),hit
def walk(d):
    reps={}; hit=0
    for i,p,o,s in kiu.darc_idx(d):
        b=d[o:o+s]
        if b[:4]==b'darc':
            nb,h=walk(b)
            if h: reps[p]=nb; hit+=h
        elif b[:1]==b'\x11':
            try: x=lzfast.lz11_dec(b)
            except Exception: continue
            if x[:4] in (b'darc',b'CGFX'):
                nb,h=walk(x) if x[:4]==b'darc' else patch_cgfx(x)
                if h: reps[p]=lzfast.lz11_enc(nb); hit+=h
        elif b[:4]==b'CGFX':
            nb,h=patch_cgfx(b)
            if h: reps[p]=nb; hit+=h
    return (kiu.darc_repack(d,reps) if reps else d),hit
tot=0
for top in tops:
    src='out_romfs/'+top[6:] if os.path.exists('out_romfs/'+top[6:]) else top
    raw=open(src,'rb').read(); comp=raw[0]==0x11; d=lzfast.lz11_dec(raw) if comp else raw
    nd,h=walk(d)
    if h:
        dst='out_romfs/'+top[6:]; os.makedirs(os.path.dirname(dst),exist_ok=True)
        open(dst,'wb').write(lzfast.lz11_enc(nd) if comp else nd); tot+=h
print('image patches applied',tot,'in',len(tops),'files')
