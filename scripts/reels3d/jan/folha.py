# folha de capas com data e hora: python3 folha.py saida.jpg colunas n1 n2 ...
import sys,base64; sys.path[:0]=["/home/claude/raquetada-posts/scripts","/home/claude/jan"]; import mg_font; from posts import info; from playwright.sync_api import sync_playwright
o,c,N=sys.argv[1],int(sys.argv[2]),[int(x) for x in sys.argv[3:]]; b=lambda f:"data:image/jpeg;base64,"+base64.b64encode(open(f,"rb").read()).decode(); DS=["SEG","TER","QUA","QUI","SEX","SÁB","DOM"]; import datetime
def cel(n):
    i=info(n); d=datetime.date.fromisoformat(i["data"]); a="#DAFF01" if i["sp"]=="tenis" else "#FF8A3D"
    return f'<div class=c><div class=l style="color:{a}">{DS[d.weekday()]} {d.day:02d}/01 · {i.get("hora","12h")}</div><img src="{b(f"/home/claude/jan/pac/{n}/capa-reel.jpg")}"></div>'
h=f'<!doctype html><meta charset=utf-8><style>{mg_font.css()} body{{margin:0;background:#071C2E;font-family:M;width:{c*420+20}px}} .g{{display:grid;grid-template-columns:repeat({c},400px);gap:26px 20px;padding:20px}} .c img{{width:400px;height:711px;border-radius:14px;display:block}} .l{{font:800 27px M;padding:0 4px 10px;letter-spacing:.5px}}</style><div class=g>{"".join(cel(n) for n in N)}</div>'
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport=dict(width=c*420+20,height=800)); open("/tmp/_f.html","w").write(h); pg.goto("file:///tmp/_f.html"); pg.evaluate("Promise.all([700,800,900].map(w=>document.fonts.load(w+' 40px M')))"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300); pg.screenshot(path=o,type="jpeg",quality=88,full_page=True); br.close(); print(o)
