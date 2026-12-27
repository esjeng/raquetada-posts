# trilha: música da casa + efeitos + narração
import sys,os; sys.path.insert(0,"/home/claude/work"); import mg,numpy as np,soundfile as sf
from scipy.signal import resample_poly
SR=mg.SR
def tone(f0,f1,d,dec,g): n=int(d*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*np.cumsum(np.linspace(f0,f1,n))/SR)*np.exp(-t/dec)*g
def sfx(rs):
    n=int(.09*SR); clap=rs.randn(n)*np.exp(-np.arange(n)/(.012*SR)); clap=np.convolve(clap,[.4,.3,.2,.1],"same"); clap=clap/np.abs(clap).max()*.6
    m=int(.16*SR); sand=mg._lp(rs.uniform(-1,1,m),.12)*np.exp(-np.arange(m)/(.04*SR))*1.1; step=mg._lp(rs.uniform(-1,1,int(.08*SR)),.2)*np.exp(-np.arange(int(.08*SR))/(.018*SR))*.7
    tt=np.arange(int(.16*SR))/SR; sq=np.sin(2*np.pi*np.cumsum(np.linspace(1500,2300,len(tt)))/SR)*np.sin(np.pi*tt/.16)*.12
    k=int(.9*SR); boom=mg.sfx_boom(rs); fw=np.concatenate([mg.sfx_whoosh(rs,.45)*.7,boom[:k]*.8]); crk=np.zeros(int(.8*SR))
    for _ in range(40): i=rs.randint(0,len(crk)-300); crk[i:i+200]+=rs.uniform(-1,1,200)*np.exp(-np.arange(200)/40)*rs.uniform(.1,.35)
    tick=tone(1800,1700,.05,.008,.4); q=np.arange(int(.22*SR))/SR; sleigh=sum(np.sin(2*np.pi*f*q+p)*np.exp(-q/d) for f,p,d in zip(rs.uniform(4800,10500,26),rs.uniform(0,6.28,26),rs.uniform(.02,.07,26)))*.045; q=np.arange(int(1.4*SR))/SR; ding=sum(np.sin(2*np.pi*f*q)*np.exp(-q/d)*g for f,d,g in((1318.5,.50,.20),(1975.5,.42,.15),(2637,.30,.12),(3951,.18,.07))); heart=np.concatenate([tone(62,48,.18,.06,.9),np.zeros(int(.06*SR)),tone(58,44,.2,.06,.7)]); wrong=np.concatenate([tone(330,310,.13,.09,.30),tone(247,230,.22,.12,.32)]); right=np.concatenate([tone(660,660,.09,.08,.24),tone(990,990,.22,.12,.26)])
    nb=int(2.4*SR); w=rs.uniform(-1,1,nb); w=mg._lp(w,.060)-mg._lp(w,.012); q=np.arange(nb)/SR; brisa=w/np.abs(w).max()*np.sin(np.pi*q/2.4)**.8*(.62+.38*np.sin(2*np.pi*(1.1*q+.25*np.sin(2*np.pi*.9*q))))*.85
    return dict(pock=mg.sfx_pock(),pad=tone(640,520,.08,.014,.62)+tone(300,250,.08,.03,.34),bounce=mg.sfx_bounce(),sand=sand,step=step,swish=mg.sfx_whoosh(rs,.32)*.8,whoosh=mg.sfx_whoosh(rs),pop=mg.sfx_pop(),boom=boom*.6,clap=clap,squeak=sq,fire=fw,crk=crk,tick=tick,heart=heart,wrong=wrong,right=right,sleigh=sleigh,ding=ding,brisa=brisa)
def track(path,total,sport,seed,voices,events,wipes):
    rs=np.random.RandomState(seed+40); mus=mg.music(total,[112,116,120,108][seed%4],"tenis" if sport=="ten" else "praia",seed); vo=np.zeros(len(mus)); fx=np.zeros(len(mus)); S=sfx(rs)
    for t,f in voices:
        a,sr=sf.read(f); a=a if sr==44100 else resample_poly(a,147,80); mg._add(vo,a/np.sqrt(np.mean(a[np.abs(a)>.02]**2))*.17,t)
    for k,t,g in events:
        if k=='pock' and sport!='ten': k='pad'
        mg._add(fx,S[k]*g,t)
    for w in wipes: mg._add(fx,S['whoosh'],w-.28)
    if seed in(124,125):
        bt=60/[112,116,120,108][seed%4]/2; [mg._add(fx,S['sleigh']*(.95 if k%4==2 else .5),k*bt) for k in range(int(total/bt))]
    env=np.convolve(np.abs(vo[::441])>.01,np.ones(35)/35,"same"); duck=1-.68*np.interp(np.arange(len(vo)),np.arange(len(env))*441,np.clip(env*1.6,0,1))
    mus=mus/np.abs(mus).max(); mix=np.tanh((mus*.34*duck+vo*1.25+fx*.42*(1-.35*(1-duck)))*1.25); sf.write(path,(mix/np.abs(mix).max()*.93)[:int(total*SR)],SR,subtype="PCM_16")
