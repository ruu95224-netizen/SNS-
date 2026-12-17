import numpy as np
from scipy.io import wavfile
SR=44100; BPM=84; beat=60/BPM; DUR=38.5
def hz(n): return 440*2**((n-69)/12)
def note(f,dur,vol=.3,decay=3,harm=((1,1),(2,.35),(3,.12),(4,.04))):
    t=np.arange(int(SR*dur))/SR
    w=sum(a*np.sin(2*np.pi*f*h*t) for h,a in harm)
    return vol*w*np.exp(-decay*t)*(1-np.exp(-120*t))
out=np.zeros(int(SR*(DUR+3)))
def add(x,t0):
    i=int(t0*SR); out[i:i+len(x)]+=x[:len(out)-i]
# F - G - Em - Am (each 2 bars of 4 beats)
chords=[[53,57,60,64],[55,59,62,65],[52,55,59,62],[57,60,64,67]]
bass=[41,43,40,45]
mel=[[72,None,69,None,67,None,69,72],[74,None,71,None,67,None,None,None],
     [71,None,67,None,64,None,67,71],[69,None,None,None,72,None,None,None]]
bar=4*beat; t=0; k=0
while t<DUR:
    c=k%4
    for rep in range(2):
        tb=t+rep*bar
        if tb>=DUR: break
        for n in chords[c]: add(note(hz(n),bar*1.2,.07,1.2),tb)          # soft pad-ish piano
        add(note(hz(bass[c]),bar,.16,1.0,((1,1),(2,.2))),tb)
        # gentle arpeggio
        for i,n in enumerate([chords[c][0]+12,chords[c][2]+12,chords[c][1]+12,chords[c][3]]):
            add(note(hz(n),beat*1.5,.045,4),tb+i*beat)
        if tb>=bar*4 and rep==0:   # melody enters after intro (~11s)
            for i,n in enumerate(mel[c]):
                if n: add(note(hz(n),beat*1.6,.09,3.2),tb+i*beat/2*2/2)
    t+=2*bar; k+=1
# light pulse: soft kick on beats 1 and 3 after intro
nb=int(DUR/beat)
for b in range(8,nb):
    if b%2==0:
        tt=np.arange(int(SR*.25))/SR
        kick=.18*np.sin(2*np.pi*(55+60*np.exp(-30*tt))*tt)*np.exp(-14*tt)
        add(kick,b*beat)
# reverb (simple multi-tap)
rev=out.copy()
for d,g in [(.031,.35),(.047,.3),(.071,.25),(.113,.2),(.167,.15),(.241,.1)]:
    s=int(d*SR); rev[s:]+=g*out[:-s]
out=rev[:int(SR*DUR)]
out/=np.max(np.abs(out)); out*=.8
fi=int(SR*1.0); out[:fi]*=np.linspace(0,1,fi)
fo=int(SR*3); out[-fo:]*=np.linspace(1,0,fo)
st=np.stack([out,np.roll(out,int(.012*SR))],1)
wavfile.write('bgm.wav',SR,(st*32767).astype(np.int16))
