# 사용: python scripts/wcheck.py tr/파일.json  -> {id: text} 의 각 줄 폭이 원문 최대 줄 폭 이하이고 줄 수가 원문 이하인지 검사
import json,sys,re;sys.path.insert(0,'scripts');import bcfnt
K=bcfnt.parse(open('font_kr.bcfnt','rb').read());J=bcfnt.parse(open('sharedfont_jp.bcfnt','rb').read())
W=lambda f,s:sum(f['widths'][f['cmap_d'].get(ord(c),0)][2] for c in s)
S={x['id']:x for x in json.load(open('tr/source.json',encoding='utf-8'))}
d=json.load(open(sys.argv[1],encoding='utf-8')); bad=0
for i,k in d.items():
    jl=S[i]['jp'].split('\n'); mx=max(W(J,l) for l in jl)
    kl=k.split('\n')
    if len(kl)>len(jl) or any(W(K,l)>mx for l in kl):
        bad+=1; print(i,'lines',len(kl),'/',len(jl),'maxw',mx,[W(K,l) for l in kl])
print('bad',bad,'of',len(d))
