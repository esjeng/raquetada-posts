# narração (voz 4, Supertonic 3 M1): tomadas escolhidas e alinhadas por fonema em /home/claude/voz/monta4.py; a versão anterior está em voice_alex.py
import re,os,json,hashlib
def toks(text):
    """[(palavra mostrada, forma falada)]"""
    return [((m.group(1)+m.group(3)),(m.group(2)+m.group(3))) if m.group(1) is not None else (m.group(4),m.group(4)) for m in re.finditer(r"\{([^|}]*)\|([^}]*)\}([.,:;!?…]*)|(\S+)",text)]
VOZ=os.environ.get("VOZ") or (open("/home/claude/jan/VOZ.txt").read().strip() if os.path.exists("/home/claude/jan/VOZ.txt") else "st3-5")   # st3-5 = voz 4; cadu, faber, miro, rafael = brasileiras (voz/narra.py)
def say(text,speed=None):
    f="/home/claude/jan/"+("voz4" if VOZ=="st3-5" else "voz_"+VOZ)+"/"+hashlib.md5((VOZ+"|"+text).encode()).hexdigest()[:14]+".json"; assert os.path.exists(f),("fala sem narração",VOZ,text); return json.load(open(f))
