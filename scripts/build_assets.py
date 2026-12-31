"""Rebuilds the static SVGs in assets/. Edit the text below, then: python scripts/build_assets.py"""
from pathlib import Path
from xml.sax.saxutils import escape as e
A=Path(__file__).resolve().parent.parent/"assets"
BG,NAVY,BLUE,RED,W,G="#080808","#071426","#1677FF","#FF304F","#F5F7FA","#8B97A8"
MONO="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
SANS="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif"
def T(x,y,s,size=14,fill=W,font=MONO,extra=""):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{fill}" {extra}>{e(s)}</text>'
def svg(path,w,h,body,label):
    (A/path).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{e(label)}">{body}</svg>\n')

# header: name, rotating roles, grid, pulse
roles=["Full-Stack Developer","AI / ML tinkerer","Frontend engineer","Backend and automation","Networking and infrastructure"]
n,step=len(roles),3
grid="".join(f'<path d="M{x} 0V320" stroke="{BLUE}" stroke-opacity=".08"/>' for x in range(0,1200,40))+"".join(f'<path d="M0 {y}H1200" stroke="{BLUE}" stroke-opacity=".08"/>' for y in range(0,320,40))
rot=""
for i,r in enumerate(roles):
    rot+=f'<g class="r" style="animation-delay:{i*step}s">{T(64,222,"> "+r+"_",24,BLUE)}</g>'
css=f'<style>.r{{opacity:0;animation:r {n*step}s infinite}}@keyframes r{{0%{{opacity:0;clip-path:inset(0 100% 0 0)}}1%{{opacity:1}}9%{{clip-path:inset(0 0 0 0)}}18%{{opacity:1;clip-path:inset(0 0 0 0)}}20%,100%{{opacity:0}}}}@media(prefers-reduced-motion:reduce){{.r{{animation:none}}.r:first-of-type{{opacity:1}}}}</style>'
mark=f'<g transform="translate(990 160)" fill="none"><circle r="100" stroke="{BLUE}" stroke-width="2" stroke-dasharray="120 40"><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="18s" repeatCount="indefinite"/></circle><circle r="78" stroke="{RED}" stroke-width="1.5" stroke-dasharray="30 60"><animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="12s" repeatCount="indefinite"/></circle>{T(0,18,"DN",52,W,SANS,"text-anchor=\"middle\" font-weight=\"800\"")}</g>'
svg("header.svg",1200,320,f'{css}<rect width="1200" height="320" rx="14" fill="{BG}"/>{grid}{T(64,82,"SRI LANKA",16,G,extra="letter-spacing=\"6\"")}{T(60,156,"Dineth Nethsara",68,W,SANS,"font-weight=\"800\"")}{rot}{T(64,272,"Code. Design. Training. Deploy.",18,G)}<rect y="316" width="240" height="4" fill="{RED}"><animate attributeName="x" values="-240;1200" dur="6s" repeatCount="indefinite"/></rect>{mark}',"Dineth Nethsara, full-stack developer from Sri Lanka")

# terminal
lines=[("$ whoami",BLUE),("Dineth Nethsara (dinethnethsaradev)",W),("$ cat team.txt",BLUE),("Death Legion Team, Sri Lanka",W),("$ ls interests/",BLUE),("ai-ml  frontend  backend  automation  architecture  networking",W),("$ cat motto",BLUE),("Code. Design. Training. Deploy.",RED)]
b=f'<rect width="860" height="284" rx="12" fill="{NAVY}" stroke="{BLUE}" stroke-opacity=".4"/>'+"".join(f'<circle cx="{24+i*20}" cy="22" r="6" fill="{c}"/>' for i,c in enumerate([RED,G,BLUE]))
for i,(s,c) in enumerate(lines):
    b+=f'<g>{T(28,66+i*28,s,16,c)}<animate attributeName="opacity" values="0;0;1;1" keyTimes="0;{(i+1)*.07:.2f};{(i+1)*.07+.01:.2f};1" dur="12s" repeatCount="indefinite"/></g>'
b+=f'<rect x="338" y="248" width="9" height="17" fill="{W}"><animate attributeName="opacity" values="1;0" calcMode="discrete" dur="1s" repeatCount="indefinite"/></rect>'
svg("terminal.svg",860,284,b,"Terminal introduction for Dineth Nethsara")

# section headers
for slug,title in [("about","About"),("stack","Stack"),("projects","Projects"),("activity","Activity"),("contact","Contact")]:
    svg(f"section-{slug}.svg",860,48,f'<rect width="860" height="48" rx="8" fill="{NAVY}"/><rect width="5" height="48" fill="{RED}"/>{T(24,31,"// "+title.upper(),18,W,extra="letter-spacing=\"3\"")}<rect y="45" width="120" height="3" fill="{BLUE}"><animate attributeName="x" values="0;740;0" dur="8s" repeatCount="indefinite"/></rect>',title)

# waves
def wave(y,amp): return f"M0 {y} "+"".join(f"Q{x+150} {y+(amp if (x//300)%2==0 else -amp)} {x+300} {y} " for x in range(0,2400,300))
def waves(y,h): return "".join(f'<path d="{wave(y+o,a)}V{h}H0Z" fill="{c}" opacity="{op}"><animateTransform attributeName="transform" type="translate" from="0 0" to="-1200 0" dur="{d}s" repeatCount="indefinite"/></path>' for o,a,c,op,d in [(0,22,BLUE,.35,11),(8,-18,RED,.3,15),(18,14,NAVY,1,19)])
svg("divider.svg",1200,60,waves(30,60),"")
svg("footer.svg",1200,180,f'{waves(50,180)}<rect y="90" width="1200" height="90" fill="{NAVY}"/>{T(600,120,"Code. Design. Training. Deploy.",24,W,extra="text-anchor=\"middle\"")}{T(600,154,"Dineth Nethsara / Sri Lanka",14,G,extra="text-anchor=\"middle\"")}',"Code. Design. Training. Deploy. Dineth Nethsara")

# project cards: slug, name, two lines, language, status
cards=[("fraction","Fraction",["Splits a goal into steps for planner, researcher,","coder, reviewer and writer agents."],"Python · FastAPI · Docker","self-hosted, MIT"),
("hutter","hutter",["Terminal coding agent. Bring your own model:","OpenAI, Anthropic, Gemini or Ollama."],"TypeScript · Electron","planning + active modes"),
("rivo","Rivo",["Dev server and build tool for Node.js with HMR","and no runtime dependencies."],"JavaScript","0.1.0, for small projects"),
("nexus","Nexus",["Our own language: lexer, parser, interpreter,","package manager and registry."],"Nexus language","binaries in Releases"),
("liyoboard","LiyoBoard",["Android keyboard for Sinhala, Tamil and English.","Asks for no internet permission."],"Kotlin · Android","source on GitHub"),
("herobase","Herobase",["Self-hosted backend on PostgreSQL: auth,","realtime, storage and functions."],"PostgreSQL · Node.js","self-hosted")]
for i,(s,name,d,lang,st) in enumerate(cards):
    c=BLUE if i%2==0 else RED
    svg(f"cards/{s}.svg",420,160,f'<rect x="1" y="1" width="418" height="158" rx="10" fill="{BG}" stroke="#1d2b44"/><rect x="1" y="1" width="418" height="158" rx="10" fill="none" stroke="{c}" stroke-width="2" stroke-dasharray="140 1020"><animate attributeName="stroke-dashoffset" from="1160" to="0" dur="7s" repeatCount="indefinite"/></rect>{T(22,38,name,22,W,SANS,"font-weight=\"700\"")}{T(22,70,d[0],13,G,SANS)}{T(22,90,d[1],13,G,SANS)}{T(22,120,lang,12,c)}{T(22,142,st,12,G)}',f"{name}: {' '.join(d)}")

# placeholders until the workflow runs
for f in ["stats","languages","streak","activity","snake","snake-dark"]:
    p=A/f"generated/{f}.svg"
    if not p.exists():
        svg(f"generated/{f}.svg",860,90,f'<rect width="860" height="90" rx="10" fill="{BG}"/>{T(430,52,f"{f}: run the Profile assets workflow to generate",14,G,extra="text-anchor=\"middle\"")}',f"{f} not generated yet")
