# narração (voz 4, Supertonic 3 M1): tomadas escolhidas e alinhadas por fonema em /home/claude/voz/monta4.py; a versão anterior está em voice_alex.py
import re,os,json,hashlib
def toks(text):
    """[(palavra mostrada, forma falada)]"""
    return [((m.group(1)+m.group(3)),(m.group(2)+m.group(3))) if m.group(1) is not None else (m.group(4),m.group(4)) for m in re.finditer(r"\{([^|}]*)\|([^}]*)\}([.,:;!?…]*)|(\S+)",text)]
def say(text,speed=None):
    f="/home/claude/jan/voz4/"+hashlib.md5(("st3-5|"+text).encode()).hexdigest()[:14]+".json"; assert os.path.exists(f),("fala sem narração",text); return json.load(open(f))
