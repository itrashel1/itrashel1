import random
random.seed(7)
W,H=1000,340
o=[]
a=o.append
a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">')
a('''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05030f"/><stop offset=".55" stop-color="#1b0b3d"/><stop offset="1" stop-color="#7a1f6b"/></linearGradient>
<linearGradient id="name" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5ef2ff"/><stop offset=".5" stop-color="#b693ff"/><stop offset="1" stop-color="#ff5fa8"/></linearGradient>
<radialGradient id="moon"><stop offset="0" stop-color="#fff6d6"/><stop offset="1" stop-color="#ffd98a"/></radialGradient>
<radialGradient id="glow"><stop offset="0" stop-color="#ffd98a" stop-opacity=".45"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05030f" stop-opacity="0"/><stop offset="1" stop-color="#05030f" stop-opacity=".9"/></linearGradient>
<filter id="blur"><feGaussianBlur stdDeviation="6"/></filter>
<style>
.t{animation:tw 3s ease-in-out infinite}
@keyframes tw{0%,100%{opacity:.15}50%{opacity:1}}
.w{animation:fl 5s steps(1) infinite}
@keyframes fl{0%{opacity:1}30%{opacity:.25}60%{opacity:1}80%{opacity:.5}}
.b{animation:bl 1.6s ease-in-out infinite}
@keyframes bl{0%,100%{opacity:.2}50%{opacity:1}}
.car{animation:drive 9s linear infinite}
@keyframes drive{from{transform:translateX(-40px)}to{transform:translateX(1040px)}}
.car2{animation:drive2 14s linear infinite}
@keyframes drive2{from{transform:translateX(1040px)}to{transform:translateX(-40px)}}
.name{font:800 64px 'Segoe UI',Helvetica,Arial,sans-serif;letter-spacing:2px}
.sub{font:500 20px 'Segoe UI',Helvetica,Arial,sans-serif;fill:#d9ccff;letter-spacing:1px}
.pill{font:600 14px 'Segoe UI',Helvetica,Arial,sans-serif;fill:#5ef2ff;letter-spacing:.5px}
.float{animation:fy 6s ease-in-out infinite}
@keyframes fy{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}
</style></defs>''')
a(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
for i in range(90):
    x=random.randint(0,W);y=random.randint(0,170);r=random.choice([.6,.8,1.1,1.4])
    a(f'<circle class="t" cx="{x}" cy="{y}" r="{r}" fill="#fff" style="animation-delay:{random.uniform(0,3):.2f}s"/>')
a('<circle cx="860" cy="85" r="90" fill="url(#glow)"/><circle cx="860" cy="85" r="34" fill="#ffe9a8"/>')
a('<circle cx="848" cy="76" r="6" fill="#f0cf8a" opacity=".6"/><circle cx="872" cy="98" r="4" fill="#f0cf8a" opacity=".6"/>')
def skyline(base,hmin,hmax,col,win,dens,anim):
    x=-10
    while x<W+10:
        bw=random.randint(28,62);bh=random.randint(hmin,hmax)
        a(f'<rect x="{x}" y="{base-bh}" width="{bw}" height="{bh}" fill="{col}"/>')
        if win:
            for wy in range(base-bh+8,base-6,11):
                for wx in range(x+5,x+bw-6,9):
                    if random.random()<dens:
                        c=random.choice(["#5ef2ff","#ffd98a","#ff5fa8","#b693ff"])
                        cl=' class="w"' if anim and random.random()<.35 else ''
                        d=f' style="animation-delay:{random.uniform(0,5):.1f}s"' if cl else ''
                        a(f'<rect{cl}{d} x="{wx}" y="{wy}" width="4" height="5" fill="{c}"/>')
        if bh>hmax*.8 and random.random()<.6:
            ax=x+bw//2
            a(f'<rect x="{ax}" y="{base-bh-18}" width="1.5" height="18" fill="{col}"/>')
            a(f'<circle class="b" cx="{ax+.7}" cy="{base-bh-19}" r="2" fill="#ff3b5c" style="animation-delay:{random.uniform(0,1.6):.1f}s"/>')
        x+=bw+random.randint(0,6)
skyline(292,30,80,"#120a2b",False,0,False)
skyline(310,40,115,"#0a0618",True,.28,True)
a(f'<rect y="200" width="{W}" height="140" fill="url(#fade)"/>')
a(f'<rect y="318" width="{W}" height="22" fill="#05030f"/><rect y="318" width="{W}" height="2" fill="#5ef2ff" opacity=".5"/>')
a('<g class="car"><rect x="0" y="326" width="22" height="4" rx="2" fill="#fff"/><rect x="-26" y="327" width="26" height="2" fill="#ff5fa8" opacity=".7"/></g>')
a('<g class="car2"><rect x="0" y="332" width="20" height="4" rx="2" fill="#ffd98a"/><rect x="20" y="333" width="24" height="2" fill="#ff3b5c" opacity=".7"/></g>')
a('<g class="float"><text x="60" y="150" class="name" fill="url(#name)">Rashel Sheikh</text></g>')
a('<text x="64" y="188" class="sub">E-commerce builder  /  Full-stack developer  /  Automation</text>')
a('<rect x="62" y="206" width="480" height="30" rx="15" fill="#ffffff" fill-opacity=".07" stroke="#5ef2ff" stroke-opacity=".45"/>')
a('<text x="82" y="226" class="pill">700+ projects  |  200+ websites  |  150+ stores</text>')
a('</svg>')
open('assets/header.svg','w').write('\n'.join(o))
