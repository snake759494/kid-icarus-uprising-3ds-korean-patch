# RPC 기반 조작: w秒, s:name 스크린샷, t:x,y 터치, 버튼명[*n], h:버튼:초 (홀드)
import sys,time;sys.path.insert(0,'tools/azahar/azahar-windows-msvc-2127.0.1/scripting')
from AzaharRPC import AzaharRPC
r=AzaharRPC(timeout=5)
def press(btns=(),touch=None,hold=0.15):
    r.set_input(buttons=btns,touch=touch); time.sleep(hold); r.set_input(); time.sleep(0.2)
for c in sys.argv[1:]:
    if c.startswith('w'): time.sleep(float(c[1:]))
    elif c.startswith('s:'): r.save_screenshot('_view/'+c[2:]+'.png')
    elif c.startswith('t:'): x,y=map(int,c[2:].split(','));press(touch=(x,y))
    elif c.startswith('h:'): _,b,s=c.split(':');press((b,),hold=float(s))
    else:
        k,_,n=c.partition('*')
        for i in range(int(n or 1)): press((k,))
