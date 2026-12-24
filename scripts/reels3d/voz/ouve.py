import sys,json; sys.path[:0]=["/home/claude/voz"]
from monta4 import *; from amostra import rec; import scipy.signal as sg, ali
def w(a,sr): b=sg.resample_poly(a,16000,sr).astype(np.float32); s=rec.create_stream(); s.accept_waveform(16000,b/np.abs(b).max()*.7); rec.decode_stream(s); return s.result.text.strip()
if __name__=="__main__":
    for k in sys.argv[1:]:
        n,i=map(int,k.split(".")); l=R[n][1][i]; G,t,P,h,D,F=carrega(l); print(n,i,t)
        for q in range(len(D)): print("   t%d"%q,w(np.load(f"tk/{h}_{q}.npy"),SR),"¦",D[q]["ouvido"])
