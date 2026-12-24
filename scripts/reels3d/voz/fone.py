# limites de fonemas: DTW da tomada contra a mesma frase no Piper cadu (durações exatas por fonema)
import ctypes,numpy as np,re,scipy.signal as sg,sys; sys.path[:0]=["/home/claude/voz"]; import motores as mt, ali
_l=ctypes.CDLL("/home/claude/voz/dtw.so"); fp=np.ctypeslib.ndpointer(np.float32,flags="C"); ip=np.ctypeslib.ndpointer(np.int32,flags="C"); _l.dtw.argtypes=[fp,ctypes.c_int,fp,ctypes.c_int,ctypes.c_int,ctypes.c_void_p,ip]
VOG="aeiouɐɛɔʊɪyæəøœɨʉ"
DCT=None
def mf(x):
    """14 cepstros em mel + energia, 10 ms, normalizados"""
    global DCT
    x=np.append(x[0],x[1:]-.97*x[:-1]); x=np.pad(x,200); n=1+(len(x)-400)//160; F=np.lib.stride_tricks.sliding_window_view(x,400)[::160][:n]*np.hamming(400); P=np.abs(np.fft.rfft(F,512))**2; M=np.log(P@ali.MEL.T[:, ::2]+1e-7)
    if DCT is None: k=np.arange(1,14)[:,None]; DCT=np.cos(np.pi*k*(np.arange(40)+.5)/40)
    c=M@DCT.T; c=(c-c.mean(0))/(c.std(0)+1e-6); e=M.mean(1); e=(e-e.mean())/(e.std()+1e-6); f=np.hstack([c*np.linspace(1,.6,13),e[:,None]*1.6]); d=np.gradient(f,axis=0)*1.2; return np.hstack([f,d]).astype(np.float32)
def fonemas(t): return mt.espeak(t)
def ref(ph,seed=0):
    """áudio de referência e lista [(fonema, início, fim)] em s"""
    a,sr,P,w=mt.piper2(ph,"cadu",1.0); c=np.concatenate([[0],np.cumsum(w)]); L=[]
    for i,p in enumerate(P): k=2+2*i; L.append([p,float(c[k]),float(c[k+2])])       # id do fonema + espaço seguinte
    return sg.resample_poly(a,16000,sr),L
def casa(x16,ph):
    """fonemas da frase com tempos na tomada x16 (16 kHz)"""
    r,L=ref(ph); A=mf(r); B=mf(x16.astype(np.float64)); o=np.zeros(len(A),np.int32); _l.dtw(A,len(A),B,len(B),A.shape[1],None,o); f=lambda t: float(np.interp(t*100,np.arange(len(o)),o))/100
    return [[p,round(f(a),3),round(f(b),3)] for p,a,b in L]
def separa(L):
    """agrupa por palavra: lista de listas de fonemas (sem pontuação)"""
    W=[[]]
    for p in L:
        if p[0]==" ": W.append([])
        elif p[0] not in ",.!?;:—-": W[-1].append(p)
    return [w for w in W if w]
