"""Prova il traffico fuori dal gioco: compila le regole vere (RoadNetwork, Precedenze, Itinerario), ci fa girare delle auto sulla rete
vera e conta quante si toccano, quante restano piantate e quanto si aspetta agli incroci. Niente fisica, semafori, pedoni o sorpassi: quelli
si provano in Unity.

  bash Tools/librerie_unity.sh                              # una volta per sessione
  python3 Tools/prova_traffico.py                           # i posti di ZONE, circa un minuto
  python3 Tools/prova_traffico.py --giri 6 --minuti 6 --auto 16 nardo         # per confrontare due versioni: un giro solo cambia troppo per caso
  python3 Tools/prova_traffico.py --minuti 5 --auto 40 galatina,0,0,350      # nome,x,z,raggio in coordinate di gioco (o solo un paese)
"""
import argparse, glob, json, math, os, re, shutil, subprocess, sys, tempfile

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUI)
import compila_csharp as cc
from rete_paesi import Paesi, RES

ZONE = ["galatina", "lecce", "maglie", "nardo", "otranto", "gallipoli"]
MONDO = os.path.join(os.path.dirname(QUI), "Assets", "Salento", "Scripts", "World")


def esporta(fuori):
    """La rete come la costruisce RoadNetwork.Build, in testo: P linea, S svolta vietata, L linea di stop o precedenza, A rampa, E capo da legare al paese."""
    P=Paesi(); D={"trunk","primary","secondary","tertiary","unclassified","residential","living_street","trunk_link","primary_link","secondary_link","tertiary_link"}
    sp=lambda k:13 if k.startswith(('primary','trunk')) else 11 if k.startswith(('secondary','tertiary')) else 5 if k=='living_street' else 8
    pr=lambda k:3 if k.startswith(('primary','trunk')) else 2 if k.startswith(('secondary','tertiary')) else 0 if k=='living_street' else 1
    o=open(fuori,'w'); f=lambda p:' '.join('%.3f %.3f'%q for q in p)
    for t in P.w['towns']:
        fn=RES+'/towns/'+t['id']+'.json'
        if not os.path.exists(fn): continue
        d=json.load(open(fn)); cx,cz=map(float,P.pro.gioco(t['lat'],t['lon']))
        K=111320*math.cos(math.radians(P.w['origin']['lat'])); sx,sz=(d['centerLon']-t['lon'])*K,(d['centerLat']-t['lat'])*110574
        q=lambda v:[(cx+sx+a,cz+sz+b) for a,b in zip(v[::2],v[1::2])]
        for w in d['ways']:
            if w['kind'] not in D or len(w['points'])<4: continue
            if w.get('piazza'):
                a=q(w.get('attraversa',[]))
                for i in range(0,len(a)-1,2): o.write(f"P 5 6 0 1 0 0 0 {t['id']} {f(a[i:i+2])}\n")
                continue
            p=q(w['points']); s=w.get('senso',0); p=p[::-1] if s<0 else p; v=sp(w['kind']); l=w.get('limite',0)
            if l>0: v=min(v,l/3.6) if l<=50 else min(l/3.6,20)
            o.write(f"P {v:.2f} {w.get('width',7)-w.get('stalli',0):.2f} {pr(w['kind'])} 1 0 {int(s!=0)} {int(w.get('ztl',0)!=0)} {t['id']} {f(p)}\n")
        for w in d.get('sottovie',[]):
            if w['kind'] in D: p=q(w['points'])[::-1 if w.get('senso',0)<0 else 1]; o.write(f"B {min(sp(w['kind']),(w.get('limite') or 999)/3.6):.2f} {w['width']} {pr(w['kind'])} 1 0 {int(w.get('senso',0)!=0)} 0 {t['id']} {f([p[0],p[-1]])}\n")
        sv=q(d.get('svolte',[]))
        for i in range(0,len(sv)-2,3): o.write('S '+f(sv[i:i+3])+'\n')
        for s in d.get('segnali',[]):
            if s['k'] in('stop','precedenza'):
                for i in range(0,len(s['p']),5): a=s['p'][i:i+5]; x,z=q(a[:2])[0]; o.write(f"L {x:.2f} {z:.2f} {a[2]} {abs(a[3])/2} {int(s['k']=='stop')}\n")
    # strade fra i paesi
    def sez(l,lato,passo=100):
        r=[]; n=len(l); u=lambda a,b:((b[0]-a[0])/(math.dist(a,b) or 1),(b[1]-a[1])/(math.dist(a,b) or 1))
        for i in range(n):
            a=u(l[i-1],l[i]) if i else (0,0); b=u(l[i],l[i+1]) if i<n-1 else (0,0); d=(a[0]+b[0],a[1]+b[1]); m=math.hypot(*d) or 1; d=(d[0]/m,d[1]/m)
            r.append((l[i][0]+d[1]*lato,l[i][1]-d[0]*lato))
            if i<n-1:
                k=math.ceil(math.dist(l[i],l[i+1])/passo)
                r+=[(l[i][0]+(l[i+1][0]-l[i][0])*j/k+b[1]*lato,l[i][1]+(l[i+1][1]-l[i][1])*j/k-b[0]*lato) for j in range(1,k)]
        return r
    rot=P.rotatorie
    def spezza(l):
        pz=[(l,0,0)]
        for r in rot:
            c=(r['x'],r['z']); new=[]
            for l,da,a in pz:
                from shapely.geometry import LineString,Point
                if LineString(l).distance(Point(c))>1: new.append((l,da,a)); continue
                ora=None; ini=0; T=r['taglio']
                def bordo(x,y):
                    lo,hi=0,1
                    for _ in range(30):
                        m=(lo+hi)/2; p=(x[0]+(y[0]-x[0])*m,x[1]+(y[1]-x[1])*m)
                        if math.dist(p,c)<T: lo=m
                        else: hi=m
                    for b in r['bracci']:
                        if abs(b['x']-p[0])+abs(b['z']-p[1])<2 and b['tipo']!='cieca': return (b['x'],b['z'])
                    return p
                # un vertice dentro ci vuole: se il centro cade in mezzo a un lato lo si aggiunge
                i=min(range(len(l)-1),key=lambda i:LineString(l[i:i+2]).distance(Point(c))); q=LineString(l[i:i+2]); q=q.interpolate(q.project(Point(c))); l=l[:i+1]+[(q.x,q.y)]+l[i+1:]
                for i,p in enumerate(l):
                    if math.dist(p,c)>=T:
                        if ora is None: ora=[]; ini=i>0 or da; ora+= [bordo(l[i-1],p)] if i else []
                        ora.append(p)
                    elif ora is not None: ora.append(bordo(p,l[i-1])); new.append((ora,ini,1)); ora=None
                if ora and len(ora)>1: new.append((ora,ini,a))
            pz=new
        return pz
    for s in P.strade:
        g=P.genere[s['id']]; t=s.get('tipo'); l=list(zip(s['points'][::2],s['points'][1::2]))
        if g=='ferrovia': continue
        if t=='rampa': g='rampa'
        elif t: g='raccordo'
        if g=='superstrada':
            for m in(l,l[::-1]): o.write(f"P 25 7.2 3 0 1 0 0 {s['id']} {f([m[0]]+sez(m,5)+[m[-1]])}\n")
        elif g=='rampa':
            for m,_,_ in spezza(l): o.write(f"P 12 6 1 0 1 0 0 rampa:{s['id']} {f(m)}\nA {f(m)}\n")
        else:
            v=20 if g=='statale' else 9 if g=='sterrata' else 16; pri=3 if g=='statale' else 1 if g=='sterrata' else 2; w=7 if g=='raccordo' else P.larga[s['id']]
            for m,da,a in spezza(l):
                m=sez(m,0); o.write(f"P {v} {w} {pri} 0 0 0 0 {s['id']} {f(m)}\n")
                if not da: o.write('E '+f([m[0]])+'\n')
                if not a: o.write('E '+f([m[-1]])+'\n')
    for r in rot:
        z=lambda v:list(zip(v[::2],v[1::2])); a=z(r['anello']); o.write(f"P 8 8 2 0 1 1 0 rot {f(a+a[:1])}\n")
        for b in r['bracci']:
            for k in('entra','esce'):
                if len(b.get(k,[]))>3: o.write(f"P 10 {b['larga']} 2 0 1 0 0 rot {f(z(b[k]))}\n")
    d=json.load(open(RES+'/segnali_strade.json'))
    for i in range(0,len(d['linee']),5): a=d['linee'][i:i+5]; o.write(f"L {a[0]} {a[1]} {a[2]} {a[3]/2} {int(a[4]>.5)}\n")

    o.close()
    return {t["id"]: tuple(map(float, P.pro.gioco(t["lat"], t["lon"]))) for t in P.w["towns"]}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("zone", nargs="*", default=ZONE)
    ap.add_argument("--minuti", default="4")
    ap.add_argument("--auto", default="40")
    ap.add_argument("--giri", default="1", help="quante volte per posto, ogni volta con altre auto")
    ap.add_argument("--raggio", default="350")
    args = ap.parse_args()

    tmp = tempfile.mkdtemp(prefix="salento_traffico_")
    centri = esporta(os.path.join(tmp, "rete.txt"))
    zone = [z if "," in z else "%s,%.1f,%.1f,%s" % (z, *centri[z], args.raggio) for z in args.zone]

    os.environ.setdefault("DOTNET_ROLL_FORWARD", "Major")
    dati = os.path.join(cc.CASA, "Editor", "Data")
    csc = cc.trova_csc(argparse.Namespace(csc=None, dotnet=None), dati)
    # RoadNetwork senza Build, che vuole il mondo di Unity: qui la rete si legge dal testo
    rete = open(os.path.join(MONDO, "RoadNetwork.cs"), encoding="utf-8").read()
    rete = re.sub(r"public static RoadNetwork Build\(.*?(?=        public bool TryGetEdge)", "", rete, flags=re.S).replace("public class RoadNetwork", "public partial class RoadNetwork")
    with open(os.path.join(tmp, "RoadNetwork.cs"), "w", encoding="utf-8") as f:
        f.write(rete)
    sdk = sorted(glob.glob(os.path.join(os.path.dirname(subprocess.run(["which", csc[0]], capture_output=True, text=True).stdout.strip() or csc[0]), "shared", "Microsoft.NETCore.App", "*")))[-1]
    nucleo = os.path.join(dati, "Managed", "UnityEngine", "UnityEngine.CoreModule.dll")
    lib = [p for p in glob.glob(os.path.join(sdk, "*.dll")) if re.match(r"(System\.|mscorlib|netstandard|Microsoft\.CSharp)", os.path.basename(p)) and "Native" not in p]
    exe = os.path.join(tmp, "prova.dll")
    err, _ = cc.compila("banco", csc, [os.path.join(tmp, "RoadNetwork.cs"), os.path.join(MONDO, "Precedenze.cs"), os.path.join(MONDO, "Itinerario.cs"),
        os.path.join(QUI, "prova_traffico.cs")], lib + [nucleo], ["PROVA"], exe, ["-target:exe", "-optimize+"])
    if err:
        sys.exit(1)
    shutil.copy(nucleo, tmp)
    v = os.path.basename(sdk)
    with open(os.path.join(tmp, "prova.runtimeconfig.json"), "w") as f:
        json.dump({"runtimeOptions": {"tfm": "net" + ".".join(v.split(".")[:2]), "framework": {"name": "Microsoft.NETCore.App", "version": v}}}, f)
    sys.exit(subprocess.run([csc[0], exe, os.path.join(tmp, "rete.txt"), args.minuti, args.auto, args.giri] + zone).returncode)


if __name__ == "__main__":
    main()
