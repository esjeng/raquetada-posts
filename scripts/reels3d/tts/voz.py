import numpy as np, onnxruntime as o, soundfile as sf, espeakng_loader
from phonemizer.backend.espeak.wrapper import EspeakWrapper as E
E.set_library(espeakng_loader.get_library_path()); E.set_data_path(espeakng_loader.get_data_path())
from phonemizer.backend import EspeakBackend
K="/home/claude/tts/kokoro-multi-lang-v1_0/"
TOK={}
for l in open(K+"tokens.txt",encoding="utf8"):
    l=l.rstrip("\n"); a,b=l.rsplit(" ",1); TOK[a if a else " "]=int(b)
V=np.fromfile(K+"voices.bin",dtype=np.float32).reshape(54,510,1,256)
SID=dict(dora=42,alex=43,santa=44)
_s=None; _b=None
def phon(t):
    global _b
    _b=_b or EspeakBackend("pt-br",with_stress=True,preserve_punctuation=True)
    return _b.phonemize([t],strip=True)[0].replace("y","i").replace("æ","ɐ").replace("tʃ","ʧ").replace("dʒ","ʤ")
def fala(t,voz="dora",speed=1.0):
    global _s
    _s=_s or o.InferenceSession(K+"model.onnx")
    p=phon(t); ids=[TOK[c] for c in p if c in TOK]
    a=_s.run(None,{"tokens":np.array([[0]+ids+[0]],dtype=np.int64),"style":V[SID[voz],len(ids)],"speed":np.array([speed],dtype=np.float32)})[0].ravel()
    return a,p
