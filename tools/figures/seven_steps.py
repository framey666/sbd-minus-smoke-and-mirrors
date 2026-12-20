"""Draws the seven MOD Secure by Design steps as one flow (SVG).

Used by build_figures.py. Plain standard-library Python.
"""
import html
W,H=2700,1060
o=[]
def esc(s): return html.escape(s)
def text(x,y,lines,size=13,weight=400,fill="#1d2b36",anchor="middle"):
    if isinstance(lines,str): lines=lines.split("\n")
    lh=size*1.25; y0=y-(len(lines)-1)*lh/2
    for i,l in enumerate(lines):
        o.append(f'<text x="{x}" y="{y0+i*lh:.1f}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" dominant-baseline="middle">{esc(l)}</text>')
def box(x,y,w,h,label,fill="#dbeaf5",stroke="#3d6f8f",size=13,rx=8,weight=400,tc="#1d2b36",dash=None):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"{d}/>')
    if label: text(x+w/2,y+h/2,label,size,weight,tc)
def diamond(cx,cy,r,label,fill,stroke,size=12,tc="#1d2b36"):
    o.append(f'<polygon points="{cx},{cy-r} {cx+r},{cy} {cx},{cy+r} {cx-r},{cy}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
    text(cx,cy,label,size,600,tc)
MK={"#c0612b":"o","#1d2b36":"k","#6b4fa0":"p","#2f6fa8":"b"}
def arrow(pts,color="#c0612b",w=2,dash=None,both=False):
    p=" ".join(f"{a},{b}" for a,b in pts); m=MK[color]
    d=f' stroke-dasharray="{dash}"' if dash else ''
    s=f' marker-start="url(#{m})"' if both else ''
    o.append(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{w}"{d} marker-end="url(#{m})"{s}/>')
def pill(x0,x1,y,num,label,ls=13):
    cx=(x0+x1)/2; w=x1-x0-16
    o.append(f'<rect x="{cx-w/2}" y="{y}" width="{w}" height="46" rx="23" fill="#f6d55c" stroke="#a88a1c" stroke-width="1.5"/>')
    o.append(f'<circle cx="{cx-w/2+24}" cy="{y+23}" r="15" fill="#fff" stroke="#a88a1c" stroke-width="1.5"/>')
    text(cx-w/2+24,y+23,num,14,700); text(cx+14,y+23,label,ls,600)
def vline(x,y1,y2): o.append(f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" stroke="#8a9aa6" stroke-width="1.2" stroke-dasharray="3 5"/>')

# column edges
C=[(170,430),(440,700),(710,1010),(1020,1700),(1710,1980),(2000,2250),(2260,2660)]
mid=lambda i:(C[i][0]+C[i][1])/2
o.append(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')
text(40,38,"MOD Secure by Design: the seven steps as one flow",24,700,anchor="start")
text(40,68,"Redrawn from an example delivery-team flow. Illustrative: the boxes in each step are examples, not a template. The service in step 7 is one example.",14,400,"#55636e","start")
box(30,95,1960,850,None,fill="#f1f6fa",stroke="#9bb3c4",rx=14)
box(1995,95,680,850,None,fill="#fdf1ec",stroke="#d9a58c",rx=14)
text(46,116,"DELIVERY",13,700,"#3d6f8f","start")
text(2660,116,"IN SERVICE: CONTINUOUS ASSURANCE",13,700,"#a3542c","end")
for x0,_ in C[1:]: vline(x0-5,140,830)
vline(160,140,830)
for i,l in enumerate(["Context","Plan","Risk management","Define security controls","Supply chain","Assure, verify, test","Through-life"]):
    pill(C[i][0],C[i][1],135,str(i+1),l,13 if i!=5 else 12)
MY=440
# entry points
box(45,MY-30,100,60,"New\ncapability",fill="#1d2b36",stroke="#1d2b36",tc="#fff",size=12,weight=600,rx=30)
arrow([(145,MY),(183,MY)])
diamond(95,630,55,"Impact\nreview","#b5541c","#7d3712",12,"#fff")
# step 1
box(185,MY-110,230,80,"Governance structure:\nSRO, risk owner, DTSL")
box(185,MY+10,230,90,"Business definition\nand context: boundary,\nassets, data, users")
arrow([(300,MY-30),(300,MY+8)])
arrow([(415,MY+55),(453,MY+55)])
# step 2
box(455,MY-110,230,80,"Security approach:\nrisk method,\ncontrol index")
box(455,MY+10,230,90,"Security management\nplan (SMP), assurance\nand test plan")
arrow([(570,MY-30),(570,MY+8)])
arrow([(150,630),(570,630),(570,MY+102)])
text(360,618,"change enters at step 2",11,600,"#a3542c")
arrow([(685,MY+55),(723,MY+55)])
# step 3
box(725,240,160,310,None,fill="#ffffff",stroke="#3d6f8f")
text(805,262,"Threat and risk\nassessment",13,600)
box(740,300,130,95,"Macro-level\nthreats and\nrisks")
box(740,420,130,115,"Programme-level\nthreat model,\nrisks (CIA)",)
arrow([(885,MY+55),(895,MY+55)])
diamond(945,MY+55,52,"Risk\nregister","#f7c6cc","#b54b5a",13)
arrow([(997,MY+55),(1033,MY+55)])
# step 4
box(1035,MY-10,145,130,"Control index\n(CSF 2.0;\nDef Stan 05-138\nfor suppliers)")
box(1195,MY-10,145,130,"Controls traced\nto risks:\nphysical,\ntechnical,\nadmin")
arrow([(1180,MY+55),(1193,MY+55)]); arrow([(1340,MY+55),(1358,MY+55)])
box(1360,215,330,470,None,fill="#eef7fb",stroke="#2d8fb8",rx=12)
text(1420,236,"Example controls",12,700,"#1f6f91")
text(1560,236,"System design",12,700,"#1f6f91")
ctr=["IdAM","Information\nprotection","Cloud security\ncontrols","Endpoint\nsecurity","Logging and\nSIEM","Security\noperations","Data\nmanagement","Policies and\nprocedures"]
for i,c in enumerate(ctr): box(1368,255+i*52,104,44,c,fill="#ffffff",stroke="#5b7c8f",size=10.5,rx=20)
box(1485,252,140,420,None,fill="#ffffff",stroke="#5b7c8f",rx=8)
text(1555,268,"System or service",11,600,"#55636e")
sd=[("Landing zone","#f9c784"),("Cloud (CSP)\nservices\nassurance","#f9c784"),("Non-CSP\ncloud\ncontrols","#f9c784"),("Enterprise\ntechnology\ncontrols","#a8d4f0"),("HLD / LLD","#a8d4f0")]
for i,(c,f) in enumerate(sd): box(1495,284+i*77,120,68,c,fill=f,stroke="#8a7a5a" if f=="#f9c784" else "#4f86a8",size=11)
o.append('<rect x="1636" y="260" width="44" height="400" rx="22" fill="none" stroke="#1d2b36" stroke-width="3"/>')
o.append('<polygon points="1636,430 1628,448 1644,448" fill="#1d2b36"/><polygon points="1680,490 1672,472 1688,472" fill="#1d2b36"/>')
o.append('<text x="1658" y="460" font-size="12" font-weight="600" fill="#1d2b36" text-anchor="middle" transform="rotate(-90 1658 460)" dominant-baseline="middle">High-level to low-level design iterations</text>')
arrow([(1690,MY+55),(1723,MY+55)])
# step 5
box(1725,250,240,80,"Map the supply chain;\nrate suppliers by\nwhat they could do")
box(1725,355,240,80,"Measurable requirements;\nSAL and DCC\nflowed down by contract")
box(1725,MY+15,240,80,"Supplier evidence\njudged against your\ncontrol index")
box(1725,555,240,60,"Risk register updated",fill="#f7c6cc",stroke="#b54b5a",size=12)
for a,b in [(330,353),(435,MY+13),(MY+95,553)]: arrow([(1845,a),(1845,b)])
arrow([(1965,MY+55),(2013,MY+55),(2013,285),(2028,285)])
# step 6
box(2030,250,205,70,"Secure service\n(completed system)",fill="#ffffff",stroke="#2d8fb8",size=12,weight=600)
box(2030,345,98,80,"Acceptance\ntest\nreport(s)",fill="#bfe8b4",stroke="#4d8f3d",size=11.5)
box(2137,345,98,80,"Threat-led\nITHC / pen\ntest report",fill="#bfe8b4",stroke="#4d8f3d",size=11.5)
arrow([(2079,320),(2079,343)]); arrow([(2186,320),(2186,343)])
box(2050,MY+15,165,80,"SRO accepts\nresidual risk;\nsign-off",fill="#bfe8b4",stroke="#4d8f3d",weight=600,size=12.5)
arrow([(2079,425),(2079,MY+13)]); arrow([(2186,425),(2186,MY+13)])
arrow([(2215,MY+55),(2273,MY+55)])
# step 7
X7,W7=2275,370
box(X7,250,W7,34,"Governance, risk and compliance",fill="#f6c1d7",stroke="#a8466f",size=12)
tools=["SOC\n(SIEM)","Threat\nintel","Vuln\nmgmt","ITSM","Other"]
tw=(W7-4*8)/5
for i,t in enumerate(tools): box(X7+i*(tw+8),300,tw,64,t,fill="#f6d3e2",stroke="#a8466f",size=11)
for i in range(5):
    cx=X7+i*(tw+8)+tw/2
    arrow([(cx,368),(cx,MY+13)],color="#1d2b36",w=1.5,both=True)
    arrow([(cx,MY+99),(cx,MY+131)],color="#1d2b36",w=1.5,both=True)
box(X7,MY+15,W7,82,"Assured service in operation\n(e.g. cloud collaboration service)",fill="#bfe8b4",stroke="#4d8f3d",size=13,weight=600)
box(X7,MY+133,W7,34,"Service management",fill="#2f6fa8",stroke="#1f4e78",size=12,tc="#fff",weight=600)
diamond(2610,690,44,"Change\nrequest","#b5541c","#7d3712",11,"#fff")
arrow([(2610,MY+167),(2610,644)])
# assurance loop 7 -> 4
arrow([(2645,MY+56),(2665,MY+56),(2665,200),(1525,200),(1525,213)],color="#6b4fa0",dash="6 4",w=2.5)
text(2060,186,"Assurance loop: findings and new threats go back to the risk register and controls (steps 3 to 4)",12,600,"#6b4fa0")
# training lane
TY=755
text(46,TY,"Training",12,700,"#55636e","start")
box(mid(0)-75,TY-28,150,56,"Training\ndiscovery",fill="#2f6fa8",stroke="#1f4e78",tc="#fff",size=12,weight=600)
box(mid(1)-75,TY-28,150,56,"Training needs\nanalysis",fill="#2f6fa8",stroke="#1f4e78",tc="#fff",size=12,weight=600)
diamond(1190,TY,38,"Training\nplan","#f7c6cc","#b54b5a",11)
box(mid(6)-110,TY-28,220,56,"Training delivered;\nrefreshed at each review",fill="#2f6fa8",stroke="#1f4e78",tc="#fff",size=12,weight=600)
arrow([(mid(0)+75,TY),(mid(1)-77,TY)],color="#2f6fa8"); arrow([(mid(1)+75,TY),(1150,TY)],color="#2f6fa8")
arrow([(1228,TY),(mid(6)-112,TY)],color="#2f6fa8")
# CAAT lane
CY=820
o.append(f'<line x1="185" y1="{CY}" x2="2580" y2="{CY}" stroke="#6b4fa0" stroke-width="2" stroke-dasharray="6 4"/>')
text(46,CY,"CAAT",12,700,"#6b4fa0","start")
for x,l in [(mid(0),"Capability registered\non CAAT"),(mid(2),"Risks and gaps\nscored"),(mid(3),"Control maturity and\nrisk-based targets set"),(mid(5),"CAAT (in-service)"),(mid(6),"Reviewed at least quarterly")]:
    tw2=max(len(s) for s in l.split("\n"))*7+22; two="\n" in l
    box(x-tw2/2,CY-(24 if two else 20),tw2,48 if two else 40,l,fill="#ece6f7",stroke="#6b4fa0",size=11,rx=10)
# evidence bar
EY=890
o.append(f'<polygon points="185,{EY-22} 2550,{EY-22} 2550,{EY-34} 2590,{EY} 2550,{EY+34} 2550,{EY+22} 185,{EY+22}" fill="#ffffff" stroke="#1d2b36" stroke-width="1.5"/>')
text(1400,EY,"Collect evidence and signed-off risk acceptances as you go, at every step, so assurance is a by-product of the work and not a last-minute document refresh",14,500)
# change path
arrow([(2610,734),(2610,980),(95,980),(95,687)],w=2.5)
text(1400,996,"Change path: every change request goes through impact review and re-enters at step 2",12,600,"#a3542c")
text(40,1040,"Unofficial redraw for “Secure by Design, Minus the Smoke and Mirrors”. Not MOD or NCSC endorsed. CAAT = Cyber Activity and Assurance Tracker. ITHC = IT Health Check. SAL = Security Aspects Letter.",12,400,"#55636e","start")
defs="<defs>"+"".join(f'<marker id="{k}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>' for c,k in MK.items())+"</defs>"
SVG=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">{defs}'+"\n".join(o)+"</svg>"
