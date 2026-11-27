import struct
def parse(d):
    assert d[:8]==b'MsgStdBn'
    bo='<'; nsec,=struct.unpack_from('<H',d,0xe); o=0x20; secs=[]
    for _ in range(nsec):
        mg=d[o:o+4]; sz,=struct.unpack_from('<I',d,o+4); secs.append((mg,d[o+16:o+16+sz])); o=(o+16+sz+15)//16*16
    return secs
def labels(b):
    n,=struct.unpack_from('<I',b,0); res={}
    for i in range(n):
        cnt,off=struct.unpack_from('<II',b,4+8*i)
        for _ in range(cnt):
            l=b[off];nm=b[off+1:off+1+l].decode();idx,=struct.unpack_from('<I',b,off+1+l);res[idx]=nm;off+=5+l
    return res
def texts(b):
    n,=struct.unpack_from('<I',b,0); offs=list(struct.unpack_from('<%dI'%n,b,4))+[len(b)]
    return [b[offs[i]:offs[i+1]] for i in range(n)]
def dec(raw):
    """utf16 with control codes 0x0E -> {tag}"""
    s=[];i=0
    while i<len(raw):
        c,=struct.unpack_from('<H',raw,i);i+=2
        if c==0xE:
            g,t,l=struct.unpack_from('<HHH',raw,i);i+=6;p=raw[i:i+l];i+=l
            s.append('{%d:%d:%s}'%(g,t,p.hex()))
        elif c==0xF:
            g,t=struct.unpack_from('<HH',raw,i);i+=4;s.append('{/%d:%d}'%(g,t))
        elif c==0: break
        else: s.append(chr(c))
    return ''.join(s)
def enc(s):
    import re
    o=bytearray();i=0
    while i<len(s):
        if s[i]=='{':
            j=s.index('}',i);t=s[i+1:j];i=j+1
            if t.startswith('/'):
                g,tt=map(int,t[1:].split(':'));o+=struct.pack('<HHH',0xF,g,tt)
            else:
                g,tt,p=t.split(':');p=bytes.fromhex(p);o+=struct.pack('<HHHH',0xE,int(g),int(tt),len(p))+p
        else: o+=s[i].encode('utf-16le');i+=1
    return bytes(o+b'\0\0')
def build(d,newtexts):
    hdr=bytearray(d[:0x20]); secs=parse(d); out=bytearray()
    for mg,b in secs:
        if mg==b'TXT2':
            n=len(newtexts); b=bytearray(struct.pack('<I',n)); base=4+4*n; body=bytearray()
            for t in newtexts: b+=struct.pack('<I',base+len(body)); body+=t
            b=bytes(b+body)
        out+=mg+struct.pack('<I',len(b))+bytes(8)+b
        while len(out)%16: out.append(0xAB)
    out=hdr+out; struct.pack_into('<I',out,0x12,len(out)); return bytes(out)
