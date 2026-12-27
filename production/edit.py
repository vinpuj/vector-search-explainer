import wave,numpy as np
def read(n):
 with wave.open(str(n)+'.wav') as f:return np.frombuffer(f.readframes(f.getnframes()),'<i2').reshape(-1,2).astype(float)
def piece(n,a,b):
 x=read(n)[round(a*48000):round(b*48000)]
 x[:240]*=np.linspace(0,1,240)[:,None];x[-240:]*=np.linspace(1,0,240)[:,None];return x
def group(*parts):
 x=np.concatenate(parts);x*=min(3000/np.mean(x*x)**.5,30500/abs(x).max());return x
x=np.concatenate([group(read(0)),group(read(1)),group(piece('new2',0,10.8),np.zeros((24000,2)),piece(2,10.8,13.42),piece(2,14.65,17),np.zeros((35040,2))),group(piece('new3',0,11.43),piece(3,11.43,17)),group(np.zeros((33600,2)),piece(4,.7,17))])
for i in range(5):x[i*816000:i*816000+6800]=0
with wave.open('voice.wav','w') as f:f.setparams((2,2,48000,0,'NONE',''));f.writeframes(x.astype('<i2').tobytes())
