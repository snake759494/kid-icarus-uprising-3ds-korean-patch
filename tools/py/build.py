# 번역 적용 -> MSBT 재생성 -> arc/zrc 재패킹 -> out_romfs, 폰트 생성
import sys,os,json,re,glob,collections;sys.path.insert(0,'scripts')
import kiu,msbt,lzfast,mkfont
os.chdir('D:/3ds/키드이카루스_파르테나의거울/_work')
S=json.load(open('tr/source.json',encoding='utf-8'))
ko={}
for f in sorted(glob.glob('tr/ko_*.json')): ko.update(json.load(open(f,encoding='utf-8')))
for f in sorted(glob.glob('tr/fix_*.json')): ko.update(json.load(open(f,encoding='utf-8')))
jp2ko={x['jp']:ko[x['id']] for x in S if x['id'] in ko}
def strip(t): return re.sub(r'\{0:0:[0-9a-f]*\}','',t)
def norm(k):
    for a,b in (('⋯','…'),('！','!'),('？','?'),('～','~')): k=k.replace(a,b)
    return k
idx=json.load(open('ex/index.json'))
tree=collections.defaultdict(dict); chars=set(); miss=0
for fn,chain in idx:
    if 'MsgS' not in fn: continue
    d=open(fn,'rb').read(); s=dict(msbt.parse(d)); T=msbt.texts(s[b'TXT2']); N=[]
    for t in T:
        j=strip(msbt.dec(t))
        if j in jp2ko: k=norm(jp2ko[j]); N.append(msbt.enc(k)); chars|=set(re.sub(r'\{[^}]*\}','',k))
        else:
            N.append(t); chars|=set(re.sub(r'\{[^}]*\}','',j))
            if j.strip() and not re.fullmatch(r'[\x00-\x7f]*',j): miss+=1
    tree[chain[0]]['|'.join(chain[1:])]=msbt.build(d,N)
    if chain[-1].endswith('stf_00.bin'):
        stf=set()
        for t in N: stf|=set(re.sub(r'\{[^}]*\}','',msbt.dec(t)))
        mkfont.make(set(map(ord,stf))|set(range(0x20,0x7f)),'_crfont.bcfnt',size=19,src='ex/0036_CFNT',hadv=21)
        tree[chain[0]]['|'.join(chain[1:-1]+['bin/fnt.bin'])]=open('_crfont.bcfnt','rb').read()
def load(p):
    d=open(p,'rb').read(); return (lzfast.lz11_dec(d),True) if d[0]==0x11 else (d,False)
def patch(data,reps):
    """reps: {'a|b|c': bytes} paths relative to this darc"""
    top=collections.defaultdict(dict)
    for k,v in reps.items():
        h,_,rest=k.partition('|'); top[h][rest]=v
    out={}
    for h,sub in top.items():
        name=h.replace('#lz','')
        ent=[e for e in kiu.darc_idx(data) if e[1]==name][0]; inner=data[ent[2]:ent[2]+ent[3]]
        if '' in sub: nb=sub['']
        else:
            if h.endswith('#lz'): nb=lzfast.lz11_enc(patch(lzfast.lz11_dec(inner),sub))
            else: nb=patch(inner,sub)
        if '' in sub and h.endswith('#lz'): nb=lzfast.lz11_enc(nb)
        out[name]=nb
    return kiu.darc_repack(data,out)
for top,reps in tree.items():
    data,comp=load(top); nd=patch(data,reps)
    if comp: nd=lzfast.lz11_enc(nd)
    dst='out_romfs/'+top[len('romfs/'):]
    os.makedirs(os.path.dirname(dst),exist_ok=True); open(dst,'wb').write(nd)
print('translated',len(jp2ko),'/',len(S),'untranslated entries',miss)
# 폰트: 사용 문자 + ASCII + KS X 1001 한글 전체
ks=[c for c in range(0xAC00,0xD7A4) if len(chr(c).encode('euc-kr','ignore'))==2]
cs=set(map(ord,chars))|set(range(0x20,0x7f))|set(ks)
import bcfnt
cs|={c for c in bcfnt.parse(open('sharedfont_jp.bcfnt','rb').read())['cmap_d'] if 0xE000<=c<=0xF8FF}
cs={c for c in cs if c>=0x20}
print('font',mkfont.make(cs,'font_kr.bcfnt'))
os.remove('_crfont.bcfnt') if os.path.exists('_crfont.bcfnt') else None
json.dump(sorted(chr(c) for c in cs if not (0xAC00<=c<=0xD7A3)),open('tr/_charset.json','w',encoding='utf-8'),ensure_ascii=False)
