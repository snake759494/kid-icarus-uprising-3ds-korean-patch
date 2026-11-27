# 원본 romfs에서 MSBT를 추출(ex/)하고, 번역 대조용 tr/source.json(일본어 원문·id)을 다시 만든다.
# id는 원본 파일 순회 순서상 처음 나오는 고유 문장 순번이므로, 같은 원본이면 배포판과 같은 id가 나온다.
import sys,json,re,os,subprocess;sys.path.insert(0,'scripts');import msbt
if not os.path.exists('ex/index.json'): subprocess.check_call([sys.executable,'scripts/scanall.py'])
idx=json.load(open('ex/index.json'))
strip=lambda t:re.sub(r'\{0:0:[0-9a-f]*\}','',t)
order=[];info={}
for fn,chain in idx:
    if 'MsgS' not in fn: continue
    d=open(fn,'rb').read(); s=dict(msbt.parse(d)); L=msbt.labels(s[b'LBL1']); T=[msbt.dec(t) for t in msbt.texts(s[b'TXT2'])]
    src=chain[0].split('/')[-1]+':'+chain[-1].split('/')[-1]
    for i,t in enumerate(T):
        j=strip(t)
        if not j.strip() or re.fullmatch(r'[\x00-\x7f]*',j): continue
        if j not in info: info[j]={'id':'%05d'%len(order),'label':L.get(i),'src':src}; order.append(j)
os.makedirs('tr',exist_ok=True)
json.dump([{'id':info[j]['id'],'label':info[j]['label'],'src':info[j]['src'],'jp':j} for j in order],open('tr/source.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
print(len(order))
