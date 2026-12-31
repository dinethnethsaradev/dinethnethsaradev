"""Draws stats, language, streak and activity SVGs from the GitHub GraphQL API."""
import json, os, urllib.request, datetime as dt
from pathlib import Path
from xml.sax.saxutils import escape
OUT=Path(__file__).resolve().parent.parent/"assets/generated"
Q='''query($u:String!){user(login:$u){followers{totalCount}
repositories(first:100,ownerAffiliations:OWNER,privacy:PUBLIC,isFork:false){totalCount nodes{stargazerCount languages(first:10){edges{size node{name}}}}}
contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}'''
def fetch(user,token):
    req=urllib.request.Request("https://api.github.com/graphql",json.dumps({"query":Q,"variables":{"u":user}}).encode(),{"Authorization":f"bearer {token}"})
    d=json.load(urllib.request.urlopen(req,timeout=30))
    if d.get("errors"): raise SystemExit(d["errors"])
    return d["data"]["user"]
def streaks(counts):
    longest=run=0
    for c in counts:
        run=run+1 if c else 0
        longest=max(longest,run)
    # today may still be empty, so it does not break the current streak
    tail=counts[:-1] if counts and counts[-1]==0 else counts
    cur=0
    for c in reversed(tail):
        if not c: break
        cur+=1
    return cur,longest
def card(name,title,body,h):
    (OUT/f"{name}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="860" height="{h}" viewBox="0 0 860 {h}" font-family="ui-monospace,Menlo,Consolas,monospace" role="img" aria-label="{title}"><rect width="860" height="{h}" rx="10" fill="#080808" stroke="#1d2b44"/><text x="24" y="32" fill="#1677FF" font-size="15">{title}</text>{body}</svg>\n')
def tiles(items):
    w=860//len(items)
    return "".join(f'<text x="{w*i+w//2}" y="82" text-anchor="middle" font-size="30" fill="#F5F7FA">{v}</text><text x="{w*i+w//2}" y="108" text-anchor="middle" font-size="12" fill="#8B97A8">{k}</text>' for i,(k,v) in enumerate(items))
def render(u):
    OUT.mkdir(parents=True,exist_ok=True)
    repos=u["repositories"]["nodes"]
    cal=u["contributionsCollection"]["contributionCalendar"]
    days=[d for w in cal["weeks"] for d in w["contributionDays"]]
    counts=[d["contributionCount"] for d in days]
    card("stats","GitHub stats",tiles([("public repos",u["repositories"]["totalCount"]),("stars",sum(r["stargazerCount"] for r in repos)),("followers",u["followers"]["totalCount"]),("contributions, past year",cal["totalContributions"])]),130)
    cur,longest=streaks(counts)
    card("streak","Contribution streak (past year)",tiles([("current, days",cur),("longest, days",longest),("active days",sum(c>0 for c in counts))]),130)
    size={}
    for r in repos:
        for x in r["languages"]["edges"]: size[x["node"]["name"]]=size.get(x["node"]["name"],0)+x["size"]
    total=sum(size.values()) or 1
    top=sorted(size.items(),key=lambda kv:-kv[1])[:6]
    body="".join(f'<text x="24" y="{66+i*26}" fill="#F5F7FA" font-size="13">{escape(k)}</text><rect x="180" y="{55+i*26}" width="{600*v/total:.1f}" height="12" rx="3" fill="{"#1677FF" if i%2==0 else "#FF304F"}"/><text x="836" y="{66+i*26}" text-anchor="end" fill="#8B97A8" font-size="12">{100*v/total:.1f}%</text>' for i,(k,v) in enumerate(top)) or '<text x="24" y="66" fill="#8B97A8">No code in public repositories yet</text>'
    card("languages","Most used languages",body,max(90,60+26*len(top)))
    last=counts[-31:]
    m=max(last+[1])
    pts=" ".join(f"{24+i*812/max(len(last)-1,1):.1f},{170-110*c/m:.1f}" for i,c in enumerate(last))
    card("activity","Activity, last 31 days",f'<polyline points="{pts}" fill="none" stroke="#1677FF" stroke-width="3" stroke-dasharray="2400" stroke-dashoffset="0"><animate attributeName="stroke-dashoffset" from="2400" to="0" dur="3s"/></polyline><text x="836" y="32" text-anchor="end" fill="#8B97A8" font-size="12">peak {max(last+[0])} per day</text><text x="24" y="192" fill="#8B97A8" font-size="11">{days[-len(last)]["date"] if last else ""}</text><text x="836" y="192" text-anchor="end" fill="#8B97A8" font-size="11">{days[-1]["date"] if days else ""}</text>',205)
if __name__=="__main__":
    render(fetch(os.environ["GH_USER"],os.environ["GH_TOKEN"]))
