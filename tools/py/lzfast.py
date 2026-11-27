import numpy as np, numba as nb
@nb.njit(cache=True)
def _dec(src,n,i):
    o=np.empty(n,np.uint8); p=0; L=len(src)-8
    while p<n:
        if i>=L: return o[:0]
        f=src[i];i+=1
        for b in range(8):
            if p>=n:break
            if f&(0x80>>b):
                if i>=L: return o[:0]
                a=src[i]>>4
                if a==0: l=(((src[i]&15)<<4)|(src[i+1]>>4))+0x11; d=(((src[i+1]&15)<<8)|src[i+2])+1; i+=3
                elif a==1: l=(((src[i]&15)<<12)|(src[i+1]<<4)|(src[i+2]>>4))+0x111; d=(((src[i+2]&15)<<8)|src[i+3])+1; i+=4
                else: l=a+1; d=(((src[i]&15)<<8)|src[i+1])+1; i+=2
                if d>p or p+l>n: return o[:0]
                for k in range(l): o[p]=o[p-d]; p+=1
            else:
                if i>=L: return o[:0]
                o[p]=src[i];p+=1;i+=1
    return o
def lz11_dec(d):
    a=np.frombuffer(d+bytes(8),np.uint8); n=d[1]|d[2]<<8|d[3]<<16; i=4
    if n==0: n=int.from_bytes(d[4:8],'little'); i=8
    if n>64<<20: raise ValueError('bad lz')
    r=_dec(a,n,i)
    if len(r)!=n: raise ValueError('bad lz')
    return r.tobytes()
@nb.njit(cache=True)
def _enc(s):
    n=len(s); out=np.empty(n+n//8+16,np.uint8); op=0
    head=np.full(1<<16,-1,np.int64); prev=np.full(n,-1,np.int64)
    p=0
    while p<n:
        fpos=op; out[op]=0; op+=1
        for b in range(8):
            if p>=n: break
            bl=0;bd=0
            if p+2<n:
                h=(s[p]<<8 ^ s[p+1]<<4 ^ s[p+2])&0xffff
                c=head[h]; tries=0
                while c>=0 and p-c<=4096 and tries<64:
                    l=0; m=min(0x10110,n-p)
                    while l<m and s[c+l]==s[p+l]: l+=1
                    if l>bl: bl=l; bd=p-c
                    if bl==m: break
                    c=prev[c]; tries+=1
            if bl>=3:
                out[fpos]|=0x80>>b; d=bd-1
                if bl<=0x10:
                    out[op]=((bl-1)<<4)|(d>>8); out[op+1]=d&255; op+=2
                elif bl<=0x110:
                    l=bl-0x11; out[op]=l>>4; out[op+1]=((l&15)<<4)|(d>>8); out[op+2]=d&255; op+=3
                else:
                    l=bl-0x111; out[op]=0x10|(l>>12); out[op+1]=(l>>4)&255; out[op+2]=((l&15)<<4)|(d>>8); out[op+3]=d&255; op+=4
                for k in range(bl):
                    q=p+k
                    if q+2<n:
                        h=(s[q]<<8 ^ s[q+1]<<4 ^ s[q+2])&0xffff; prev[q]=head[h]; head[h]=q
                p+=bl
            else:
                out[op]=s[p]; op+=1
                if p+2<n:
                    h=(s[p]<<8 ^ s[p+1]<<4 ^ s[p+2])&0xffff; prev[p]=head[h]; head[h]=p
                p+=1
    return out[:op]
def lz11_enc(d):
    n=len(d); hdr=bytes([0x11,n&255,n>>8&255,n>>16&255]) if n<1<<24 else bytes([0x11,0,0,0])+n.to_bytes(4,'little')
    o=hdr+_enc(np.frombuffer(d,np.uint8)).tobytes()
    while len(o)%4: o+=b'\0'
    return o
