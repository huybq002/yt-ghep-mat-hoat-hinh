import numpy as np, wave, json, os
D=os.path.dirname(os.path.abspath(__file__))+'/..'
tim=json.load(open(D+'/am_thanh/thoi_gian.json'));T=tim['tong']+0.5;SR=44100
n=int(SR*T); sfx=np.zeros(n); mus=np.zeros(n); rng=np.random.default_rng(2)
def add(buf,t,x,g=1.0):
    i=int(t*SR); x=x[:max(0,len(buf)-i)]; buf[i:i+len(x)]+=x*g
def pop(): t=np.arange(int(.045*SR))/SR; f=480-360*t/.045; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*55)
def whoosh(d=.25,up=True):
    t=np.arange(int(d*SR))/SR; nz=rng.standard_normal(len(t)); k=np.convolve(nz,np.ones(30)/30,'same'); return k*np.sin(np.pi*t/d)**2*3
def thud(): t=np.arange(int(.35*SR))/SR; return np.sin(2*np.pi*np.cumsum(90-60*t/.35)/SR)*np.exp(-t*9)
def ding(f=880): t=np.arange(int(.5*SR))/SR; return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*2*f*t))*np.exp(-t*7)
def boing(): t=np.arange(int(.3*SR))/SR; f=300+250*np.sin(2*np.pi*14*t)*np.exp(-t*8); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*8)
def trombone(): # kèn buồn đi xuống: 4 nốt
    out=np.zeros(int(2.0*SR));notes=[(0,.4,233),(.45,.4,220),(.9,.4,208),(1.35,.65,175)]
    for st,d,f in notes:
        t=np.arange(int(d*SR))/SR; fm=f*(1-.04*t/d) if st>1 else f; x=(np.sign(np.sin(2*np.pi*np.cumsum(np.full(len(t),fm))/SR))*.5+np.sin(2*np.pi*np.cumsum(np.full(len(t),fm))/SR))*np.minimum(1,t*30)*np.exp(-t*1.5)
        out[int(st*SR):int(st*SR)+len(x)]+=x
    return out
def cha_ching(): return np.concatenate([ding(1568)[:int(.18*SR)],ding(2093)])
d=tim['dong']
for x in d:
    add(sfx,x['start']-.05,whoosh(.18),.45); add(sfx,x['start'],pop(),.8)
# email bay ra (cảnh 4)
for j in range(8): add(sfx,d[4]['start']+.5+j*.22,whoosh(.3),.35); add(sfx,d[4]['start']+.5+j*.22,ding(1400+60*j)[:int(.2*SR)],.25)
add(sfx,d[0]['start']+.3,boing(),.5)
add(sfx,d[5]['start']+1.0,thud(),1.0)                     # GỬI NHẦM
add(sfx,d[5]['start']+.1,whoosh(.9),.4)
add(sfx,d[6]['start']+1.3,thud(),.9); add(sfx,d[6]['start']+1.3,ding(1046),.5)   # ĐƯỢC NHẬN
add(sfx,d[11]['start']+.2,cha_ching(),.7)                   # $
add(sfx,d[12]['start']+1.2,whoosh(.8),.3); add(sfx,d[12]['start']+2.6,pop(),.9); add(sfx,d[10]['start']+1.6,thud(),.9); add(sfx,d[9]['start']+.3,whoosh(.7),.4)
add(sfx,d[13]['start']+.1,trombone(),.55)                   # lặng người
for k in range(5): add(sfx,d[14]['start']+.2+k*.3,pop(),.35)
add(sfx,d[15]['start']+2.0,boing(),.5)  # bò bõm
# nhạc nền marimba vui 104 bpm
bpm=104;beat=60/bpm;pent=[0,2,4,7,9];root=220.0;pat=[0,2,4,2,3,1,2,4,5,4,2,1,0,2,1,0]
for i in range(int(T/beat)*2):
    t=i*beat/2;dd=pat[i%16];f=root*2**((pent[dd%5]+12*(dd//5))/12)
    tt=np.arange(int(.35*SR))/SR;note=(np.sin(2*np.pi*f*tt)+.3*np.sin(2*np.pi*4*f*tt)*np.exp(-tt*20))*np.exp(-tt*9);add(mus,t,note,.25)
    if i%4==0: add(mus,t,np.sin(2*np.pi*root/2*tt)*np.exp(-tt*5),.35)
def wr(x,p):
    x=np.clip(x,-1,1);w=wave.open(p,'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype(np.int16).tobytes());w.close()
wr(sfx/np.max(np.abs(sfx))*.8,D+'/am_thanh/sfx.wav');wr(mus/np.max(np.abs(mus))*.8,D+'/am_thanh/nhac.wav')
