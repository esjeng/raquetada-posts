# motores de voz em português: Supertonic 3 (sid) e Piper (cadu, jeff, faber)
import sherpa_onnx as so, numpy as np, json, os, onnxruntime as ort, sys
V="/home/claude/voz/"; _c={}
def st3(text,sid,speed=1.0,steps=12,seed=None):
    if "st3" not in _c:
        d=V+"d_st3/"; m=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(duration_predictor=d+"duration_predictor.int8.onnx",text_encoder=d+"text_encoder.int8.onnx",vector_estimator=d+"vector_estimator.int8.onnx",vocoder=d+"vocoder.int8.onnx",tts_json=d+"tts.json",unicode_indexer=d+"unicode_indexer.bin",voice_style=d+"voice.bin"),num_threads=1,provider="cpu"); _c["st3"]=so.OfflineTts(so.OfflineTtsConfig(model=m))
    g=so.GenerationConfig(); g.sid=sid; g.speed=speed; g.num_steps=steps; g.extra={"lang":"pt"}; a=_c["st3"].generate(text,g); return np.array(a.samples,np.float32),a.sample_rate
def piper(text,nome,speed=1.0):
    if nome not in _c:
        d=(V+f"d_vits-piper-pt_BR-{nome}-medium/") if nome!="faber" else "/home/claude/tts/vits-piper-pt_BR-faber-medium/"
        m=so.OfflineTtsModelConfig(vits=so.OfflineTtsVitsModelConfig(model=d+f"pt_BR-{nome}-medium.onnx",lexicon="",tokens=d+"tokens.txt",data_dir=d+"espeak-ng-data",noise_scale=.60,noise_scale_w=.75,length_scale=1.0),num_threads=1); _c[nome]=so.OfflineTts(so.OfflineTtsConfig(model=m))
    a=_c[nome].generate(text,sid=0,speed=speed); return np.array(a.samples,np.float32),a.sample_rate
def f0(a,sr):
    """F0 mediana e variação (semitons), por autocorrelação"""
    x=a if sr<=24000 else a[::2]; r=sr if sr<=24000 else sr//2; n=int(.04*r); o=[]
    for i in range(0,len(x)-n*2,int(.01*r)):
        w=x[i:i+n*2]; 
        if np.sqrt((w**2).mean())<.02: continue
        w=w-w.mean(); c=np.correlate(w,w,"full")[len(w)-1:]; lo,hi=int(r/320),int(r/65); k=lo+int(np.argmax(c[lo:hi])); 
        if c[k]>.45*c[0]: o.append(r/k)
    o=np.array(o); return (round(float(np.median(o))),round(float(np.std(12*np.log2(o/np.median(o)))),2)) if len(o) else (0,0)
# Piper direto no onnxruntime, com fonemas próprios e duração por fonema
def _dir(nome):
    if nome=="faber": return "/home/claude/tts/vits-piper-pt_BR-faber-medium/","pt_BR-faber-medium.onnx"
    q="high" if nome in("miro","dii") else "medium"; return V+f"d_vits-piper-pt_BR-{nome}-{q}/",f"pt_BR-{nome}-{q}.onnx"
def _pp(nome):
    k="ort_"+nome
    if k not in _c:
        d,f=_dir(nome); f=d+f; g=V+f"{nome}_dur.onnx"
        if not os.path.exists(g):
            import onnx; m=onnx.load(f); c=[n for n in m.graph.node if n.op_type=="Ceil"]; assert c; vi=onnx.helper.make_tensor_value_info(c[0].output[0],onnx.TensorProto.FLOAT,None); m.graph.output.append(vi); onnx.save(m,g)
        o=ort.SessionOptions(); o.intra_op_num_threads=1; _c[k]=(ort.InferenceSession(g,o),json.load(open(f+".json")))
    return _c[k]
def espeak(t):
    from phonemizer.backend.espeak.wrapper import EspeakWrapper as E
    import espeakng_loader
    if "esp" not in _c:
        E.set_library(espeakng_loader.get_library_path()); E.set_data_path(espeakng_loader.get_data_path()); from phonemizer.backend import EspeakBackend; _c["esp"]=EspeakBackend("pt-br",with_stress=True,preserve_punctuation=True)
    return _c["esp"].phonemize([t],strip=True)[0]
def piper2(ph,nome,speed=1.0,ns=.62,nw=.78,seed=1):
    s,J=_pp(nome); M=J["phoneme_id_map"]; import unicodedata; P=[c for c in unicodedata.normalize("NFD",ph) if c in M]; ids=[M["^"][0],0]
    for c in P: ids+=[M[c][0],0]
    ids.append(M["$"][0]); r=s.run(None,{"input":np.array([ids],np.int64),"input_lengths":np.array([len(ids)],np.int64),"scales":np.array([ns,1/speed,nw],np.float32)}); a=r[0].ravel().astype(np.float32); w=r[1].ravel()*256/J["audio"]["sample_rate"]; return a,J["audio"]["sample_rate"],P,w
