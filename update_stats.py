"""Builds assets/languages.svg and assets/contrib.svg from GitHub data incl. private repos.
Needs env GH_TOKEN (classic PAT with repo scope). Run: python3 update_stats.py"""
import os,json,urllib.request,datetime
USER="itrashel1"
TOK=os.environ["GH_TOKEN"]
# Markup/style/data noise and non-code excluded so real programming languages show
EXCLUDE={"HTML","CSS","SCSS","Less","Jupyter Notebook","Dockerfile","Shell","Makefile","Batchfile","Blade","Twig","Smarty","Hack"}
def req(url,data=None):
    r=urllib.request.Request(url,data=data,headers={"Authorization":"Bearer "+TOK,"Accept":"application/vnd.github+json"})
    return json.load(urllib.request.urlopen(r))
def gql(q):
    return req("https://api.github.com/graphql",json.dumps({"query":q}).encode())["data"]
repos=[];p=1
while True:
    b=req(f"https://api.github.com/user/repos?per_page=100&page={p}&affiliation=owner")
    if not b:break
    repos+=b;p+=1
langs={}
for r in repos:
    if r["fork"]:continue
    for k,v in req(r["languages_url"]).items():
        langs[k]=langs.get(k,0)+v
tot=sum(v for k,v in langs.items() if k not in EXCLUDE)
rows=sorted(((k,v) for k,v in langs.items() if k not in EXCLUDE and v*100>=0.01*sum(x for j,x in langs.items() if j not in EXCLUDE)),key=lambda x:-x[1])[:6]
rows=[x for x in rows if x[1]*100/tot>=0.5]
print("repos",len(repos),"private",sum(r["private"] for r in repos))
print([(k,round(v*100/tot,1)) for k,v in rows])
# contributions
yrs=gql('{user(login:"%s"){contributionsCollection{contributionYears}}}'%USER)["user"]["contributionsCollection"]["contributionYears"]
total=0;last=0
now=datetime.datetime.now()
for y in yrs:
    c=gql('{user(login:"%s"){contributionsCollection(from:"%d-01-01T00:00:00Z",to:"%d-12-31T23:59:59Z"){contributionCalendar{totalContributions}}}}'%(USER,y,y))
    total+=c["user"]["contributionsCollection"]["contributionCalendar"]["totalContributions"]
ly=gql('{user(login:"%s"){contributionsCollection{contributionCalendar{totalContributions}}}}'%USER)["user"]["contributionsCollection"]["contributionCalendar"]["totalContributions"]
print("total",total,"lastyear",ly)
COL={"JavaScript":"#f7df1e","TypeScript":"#3b82f6","Python":"#5ef2ff","PHP":"#b693ff","Vue":"#42b883","Go":"#5ef2ff","Java":"#ff8a5c","C++":"#ff5fa8","Ruby":"#ff3b5c"}
def col(k,i):return COL.get(k,["#5ef2ff","#b693ff","#ff5fa8","#ffd98a","#6cc24a","#ff8a5c"][i%6])
F="font-family:'Segoe UI',Helvetica,Arial,sans-serif"
# languages card
W=420;o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="150" viewBox="0 0 {W} 150"><rect width="{W}" height="150" rx="10" fill="#0b0620" stroke="#2a1f55"/>',f'<text x="24" y="36" style="{F};font-weight:700;font-size:18px" fill="#5ef2ff">Top Languages</text>',f'<text x="{W-24}" y="36" text-anchor="end" style="{F};font-size:11px" fill="#8f84b8">public + private repos</text>']
x=24;bw=W-48
for i,(k,v) in enumerate(rows):
    w=bw*v/tot
    o.append(f'<rect x="{x:.1f}" y="52" width="{max(w-2,2):.1f}" height="10" rx="3" fill="{col(k,i)}"/>');x+=w
for i,(k,v) in enumerate(rows):
    cx=24+(i%2)*190;cy=92+(i//2)*30
    o.append(f'<circle cx="{cx+5}" cy="{cy-4}" r="5" fill="{col(k,i)}"/><text x="{cx+18}" y="{cy}" style="{F};font-size:13px" fill="#d9ccff">{k} <tspan fill="#8f84b8">{v*100/tot:.1f}%</tspan></text>')
o.append('</svg>')
open("assets/languages.svg","w").write("".join(o))
# contributions hero
def fmt(n):return f"{n:,}"
h=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="170" viewBox="0 0 1000 170"><defs>
<linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5ef2ff"/><stop offset=".5" stop-color="#b693ff"/><stop offset="1" stop-color="#ff5fa8"/></linearGradient>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b0620"/><stop offset="1" stop-color="#1b0b3d"/></linearGradient>
<filter id="gl"><feGaussianBlur stdDeviation="9"/></filter>
<style>.n{{font:900 84px 'Segoe UI',Helvetica,Arial,sans-serif}}.l{{font:600 15px 'Segoe UI',Helvetica,Arial,sans-serif;letter-spacing:3px;fill:#d9ccff}}.s{{font:500 14px 'Segoe UI',Helvetica,Arial,sans-serif;fill:#8f84b8}}
.pulse{{animation:p 3s ease-in-out infinite}}@keyframes p{{0%,100%{{opacity:.35}}50%{{opacity:.8}}}}.bd{{stroke-dasharray:2600;animation:d 6s linear infinite}}@keyframes d{{from{{stroke-dashoffset:2600}}to{{stroke-dashoffset:0}}}}</style></defs>
<rect width="1000" height="170" rx="16" fill="url(#bg)"/>
<text class="n pulse" x="500" y="112" text-anchor="middle" fill="url(#g)" filter="url(#gl)">{fmt(total)}</text>
<text class="n" x="500" y="112" text-anchor="middle" fill="url(#g)">{fmt(total)}</text>
<text class="l" x="500" y="38" text-anchor="middle">TOTAL CONTRIBUTIONS</text>
<text class="s" x="500" y="146" text-anchor="middle">{fmt(ly)} in the last year  |  public + private  |  since 2019</text>
<rect x="2" y="2" width="996" height="166" rx="15" fill="none" stroke="url(#g)" stroke-width="2" class="bd" opacity=".9"/></svg>'''
open("assets/contrib.svg","w").write(h)
# stats card (public + private, self-hosted, no external service)
cc=gql('{user(login:"%s"){createdAt contributionsCollection{totalCommitContributions totalPullRequestContributions restrictedContributionsCount}}}'%USER)["user"]
st=[("Repositories",len(repos)),("Commits (last year)",cc["contributionsCollection"]["totalCommitContributions"]+cc["contributionsCollection"]["restrictedContributionsCount"]),("Team members","15+"),("Years building",datetime.datetime.now().year-int(cc["createdAt"][:4]))]
o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="420" height="150" viewBox="0 0 420 150"><rect width="420" height="150" rx="10" fill="#0b0620" stroke="#2a1f55"/><text x="24" y="36" style="{F};font-weight:700;font-size:18px" fill="#5ef2ff">Activity</text><text x="396" y="36" text-anchor="end" style="{F};font-size:11px" fill="#8f84b8">public + private</text>']
for i,(k,v) in enumerate(st):
    cx=24+(i%2)*190;cy=78+(i//2)*40
    o.append(f'<text x="{cx}" y="{cy}" style="{F};font-weight:800;font-size:24px" fill="#fff">{v if isinstance(v,str) else format(v,",")}</text><text x="{cx}" y="{cy+16}" style="{F};font-size:12px" fill="#b693ff">{k}</text>')
o.append('</svg>')
open("assets/stats.svg","w").write("".join(o))
print(st)
