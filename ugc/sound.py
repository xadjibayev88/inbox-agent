"""Ovoz: asl nutq (tozalangan, 48 kHz) + noldan sintez qilingan musiqa + ugc/sfx. 112,5 BPM, −14 LUFS. Musiqa mualliflik huquqidan xoli."""
import subprocess,json,wave
from pathlib import Path
import numpy as np
R=48000; B=16/30; SFX=Path(__file__).parent/'sfx'
hz=lambda m:440*2**((m-69)/12); T=lambda d:np.arange(int(R*d))/R
def ff(a): return np.frombuffer(subprocess.run(['ffmpeg','-v','error',*a,'-ac','1','-ar',str(R),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).copy()
def sfx(f,d=1.6):
    a=ff(['-i',str(SFX/f.split('/')[-1]),'-t',str(d+1)]); a=a[np.argmax(np.abs(a)>.02):][:int(d*R)]; n=min(3000,len(a)); a[-n:]*=np.linspace(1,0,n); return a/max(1e-6,np.abs(a).max())
_V={}
def voice(src,work):   # shovqin olinadi, past gumbur kesiladi, nutq aniqligi ko'tariladi
    f=Path(work)/'voice.f32'
    if not f.exists(): ff(['-i',str(src),'-af','highpass=f=95,afftdn=nr=20:nf=-42:tn=1,equalizer=f=280:t=q:w=1:g=-2.5,equalizer=f=3200:t=q:w=1.1:g=3.5,lowpass=f=11500']).tofile(f)
    return np.fromfile(f,np.float32)
def seg(V,s,e,who):
    a=V[int(s*R):int(e*R)].copy(); env=np.sqrt(np.convolve(a**2,np.ones(1920)/1920,'same')); loud=np.sqrt(np.mean(np.sort(a**2)[-len(a)//3:]))
    th=loud*.16; g=np.clip((env/th),0.12,1)**1.3; g=np.convolve(g,np.ones(960)/960,'same'); a*=g*(.205 if who=='ai' else .19)/max(loud,1e-5)
    n=int(.012*R); k=np.ones(len(a)); k[:n]=np.linspace(0,1,n); k[-n:]=np.linspace(1,0,n); a*=k; return np.tanh(a*1.5)/1.5
def kick(): t=T(.34); return np.sin(2*np.pi*(46*t+8*(1-np.exp(-t*30))))*np.exp(-t*10)
def noise(rng,d,k): t=T(d); return np.diff(rng.standard_normal(len(t)+1))*np.exp(-t*k)
def pizz(m): t=T(.42); f=hz(m); return np.exp(-t*13)*np.minimum(1,t/.002)*(np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)*np.exp(-t*20)+.2*np.sin(6*np.pi*f*t)*np.exp(-t*34))
def bass(m,d): t=T(d); p=2*np.pi*hz(m)*t; return np.tanh(1.7*np.sin(p)+.35*np.sin(2*p))*np.minimum(1,t/.006)*np.exp(-t*2.4)*np.minimum(1,(d-t)/.03)
def pad(ms,d): t=T(d); e=np.minimum(1,t/.25)*np.minimum(1,(d-t)/.4); return e*sum(np.sin(2*np.pi*hz(m)*k*t+i) for i,m in enumerate(ms) for k in(.997,1.004))/len(ms)/2
def boom(): t=T(1.1); return np.sin(2*np.pi*(38*t+12*(1-np.exp(-t*18))))*np.exp(-t*4.2)
def riser(rng,d): t=T(d); q=t/d; return (np.diff(rng.standard_normal(len(t)+1))*q+np.sin(2*np.pi*(200*t+380*t*t/d))*.3*q)*q**2*.3
# har reel o'z garmoniyasi va cholg'u naqshi bilan (minor, hazil-taranglik kayfiyati)
S=[([45,41,43,40],[69,72,76,72,74,71],0),([38,41,36,33],[62,65,69,65,68,65],3),([43,43,39,38],[67,70,74,75,74,70],5),([45,45,41,40],[69,71,72,76,72,71],2),([40,43,45,38],[64,67,71,67,69,66],4)]
def make(n,p,src,work):
    V=voice(src,work); N=int(p['total']/30*R); rng=np.random.default_rng(p['mood']+1); m=np.zeros((N,2)); v=np.zeros(N); x=np.zeros((N,2)); f=lambda k:k/30
    def put(b,s,at,g=1.,pan=0.):
        i=max(0,int(at*R)); s=s[:max(0,N-i)]
        if b.ndim==1: b[i:i+len(s)]+=s*g
        else: b[i:i+len(s),0]+=s*g*(1-max(0,pan)); b[i:i+len(s),1]+=s*g*(1+min(0,pan))
    for at,s,e,who in p['aud']: put(v,seg(V,s,e,who),at)
    ro,mel,sh=S[p['mood']]; beats=int(np.ceil(p['total']/16)); end=p['end']
    for b in range(beats):
        at=b*B; bar=b//4; r=ro[bar%4]; k=b%4; last=b*16>=end; first=bar==0
        if last: continue
        if k in(0,2): put(m,kick(),at,.8)
        if k==2 and not first: put(m,kick(),at+B*.75,.42)
        if k in(1,3): put(m,noise(rng,.16,30),at,.17,.1); 
        for h in range(2 if first else 4): put(m,noise(rng,.05,95),at+h*B/(2 if first else 4),.10 if h%2 else .05,-.3)
        put(m,bass(r,B*.85),at,.34)
        for q in(0,.5): put(m,pizz(mel[(b*2+int(q*2)+sh*bar)%6]+(0 if bar%2==0 else (ro[bar%4]-ro[0])%12-12 if (ro[bar%4]-ro[0])%12>6 else (ro[bar%4]-ro[0])%12)),at+q*B,.17,(-.3,.3)[int(q*2)])
        if k==0: put(m,pad([r+24,r+27 if p['mood']!=3 else r+28,r+31],4*B),at,.11)
    ch=ro[0]; put(m,pad([ch+24,ch+28,ch+31,ch+36],1.6),f(end),.34); put(m,kick(),f(end),.9)
    for i,q in enumerate((24,28,31,36)): put(m,pizz(ch+q+12),f(end)+i*B/4,.3,(-.3,.3)[i%2])
    duck=np.ones(N)   # nutq ostida musiqa pasayadi
    e=np.sqrt(np.convolve(v**2,np.ones(4800)/4800,'same')); duck*=1-.62*np.clip(e/.05,0,1); mute=np.ones(N)
    W=[sfx('whoosh/simple-whoosh-382724.mp3',.8),sfx('whoosh/swoosh-06-351021.mp3',.8),sfx('whoosh/quick-double-swish-sfx-230502.mp3',.8)]; POP=sfx('pop/soft-pop-sfx-433612.mp3',.4); G=lambda *a:sfx(*a)
    def gap(a,b,to=.0): i,j=int(a*R),int(b*R); mute[i:j]=np.minimum(mute[i:j],to)
    for i,(who,st,du,*_) in enumerate(p['clips']):
        if i: put(x,({'whip':G('otish-keskin.mp3',.9),'mask':G('otish-aylanma.mp3',.9),'zoom':G('otish-tez.mp3',.9)}.get(p['whip'][i]) if p['whip'][i] else W[i%2]),f(st)-.12,.3,(-.2,.2)[i%2])
        if who=='count':
            gap(f(st),f(st+du)); put(x,riser(rng,f(40)),f(st),.7)
            for j in range(5): put(x,G('click/ui-sound-270349.mp3',.3),f(st+j*8),.55); put(x,kick(),f(st+j*8),.35+.1*j)
    put(x,W[2],f(p['hookEnd'])-.08,.26); put(x,boom(),0,.55); put(x,W[0],0,.22)
    if p['two']: put(x,boom(),f(79),.75); put(x,W[1],f(79)-.08,.3); gap(f(74),f(84))
    for c in p['caps']:
        if '*' in c[0]: put(x,POP,f(c[1]),.13)
    for q in p['ev']:
        a=f(q[1]); k=q[0]
        if k=='sfx':                                   # agent tanlagan effekt (ugc/sfx/<kayfiyat>-<nom>.mp3); kino-zarba va kino-riser sintez qilinadi
            if q[2]=='kino-zarba': put(x,boom(),a,.75); gap(a-.05,a+.3)
            elif q[2]=='kino-riser': put(x,riser(rng,1.2),max(0,a-1.2),.6)
            else: z=G(q[2]+'.mp3',1.8); put(x,z*min(1,.5/max(1e-3,np.abs(z).max())),a,.45)
        if k=='stat': put(x,W[1],a-.05,.3,.3); put(x,G('texno-hisob.mp3',.55),a,.3); put(x,G('flipcard-91468.mp3',.6),a+.5,.35)
        if k=='bleep':
            b=f(q[2]); t=T(b-a); put(x,np.sin(2*np.pi*1000*t)*np.minimum(1,t/.004)*np.minimum(1,(b-a-t)/.006),a,.17); i,j=int(a*R),int(b*R); v[i:j]=0; gap(a-.02,b)
        if k=='drop': put(x,boom(),a,.8); put(x,W[1],a-.05,.35); gap(a-.12,a+.55)
        if k=='hit': put(x,boom(),a,.75); put(x,noise(rng,.2,24),a,.3); gap(a-.05,a+.4)
        if k=='throw': put(x,W[2],a-.28,.5,-.3); put(x,boom(),a,.75); put(x,noise(rng,.14,38),a,.6); gap(a-.3,a+.4)
        if k=='win': put(x,G('success/success-340660.mp3',1.2),a,.26)
        if k=='shine': put(x,G('scifi/benkirb-shine-1-268902.mp3',1.4),a,.3)
        if k=='prop':
            z={'cash':'success/sfx-acceptation-363730.mp3','book':'click/flipcard-91468.mp3','check':'success/success-340660.mp3'}.get(q[2]); put(x,W[1],a-.05,.3,.3); put(x,G(z,1.2) if z else G('pop/creatorshome-plop-333525.mp3',.5),a+(0 if z else .25),.3)
        if k=='out': put(x,W[2],a,.45,.4)
        if k=='break': put(x,boom(),a,.7); put(x,noise(rng,.18,28),a,.45); gap(a-.05,a+.35)
        if k=='stamp': put(x,boom(),a,.8); put(x,noise(rng,.12,40),a,.7); gap(a-.05,a+.3)
        if k=='unstamp': put(x,G('whoosh/glitch-fx-transitions-8-311809.mp3',.8),a,.35)
    put(x,G('notify/notification-pluck-off-269290.mp3',1.),f(end)+.3,.25)
    k=np.hanning(1441); k/=k.sum(); mute=np.convolve(mute,k,'same'); y=m*(duck*mute)[:,None]*.30+x*.8+v[:,None]
    def lufs(y): 
        r=subprocess.run(['ffmpeg','-v','info','-f','f32le','-ar',str(R),'-ac','2','-i','-','-af','ebur128','-f','null','-'],input=y.astype(np.float32).tobytes(),capture_output=True).stderr.decode(); return float(r.rsplit('I:',1)[1].split('LUFS')[0])
    def lim(y,g): 
        r=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(R),'-ac','2','-i','-','-af',f'volume={g}dB,lowpass=f=16500:p=2,lowpass=f=17500:p=2,aresample=192000,alimiter=limit=0.7:attack=2:release=60:level=0,aresample=48000','-f','f32le','-'],input=y.astype(np.float32).tobytes(),capture_output=True,check=True).stdout
        return np.frombuffer(r,np.float32).reshape(-1,2).astype(float)
    g=-14-lufs(y)
    for _ in range(3): z=lim(y,g); g+=-14-lufs(z)
    y=lim(y,g); y=np.vstack([y,np.zeros((max(0,N-len(y)),2))])[:N]
    fo=int(.25*R); y[-fo:]*=np.linspace(1,0,fo)[:,None]
    out=Path(work)/'out'; out.mkdir(exist_ok=True)
    with wave.open(str(out/f'{n}.wav'),'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes())
    r=np.array([np.sqrt((q**2).mean()) if (q:=v[int(i*R/30):int((i+1)*R/30)]).size else 0 for i in range(p['total'])]); (Path(work)/f'{n}.env.json').write_text(json.dumps([round(float(q),3) for q in np.clip(r/.2,0,1)]))
    sp=v[np.abs(v)>1e-4]; mu=(m*(duck*mute)[:,None]*.30)[np.abs(v)>1e-4]; return f'{n}: ovoz {lufs(y):.1f} LUFS, nutq musiqadan {20*np.log10(np.sqrt((sp**2).mean())/np.sqrt((mu**2).mean())):.0f} dB baland'
