"""Draws how the 10 Secure by Design principles fit together (SVG).

Used by build_figures.py. Plain standard-library Python.
"""
import html

W,H=1800,1070
o=[]
def esc(s): return html.escape(s)
def text(x,y,lines,size=13,weight=400,fill="#1d2b36",anchor="middle"):
    if isinstance(lines,str): lines=lines.split("\n")
    lh=size*1.25; y0=y-(len(lines)-1)*lh/2
    for i,l in enumerate(lines):
        o.append(f'<text x="{x}" y="{y0+i*lh:.1f}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" dominant-baseline="middle">{esc(l)}</text>')
def rect(x,y,w,h,fill,stroke,rx=8,sw=1.5,dash=None):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def arrow(pts,color="#3d6f8f",w=2,dash=None,head=True):
    p=" ".join(f"{a},{b}" for a,b in pts); d=f' stroke-dasharray="{dash}"' if dash else ''
    mid={"#3d6f8f":"b","#c0612b":"o","#4d8f3d":"g","#6b4fa0":"p"}[color]
    m=f' marker-end="url(#a{mid})"' if head else ''
    o.append(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{w}"{d}{m}/>')
TIER={"gov":("#e3f1e0","#4d8f3d"),"des":("#e2eef7","#3d6f8f"),"chg":("#fde3d3","#b5541c")}
def principle(x,y,w,h,n,title,items,tier):
    f,s=TIER[tier]; rect(x,y,w,h,f,s)
    o.append(f'<circle cx="{x+26}" cy="{y+26}" r="16" fill="#1d2b36"/>'); text(x+26,y+26,n,14,700,"#fff")
    text(x+50,y+26,title,14,700,anchor="start")
    for i,it in enumerate(items): text(x+50,y+54+i*18,"• "+it,12,400,"#a3201c","start")
o.append(f'<rect width="{W}" height="{H}" fill="#fff"/>')
text(40,38,"The 10 Secure by Design principles: how they fit together",24,700,anchor="start")
text(40,68,"Redrawn from the author's hierarchy view. Governance roots drive design; continuous assurance wraps the lot and feeds back.",14,400,"#55636e","start")
# tier labels
for y,h,l,t in [(150,80,"Root","gov"),(285,150,"Governance\nprinciples","gov"),(515,230,"Design\nprinciples","des"),(785,140,"Change","chg")]:
    f,s=TIER[t]; rect(30,y,200,h,"#fff",s,10); text(130,y+h/2,l,17,700)
# ring (principle 9)
rect(255,110,1490,890,"none","#6b4fa0",44,6)
# arrowheads showing the ring turning clockwise
for pts in ["1290,98 1322,110 1290,122", "1733,630 1745,662 1757,630",
            "710,988 678,1000 710,1012", "243,410 255,378 267,410"]:
    o.append(f'<polygon points="{pts}" fill="#6b4fa0"/>')
rect(530,90,940,42,"#ece6f7","#6b4fa0",21,2)
o.append('<circle cx="556" cy="111" r="15" fill="#6b4fa0"/>'); text(556,111,"9",14,700,"#fff")
text(1010,111,"Embed continuous assurance: regular testing, ongoing reviews, KPIs and metrics, ITHC, CAAT reviewed at least quarterly",13,600)
# root
rect(855,160,290,60,"#ffffff","#1d2b36",8,2); text(1000,190,"Cyber security risk management",15,700)
arrow([(1000,220),(1000,250),(480,250),(480,283)]); arrow([(1000,250),(1000,283)])
# tier 1
principle(310,285,340,150,"1","Create responsibility",["Assign SRO / risk owner; RACI","Define policies","GRC oversight","Security plan / SMP"],"gov")
principle(830,285,340,150,"3","Adopt a risk-driven approach",["Threat model and intel","Security risk assessment","Risk register and appetite","Security requirements"],"gov")
principle(1350,285,340,150,"2","Source secure products",["Use trusted vendors","Verify product security","SAL / requirements flow-down","DCC flow-down"],"gov")
arrow([(650,360),(828,360)]); text(739,348,"owns and accepts",11,600,"#3d6f8f")
arrow([(1170,360),(1348,360)]); text(1259,348,"supplier requirements",11,600,"#3d6f8f")
# tier 2
xs=[278,570,862,1154,1446]; bw,by,bh=278,518,152
D=[("5","Detect and respond",["SIEM use cases","SOC monitoring","Respond to incidents"]),
   ("4","Usable security controls",["Design for usability","Ensure accessibility","Minimise user error"]),
   ("6","Flexible architectures",["Modular and scalable","Adapt to changes","Integration activities"]),
   ("8","Defend in depth",["Multiple layers, redundancy","Zero trust, identity","Protect data, encryption"]),
   ("7","Minimise attack surface",["Reduce entry points","Hardening","Apply patches"])]
for x,(n,t,it) in zip(xs,D): principle(x-8 if x==278 else x,by,bw-8 if x==278 else bw-14,bh,n,t,it,"des")
centres=[x+bw/2-10 for x in xs]
o.append(f'<line x1="{centres[0]}" y1="478" x2="{centres[-1]}" y2="478" stroke="#3d6f8f" stroke-width="2"/>')
o.append(f'<line x1="1000" y1="435" x2="1000" y2="478" stroke="#3d6f8f" stroke-width="2"/>')
for c in centres: arrow([(c,478),(c,516)])
text(700,466,"risk drives every design decision",11,600,"#3d6f8f")
arrow([(1655,435),(1655,516)],color="#4d8f3d",dash="5 4"); text(1662,500,"products",11,600,"#4d8f3d","start")
# HLD/LLD tag
c6,c8=centres[2],centres[3]
rect(c6-110,684,c8-c6+220,32,"#fff","#3d6f8f",6,1.5,"4 3"); text((c6+c8)/2,700,"Layering and modularity decided in HLD / LLD",12,600,"#3d6f8f")
for c in (c6,c8): o.append(f'<line x1="{c}" y1="670" x2="{c}" y2="684" stroke="#3d6f8f" stroke-width="1.5" stroke-dasharray="4 3"/>')
# tier 2 -> 10 bus
for c in centres: o.append(f'<line x1="{c}" y1="670" x2="{c}" y2="752" stroke="#c0612b" stroke-width="2"/>' if c not in (c6,c8) else f'<line x1="{c}" y1="716" x2="{c}" y2="752" stroke="#c0612b" stroke-width="2"/>')
o.append(f'<line x1="{centres[0]}" y1="752" x2="{centres[-1]}" y2="752" stroke="#c0612b" stroke-width="2"/>')
arrow([(1000,752),(1000,786)],color="#c0612b")
principle(830,788,340,140,"10","Make changes securely",["Change requests, controlled updates","Impact review against risk register","Acceptance testing, ITHC, patching"],"chg")
# feedback
arrow([(1000,928),(1000,994)],color="#c0612b"); text(1010,962,"every change assured",11,600,"#c0612b","start")
arrow([(1745,452),(1100,452),(1100,437)],color="#6b4fa0",dash="6 4")
text(1420,444,"findings update threat model and risk register",11,600,"#6b4fa0")
arrow([(830,858),(790,858),(790,772),(848,772),(848,439)],color="#c0612b",dash="6 4")
text(782,815,"impact review",11,600,"#c0612b","end")
# key
text(40,1040,"Unofficial redraw for “Secure by Design, Minus the Smoke and Mirrors”. Not MOD or NCSC endorsed. Principle wording simplified from the GOV.UK Secure by Design principles.",12,400,"#55636e","start")
defs="<defs>"+"".join(f'<marker id="a{k}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>' for k,c in [("b","#3d6f8f"),("o","#c0612b"),("g","#4d8f3d"),("p","#6b4fa0")])+"</defs>"
SVG=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">{defs}'+"\n".join(o)+"</svg>"
