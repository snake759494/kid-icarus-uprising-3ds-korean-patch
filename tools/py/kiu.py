import struct
def lz11(d):
    assert d[0]==0x11
    n=d[1]|d[2]<<8|d[3]<<16; i=4
    if n==0: n=struct.unpack_from('<I',d,4)[0]; i=8
    o=bytearray()
    while len(o)<n:
        f=d[i];i+=1
        for b in range(8):
            if len(o)>=n:break
            if f&(0x80>>b):
                a=d[i]>>4
                if a==0: l=((d[i]&15)<<4|d[i+1]>>4)+0x11; dist=((d[i+1]&15)<<8|d[i+2])+1; i+=3
                elif a==1: l=((d[i]&15)<<12|d[i+1]<<4|d[i+2]>>4)+0x111; dist=((d[i+2]&15)<<8|d[i+3])+1; i+=4
                else: l=a+1; dist=((d[i]&15)<<8|d[i+1])+1; i+=2
                for _ in range(l): o.append(o[-dist])
            else: o.append(d[i]);i+=1
    return bytes(o)
def lz11_raw(d):
    """store-only LZ11 (no compression, fast)"""
    n=len(d); o=bytearray([0x11,n&255,n>>8&255,n>>16&255]) if n<1<<24 else bytearray([0x11,0,0,0])+struct.pack('<I',n)
    for i in range(0,n,8):
        o.append(0); o+=d[i:i+8]
    return bytes(o)
def darc(d):
    assert d[:4]==b'darc'
    hl,=struct.unpack_from('<H',d,6); to,tl,do=struct.unpack_from('<III',d,0x10)
    _,_,cnt=struct.unpack_from('<III',d,to); 
    ents=[struct.unpack_from('<III',d,to+12*i) for i in range(cnt)]
    nb=to+12*cnt
    def nm(o):
        e=d.index(b'\0\0',nb+o) 
        while (e-nb-o)%2: e=d.index(b'\0\0',e+1)
        return d[nb+o:e].decode('utf-16le')
    res=[];stack=[]
    for i,(no,off,sz) in enumerate(ents):
        isdir=no>>24; name=nm(no&0xffffff)
        while stack and stack[-1][1]<=i: stack.pop()
        path='/'.join(s[0] for s in stack if s[0])+('/' if stack and any(s[0] for s in stack) else '')+name
        if isdir: stack.append((name if name not in ('','.') else '',sz))
        else: res.append((path,off,sz))
    return res
def load(p):
    d=open(p,'rb').read()
    return lz11(d) if d[0]==0x11 else d
def darc_idx(d):
    """[(entry_index,path,off,size)]"""
    to,=struct.unpack_from('<I',d,0x10); _,_,cnt=struct.unpack_from('<III',d,to)
    files=darc(d); out=[]; k=0
    for i in range(cnt):
        no,off,sz=struct.unpack_from('<III',d,to+12*i)
        if not no>>24: p=files[k]; out.append((i,p[0],off,sz)); k+=1
    return out
def darc_repack(d,repl):
    """repl: {path: newbytes}"""
    to,=struct.unpack_from('<I',d,0x10); do,=struct.unpack_from('<I',d,0x18)
    ents=sorted(darc_idx(d),key=lambda e:e[2])
    out=bytearray(d[:do]); 
    for i,p,o,s in ents:
        b=repl.get(p,d[o:o+s])
        while len(out)%0x80: out.append(0)
        struct.pack_into('<II',out,to+12*i+4,len(out),len(b)); out+=b
    struct.pack_into('<I',out,0xc,len(out)); return bytes(out)
