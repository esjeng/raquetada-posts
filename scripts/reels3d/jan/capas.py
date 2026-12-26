# capa e story de cada reel: python3 capas.py n1 n2 ...
import sys,os,base64,subprocess,importlib,numpy as np,cv2; sys.path[:0]=["/home/claude/raquetada-posts/scripts","/home/claude/jan"]
from slides import story; from posts import info; from playwright.sync_api import sync_playwright
import mg_font
DY={3:190,19:170,8:130,5:150,7:150,17:90,1:60}; OUT="/home/claude/jan/pac"; A="/home/claude/raquetada-posts/scripts/assets"; NV="#0B2D49"
b64=lambda f,m: f"data:image/{m};base64,"+base64.b64encode(open(f,"rb").read()).decode()
def bg(n,t):
    m=importlib.import_module("reels.r%02d"%n); d=f"/home/claude/jan/r/{n:02d}"
    if hasattr(m,"cena_capa"): # enquadramento próprio da capa
        from stage import pack; d+="c"; q=m.cena_capa(); pack([q],d,dict(sport="tenis" if info(n)["sp"]=="tenis" else "bt",caps=[],wipes=[],n=n)); t=m.CAPA["t"]
    raw=f"/tmp/c_{n:02d}.raw"; subprocess.run(["nice","-n","5","node","load.js","film.js","c",d,raw,str(t)],check=True,cwd="/home/claude/jan"); d=np.fromfile(raw,np.uint8); os.remove(raw); N=1080*1920
    if d.size==N*3: im=d.reshape(1920,1080,3)[:,:,::-1]
    elif d.size==N*3//2: im=cv2.cvtColor(d.reshape(1920*3//2,1080),cv2.COLOR_YUV2BGR_I420)
    else: raise SystemExit(d.size)
    f=f"/tmp/c_{n:02d}.png"; cv2.imwrite(f,im); return f
FIT="document.querySelectorAll('[data-w]').forEach(e=>{const w=+e.dataset.w;const s=parseFloat(getComputedStyle(e).fontSize);const m=e.scrollWidth;if(m>w)e.style.fontSize=(s*w/m)+'px'})"
def html(n,f,C,acc):
    L=[f'<span style="color:{acc}">{x[1:-1]}</span>' if x[0]=='*' else x for x in C["titulo"]]
    return f'''<!doctype html><meta charset=utf-8><style>{mg_font.css()} *{{margin:0;box-sizing:border-box}} body{{width:1080px;height:1920px;overflow:hidden;font-family:M;color:#F4F6F8;background:{NV}}} div,img{{position:absolute}} .l{{position:static;display:table;white-space:nowrap}}</style>
<img src="{b64(f,'png')}" style="left:0;top:{C.get('dy',DY.get(n,0))}px"><div style="left:0;right:0;top:0;height:{860+min(120,C.get('dy',DY.get(n,0)))}px;background:linear-gradient({NV} 58%,rgba(11,45,73,0))"></div>
<img src="{b64(A+'/logo-small.png','png')}" style="left:64px;top:74px;width:96px"><div style="left:72px;top:300px;font:800 32px M;letter-spacing:6px;color:{acc};white-space:nowrap">{C["over"]}</div>
<div style="left:66px;top:356px;width:950px;font:900 112px/1.02 M;letter-spacing:-3px;white-space:nowrap" data-w="950">{"<br>".join(L)}</div>
<div style="right:60px;top:1580px;padding:14px 34px 16px;border-radius:60px;background:{acc};color:{NV};font:800 40px M;white-space:nowrap">{C["chip"]}</div>'''
if __name__=="__main__":
    with sync_playwright() as p:
        br=p.chromium.launch(); pg=br.new_page(viewport=dict(width=1080,height=1920))
        def shot(h,f,q=92): open("/tmp/_c.html","w").write(h); pg.goto("file:///tmp/_c.html"); pg.evaluate("Promise.all([500,600,700,800,900].map(w=>document.fonts.load(w+' 40px M')))"); pg.evaluate("document.fonts.ready"); pg.evaluate(FIT); pg.wait_for_timeout(250); pg.screenshot(path=f,type="jpeg",quality=q)
        for n in map(int,sys.argv[1:]):
            I=info(n); C=importlib.import_module("reels.r%02d"%n).CAPA; d=f"{OUT}/{n:02d}"; os.makedirs(d,exist_ok=True); acc="#DAFF01" if I["sp"]=="tenis" else "#FF8A3D"; shot(html(n,bg(n,C["t"]),C,acc),d+"/capa-reel.jpg"); shot(story(dict(esporte=I["sp"],tipo="reels",story=I["story"]),b64(d+"/capa-reel.jpg","jpeg")),d+"/story.jpg"); open(d+"/caption.txt","w").write(I["caption"]); open(d+"/legenda.txt","w").write(I["cab"]+I["caption"]); open(d+"/meta.txt","w").write(I["desc"]); print("capa",n,flush=True)
        br.close()
