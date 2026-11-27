# 원본 CIA의 cert/ticket/TMD/meta를 재사용하고 content0(CXI)만 교체해 CIA 생성
import struct,hashlib,sys,os
SRC=sys.argv[1]; CXI=sys.argv[2]; OUT=sys.argv[3]; EXTRA=sys.argv[4:]  # content1.. 교체 파일
f=open(SRC,'rb'); h=bytearray(f.read(0x2020))
hs,typ,ver,cs,tk,tm,me,cz=struct.unpack_from('<IHHIIIIQ',h)
al=lambda x:(x+63)//64*64
o=al(hs); cert_o=o; o=al(o+cs); tik_o=o; o=al(o+tk); tmd_o=o; o=al(o+tm); con_o=o
f.seek(cert_o); cert=f.read(cs); f.seek(tik_o); tik=f.read(tk); f.seek(tmd_o); tmd=bytearray(f.read(tm))
b=0x140; nc,=struct.unpack_from('>H',tmd,b+0x9e); cr=b+0xc4+64*0x24
recs=[list(struct.unpack_from('>IHHQ',tmd,cr+i*0x30)) for i in range(nc)]
f.seek(con_o); offs=[]; o=con_o
for r in recs: offs.append(o); o+=r[3]
meta_o=al(o)
f.seek(meta_o); meta=f.read(me) if me else b''
FILES=[CXI]+EXTRA
for i,fp in enumerate(FILES):
    sha=hashlib.sha256()
    with open(fp,'rb') as c:
        while True:
            x=c.read(1<<24)
            if not x: break
            sha.update(x)
    struct.pack_into('>Q',tmd,cr+0x30*i+8,os.path.getsize(fp)); tmd[cr+0x30*i+0x10:cr+0x30*i+0x30]=sha.digest()
    recs[i][3]=os.path.getsize(fp)
# content info record hash (첫 레코드: 64개 chunk record 해시)
ci=b+0xc4
struct.pack_into('>HH',tmd,ci,0,nc)
tmd[ci+4:ci+0x24]=hashlib.sha256(bytes(tmd[cr:cr+0x30*nc])).digest()
tmd[b+0xa4:b+0xc4]=hashlib.sha256(bytes(tmd[ci:ci+64*0x24])).digest()
total=sum(r[3] for r in recs)
struct.pack_into('<Q',h,0x18,total)
with open(OUT,'wb') as w:
    def pad(): w.write(b'\0'*((-w.tell())%64))
    w.write(h); pad(); w.write(cert); pad(); w.write(tik); pad(); w.write(tmd); pad()
    for i,(r,o) in enumerate(zip(recs,offs)):
        if i<len(FILES):
            with open(FILES[i],'rb') as c:
                while True:
                    x=c.read(1<<24)
                    if not x: break
                    w.write(x)
        else: f.seek(o); w.write(f.read(r[3]))
    if me: pad(); w.write(meta)
print('cia',os.path.getsize(OUT))
