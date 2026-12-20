import numpy as np, wave
SR=44100; T=31.0
n=int(SR*T); sfx=np.zeros(n); mus=np.zeros(n)
rng=np.random.default_rng(1)
def add(buf,t,x,g=1.0):
    i=int(t*SR); x=x[:max(0,len(buf)-i)]; buf[i:i+len(x)]+=x*g
def pop(): # bụp: 480Hz -> 120Hz, 45ms
    t=np.arange(int(.045*SR))/SR; f=480-360*t/.045; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*55)
def whoosh(d=.2): # vút
    t=np.arange(int(d*SR))/SR; nz=rng.standard_normal(len(t)); k=np.convolve(nz,np.ones(40)/40,'same')
    return k*np.sin(np.pi*t/d)**2*3
def thud():
    t=np.arange(int(.35*SR))/SR; return np.sin(2*np.pi*np.cumsum(90-60*t/.35)/SR)*np.exp(-t*9)
def ding(f=880):
    t=np.arange(int(.5*SR))/SR; return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*2*f*t))*np.exp(-t*7)
def boing():
    t=np.arange(int(.3*SR))/SR; f=300+250*np.sin(2*np.pi*14*t)*np.exp(-t*8); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*8)
for s in [0,3.3,9.6,12.8,15.9,18.4,21.7,27.2]:
    add(sfx,s,whoosh(.2),.5); add(sfx,s+.05,pop(),.9)
for t in [4.2,4.6,6.9]: add(sfx,t,pop(),.8)           # tim hiện ra
add(sfx,11.15,thud(),1.0); add(sfx,11.15,whoosh(.15),.4) # dấu NGỪNG ĐẬP
add(sfx,13.0,boing(),.6)                                 # mệt
add(sfx,17.1,ding(1200),.5)                              # Cu
add(sfx,20.3,ding(660),.5)                               # 500 triệu
add(sfx,24.7,pop(),.9)                                   # bong bóng thoại
add(sfx,27.5,boing(),.5)
# nhạc nền marimba vui, 112 bpm, âm giai ngũ cấp, rất nhỏ
bpm=112; beat=60/bpm; pent=[0,2,4,7,9]; root=196.0
pat=[0,2,4,2,3,1,2,0]
for i in range(int(T/beat)*2):
    t=i*beat/2; d=pat[i%8]; f=root*2**((pent[d%5]+12*(d//5))/12)*2
    tt=np.arange(int(.35*SR))/SR; note=(np.sin(2*np.pi*f*tt)+.3*np.sin(2*np.pi*4*f*tt)*np.exp(-tt*20))*np.exp(-tt*9)
    add(mus,t,note,.25)
    if i%4==0: add(mus,t,np.sin(2*np.pi*root/2*tt)*np.exp(-tt*5),.35)
def wr(x,p):
    x=np.clip(x,-1,1); w=wave.open(p,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close()
wr(sfx/np.max(np.abs(sfx))*.8,'../am_thanh/sfx.wav'); wr(mus/np.max(np.abs(mus))*.8,'../am_thanh/nhac.wav')
