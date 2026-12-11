"""Original illustrated scenes for SDI (drawn in SVG, no photography, no licensing needed)."""
import os, random
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public", "assets")

DEFS = '''<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1E2A44"/><stop offset=".38" stop-color="#3B4A6B"/><stop offset=".7" stop-color="#9B7A86"/><stop offset=".9" stop-color="#E0A57A"/><stop offset="1" stop-color="#F2C28E"/></linearGradient>
<linearGradient id="wall" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F1ECE4"/><stop offset="1" stop-color="#CFC6BA"/></linearGradient>
<linearGradient id="wallS" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BDB3A6"/><stop offset="1" stop-color="#A39888"/></linearGradient>
<linearGradient id="glow" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE2B0"/><stop offset=".6" stop-color="#F2B566"/><stop offset="1" stop-color="#D98E3A"/></linearGradient>
<linearGradient id="glass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2C3446"/><stop offset="1" stop-color="#1A1F2B"/></linearGradient>
<linearGradient id="wood" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7A4A26"/><stop offset=".5" stop-color="#B9773E"/><stop offset="1" stop-color="#7A4A26"/></linearGradient>
<linearGradient id="slab" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A2B30"/><stop offset="1" stop-color="#46474D"/></linearGradient>
<radialGradient id="spot" cx=".5" cy="0" r="1"><stop offset="0" stop-color="#FFE7BF" stop-opacity=".9"/><stop offset="1" stop-color="#FFE7BF" stop-opacity="0"/></radialGradient>
<radialGradient id="sun" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#FFF1D2"/><stop offset=".35" stop-color="#F6C27E" stop-opacity=".9"/><stop offset="1" stop-color="#F6C27E" stop-opacity="0"/></radialGradient>
<linearGradient id="sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5E6C88"/><stop offset="1" stop-color="#22304A"/></linearGradient>
<linearGradient id="ground" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2B2622"/><stop offset="1" stop-color="#16130F"/></linearGradient>
</defs>'''

def palm(x, y, s=1, c="#14161C"):
    fr = "".join(f'<path d="M0 0 C {dx*0.4} {dy*0.3-20}, {dx*0.8} {dy*0.6-10}, {dx} {dy}" stroke="{c}" stroke-width="{7*s}" fill="none" stroke-linecap="round"/>' for dx, dy in
                 [(-95, 25), (-80, 55), (-50, 75), (90, 30), (80, 60), (45, 80), (-30, -40), (35, -35), (0, -55)])
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 C -8 120, 6 240, -4 360" stroke="{c}" stroke-width="10" fill="none"/>{fr}</g>'

def stars(n, w, h, seed=3):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.uniform(0,w):.0f}" cy="{r.uniform(0,h):.0f}" r="{r.uniform(.6,1.4):.1f}" fill="#fff" opacity="{r.uniform(.25,.7):.2f}"/>' for _ in range(n))

def windows_row(x0, y0, n, w, h, gap, lit):
    out = ""
    for i in range(n):
        x = x0 + i * (w + gap)
        fill = "url(#glow)" if lit[i % len(lit)] else "url(#glass)"
        out += f'<rect x="{x}" y="{y0}" width="{w}" height="{h}" fill="{fill}"/>'
        out += f'<path d="M{x+w/2} {y0}V{y0+h}" stroke="#3A2A18" stroke-width="1.2" opacity=".5"/>'
    return out

def plant(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="22" ry="12" fill="#2F4A2E"/><ellipse cx="-12" cy="-8" rx="12" ry="10" fill="#3F6A3A"/><ellipse cx="10" cy="-10" rx="13" ry="11" fill="#4E7E44"/><ellipse cx="0" cy="-18" rx="9" ry="9" fill="#5E9150"/></g>'

def hero():
    W, H = 960, 560
    g = [f'<rect width="{W}" height="{H}" fill="url(#sky)"/>', stars(40, W, 200),
         '<circle cx="150" cy="430" r="160" fill="url(#sun)" opacity=".55"/>',
         # distant city silhouette
         '<path d="M0 470 V430 h40 v-20 h30 v30 h25 v-45 h35 v35 h30 v-25 h45 v40 h20 v-60 h30 v60 h40 v-30 h30 V470Z" fill="#4A4658" opacity=".55"/>',
         f'<rect y="470" width="{W}" height="{H-470}" fill="url(#ground)"/>']
    # main building
    bx, by, bw = 300, 150, 470
    floors = [(150, 245), (245, 340), (340, 435), (435, 530)]
    g.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{530-by}" fill="url(#wallS)"/>')
    # left white frame volume
    g.append(f'<rect x="{bx}" y="{by+10}" width="230" height="{520-by}" fill="url(#wall)"/>')
    for (t, b) in floors:
        g.append(f'<rect x="{bx+28}" y="{t+22}" width="120" height="{b-t-34}" fill="#2A2420"/>')
        g.append(f'<rect x="{bx+36}" y="{t+30}" width="104" height="{b-t-50}" fill="url(#glow)" opacity=".92"/>')
        g.append(f'<path d="M{bx+88} {t+30}V{b-20}" stroke="#5A3C1E" stroke-width="2"/>')
        g.append(f'<rect x="{bx+24}" y="{b-26}" width="128" height="5" fill="#E9E4DC"/>')
    # wood slats
    g.append(f'<rect x="{bx+168}" y="{by+30}" width="44" height="{500-by}" fill="url(#wood)"/>')
    g.append("".join(f'<path d="M{bx+170+i*6} {by+30}V530" stroke="#5A3418" stroke-width="1.4"/>' for i in range(8)))
    # right recessed glazed volume with balconies
    rx = bx + 230
    for (t, b) in floors[1:]:
        g.append(f'<rect x="{rx}" y="{t}" width="{bw-230}" height="{b-t}" fill="#3A3A40"/>')
        g.append(windows_row(rx + 18, t + 16, 4, 48, b - t - 30, 8, [1, 1, 0, 1] if t != 340 else [1, 0, 1, 1]))
        g.append(f'<rect x="{rx-10}" y="{b-6}" width="{bw-220}" height="10" fill="#E9E4DC"/>')
        g.append(f'<rect x="{rx}" y="{b-40}" width="{bw-230}" height="34" fill="#BFD3E6" opacity=".18"/>')
        g.append(f'<path d="M{rx} {b-40}H{bx+bw}" stroke="#E8EEF4" stroke-width="1.2" opacity=".6"/>')
        g.append(plant(rx + 40, b - 8, .8) + plant(bx + bw - 30, b - 8, .7))
    # top level set back with big overhang slab
    t = floors[0][0]
    g.append(f'<rect x="{rx}" y="{t}" width="{bw-230}" height="95" fill="#3A3A40"/>')
    g.append(windows_row(rx + 18, t + 18, 4, 48, 62, 8, [1, 1, 1, 0]))
    g.append(f'<rect x="{bx-40}" y="{by-26}" width="{bw+90}" height="26" fill="url(#slab)"/>')
    g.append(f'<rect x="{bx-40}" y="{by}" width="{bw+90}" height="6" fill="#C9A06A" opacity=".6"/>')
    for sx in range(bx, bx + bw + 40, 70):
        g.append(f'<circle cx="{sx}" cy="{by+4}" r="3" fill="#FFF3D6"/><path d="M{sx-34} {by+70} L{sx} {by+6} L{sx+34} {by+70}Z" fill="url(#spot)" opacity=".35"/>')
    # ground floor entrance lights & planters
    g.append(f'<rect x="{bx}" y="520" width="{bw}" height="12" fill="#D8D0C4"/>')
    g.append(plant(bx + 20, 524, 1.1) + plant(bx + 250, 524, 1) + plant(bx + bw - 10, 524, 1.2))
    g.append(palm(870, 200, 1.05) + palm(250, 260, .8, "#1B1D24"))
    g.append(f'<rect y="532" width="{W}" height="{H-532}" fill="#121014"/>')
    return W, H, "".join(g)

def yoff():
    W, H = 420, 560
    g = ['<rect width="420" height="560" fill="url(#sky)"/>', stars(18, 420, 160, 9),
         '<rect x="0" y="210" width="90" height="350" fill="#3C4152"/><rect x="330" y="250" width="90" height="310" fill="#3C4152"/>',
         '<g fill="#5B5F70" opacity=".8"><rect x="14" y="240" width="22" height="26"/><rect x="50" y="240" width="22" height="26"/><rect x="348" y="280" width="22" height="26"/><rect x="384" y="280" width="22" height="26"/></g>']
    x, w = 100, 230
    lv = [(120, 225), (225, 330), (330, 435), (435, 540)]
    g.append(f'<rect x="{x}" y="120" width="{w}" height="420" fill="url(#wall)"/>')
    for i, (t, b) in enumerate(lv):
        g.append(f'<rect x="{x+20}" y="{t+18}" width="{w-90}" height="{b-t-36}" fill="#2A2420"/>')
        g.append(f'<rect x="{x+26}" y="{t+24}" width="{w-102}" height="{b-t-48}" fill="url(#glow)" opacity="{.95 if i!=2 else .7}"/>')
        g.append(f'<rect x="{x+12}" y="{b-22}" width="{w-74}" height="6" fill="#F4F0EA"/><path d="M{x+16} {b-22}V{b-48}H{x+w-66}V{b-22}" stroke="#E8EEF4" stroke-width="1" opacity=".5" fill="none"/>')
        g.append(f'<rect x="{x+w-56}" y="{t+14}" width="36" height="{b-t-28}" fill="url(#wood)"/>')
    g.append(f'<rect x="{x-16}" y="104" width="{w+32}" height="18" fill="url(#slab)"/>')
    g.append(plant(x + 60, 216, .7) + plant(x + 60, 321, .7) + plant(x + 30, 540, 1))
    g.append(palm(375, 190, .7) + '<rect y="540" width="420" height="20" fill="#121014"/>')
    return W, H, "".join(g)

def liberte():
    W, H = 640, 400
    g = ['<rect width="640" height="400" fill="url(#sky)"/>', stars(20, 640, 120, 5)]
    x, w = 150, 340
    g.append(f'<rect x="{x}" y="70" width="{w}" height="310" fill="url(#wall)"/>')
    for k in range(6):
        t = 80 + k * 50
        for j in range(4):
            xx = x + 18 + j * 80
            lit = (j + k) % 3 != 0
            g.append(f'<rect x="{xx}" y="{t}" width="64" height="36" fill="{"url(#glow)" if lit else "url(#glass)"}"/>')
            g.append(f'<rect x="{xx-4}" y="{t+36}" width="72" height="5" fill="#F4F0EA"/>')
    g.append(f'<rect x="{x-14}" y="58" width="{w+28}" height="14" fill="url(#slab)"/>')
    g.append(f'<rect x="{x+150}" y="70" width="10" height="310" fill="url(#wood)"/>')
    g.append(palm(560, 170, .55) + palm(90, 200, .5) + '<rect y="380" width="640" height="20" fill="#121014"/>')
    return W, H, "".join(g)

def futurs():
    W, H = 640, 400
    g = ['<rect width="640" height="400" fill="url(#sky)"/>', '<circle cx="470" cy="250" r="120" fill="url(#sun)"/>',
         '<rect y="250" width="640" height="150" fill="url(#sea)"/>',
         '<path d="M0 250 H640" stroke="#F6C27E" stroke-width="1" opacity=".6"/>',
         '<g fill="#F6C27E" opacity=".35"><rect x="420" y="262" width="100" height="2"/><rect x="440" y="276" width="60" height="2"/><rect x="455" y="292" width="30" height="2"/></g>',
         # coastline + city
         '<path d="M0 300 C 120 280, 200 300, 290 262 L290 250 L0 250Z" fill="#2A2C38"/>',
         '<g fill="#232532">' + "".join(f'<rect x="{x}" y="{250-h}" width="{w}" height="{h}"/>' for x, w, h in
            [(0,40,60),(44,30,90),(78,36,50),(118,26,120),(148,40,70),(192,30,100),(226,44,55),(274,20,40)]) + '</g>',
         '<g fill="#F2B566" opacity=".8">' + "".join(f'<rect x="{x}" y="{y}" width="4" height="5"/>' for x, y in
            [(10,210),(20,225),(52,180),(60,200),(88,215),(124,150),(132,175),(158,200),(170,190),(198,170),(206,195),(236,210),(250,220)]) + '</g>',
         '<path d="M330 250 C 340 236, 372 232, 384 250Z" fill="#2A2C38"/><rect x="354" y="214" width="6" height="22" fill="#D8D0C4"/><circle cx="357" cy="212" r="4" fill="#FFE7BF"/>']
    return W, H, "".join(g)

for name, fn in [("scene-hero", hero), ("scene-yoff", yoff), ("scene-liberte", liberte), ("scene-futurs", futurs)]:
    W, H, body = fn()
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">{DEFS}{body}</svg>'
    open(os.path.join(OUT, name + ".svg"), "w").write(svg)
print("scenes ok")
