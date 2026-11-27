import socket,struct,time
class G:
    def __init__(s,port=24689):
        s.s=socket.create_connection(('127.0.0.1',port)); s.s.settimeout(None); s.buf=b''
    def _send(s,p):
        c=sum(p.encode())&0xff; s.s.sendall(b'$'+p.encode()+b'#%02x'%c)
    def _recv(s):
        while True:
            while b'#' not in s.buf or len(s.buf)<s.buf.index(b'#')+3: s.buf+=s.s.recv(65536)
            i=s.buf.index(b'$') if b'$' in s.buf else -1
            j=s.buf.index(b'#',i)
            pkt=s.buf[i+1:j]; s.buf=s.buf[j+3:]; s.s.sendall(b'+'); return pkt.decode()
    def cmd(s,p,reply=True):
        s._send(p)
        return s._recv() if reply else None
    def regs(s):
        r=bytes.fromhex(s.cmd('g')); return struct.unpack_from('<16I',r)
    def mem(s,a,n):
        out=b''
        while n>0:
            k=min(n,0x400); out+=bytes.fromhex(s.cmd('m%x,%x'%(a,k))); a+=k; n-=k
        return out
    def bp(s,a): return s.cmd('Z0,%x,4'%a)
    def rbp(s,a): return s.cmd('z0,%x,4'%a)
    def cont(s): return s.cmd('c')
