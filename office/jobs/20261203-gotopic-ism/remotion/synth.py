# 124 BPM sintez musiqa: 0–3.87 s yengil intro + riser, 3.87 da drop (ismlar), 14.5 dan outro.
import numpy as np, wave, sys
SR=48000; DUR=19.2; BPM=124; B=60/BPM
n=int(SR*DUR); L=np.zeros(n); R=np.zeros(n)
t=np.arange(n)/SR
def add(sig,start,pan=0.0,g=1.0):
    i=int(start*SR); j=min(n,i+len(sig)); s=sig[:j-i]*g
    L[i:j]+=s*(1-max(pan,0)); R[i:j]+=s*(1+min(pan,0))
def env(d,a=0.005,r=None):
    m=int(d*SR); e=np.ones(m); k=max(1,int(a*SR)); e[:k]=np.linspace(0,1,k)
    rr=np.exp(-np.arange(m)/(SR*(r or d/4))); return e*rr
def kick():
    d=0.35; tt=np.arange(int(d*SR))/SR; f=50+90*np.exp(-tt*30)
    return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*9)
def clap():
    d=0.2; return np.random.randn(int(d*SR))*env(d,0.002,0.04)
def hat():
    d=0.06; x=np.random.randn(int(d*SR)); x=np.diff(x,prepend=0); return x*env(d,0.001,0.015)
def tone(freq,d,shape='saw',r=None):
    tt=np.arange(int(d*SR))/SR
    if shape=='saw': x=sum(np.sin(2*np.pi*freq*k*tt)/k for k in range(1,7))*0.6
    else: x=np.sin(2*np.pi*freq*tt)
    return x*env(d,0.02,r)
np.random.seed(7)
chords=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]  # Am F C G
hz=lambda m:440*2**((m-69)/12)
drop=8*B; outro=30*B
nb=int(DUR/B)+1
for b in range(nb):
    s=b*B; ch=chords[(b//4)%4]
    if b%4==0:
        for m in ch: add(tone(hz(m),4*B,'saw',1.4),s,pan=0.3*(m%3-1),g=0.05 if s<drop else 0.07)
    if s>=drop and s<DUR-0.6:
        add(kick(),s,g=0.9)
        add(tone(hz(ch[0]-24),B*0.9,'sine',0.25),s+B/2,g=0.35)
        if b%2==1: add(clap(),s,g=0.25)
    if s<DUR-0.6:
        add(hat(),s+B/2,pan=0.4,g=0.12 if s<drop else 0.18)
        if s>=drop: add(hat(),s+B/4,pan=-0.4,g=0.07)
    # pluck arpeggio
    if s>=drop and s<outro:
        for k in range(2):
            m=ch[(b*2+k)%3]+12
            add(tone(hz(m),0.25,'saw',0.06),s+k*B/2,pan=(-0.5 if k else 0.5),g=0.08)
# riser 2.3 -> drop
d=drop-2.3; tt=np.arange(int(d*SR))/SR
rs=np.random.randn(len(tt))*np.linspace(0,1,len(tt))**2*0.5+np.sin(2*np.pi*np.cumsum(200+1200*(tt/d)**2)/SR)*np.linspace(0,1,len(tt))**2*0.3
add(rs,2.3,g=0.25)
# impact on 0, drop, outro
for s in (0.0,drop,outro): add(kick(),s,g=1.0); add(np.random.randn(int(0.5*SR))*env(0.5,0.002,0.12),s,g=0.12)
fade=np.ones(n); a=int((DUR-1.6)*SR); fade[a:]=np.linspace(1,0,n-a)
mx=np.stack([L*fade,R*fade],1); mx/=np.abs(mx).max()/0.8
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mx*32767).astype('<i2').tobytes()); w.close()
