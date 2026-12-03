#!/usr/bin/env python3
"""Shaadi LP v0.4: Indian miniature (Pichwai garden) style. Writes landing-pages/lp-shaadi/index.html.
Placeholder art is hand-built SVG (seeded random), to be swapped for illustrated layers later."""
import math, random, re, base64, os
random.seed(11)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'landing-pages/lp-shaadi/index.html')
PREV = os.path.join(ROOT, 'preview/LATEST-lp-shaadi-preview.html')
G = ['#2F5A36', '#3E6B3A', '#4F7E45', '#6A9A50', '#86B05E']
def rf(a, b, n=1): return round(random.uniform(a, b), n)

def L(x, y, a, s, fill):  # leaf via <use>
    return f'<use href="#lf" transform="translate({x:.0f} {y:.0f}) rotate({a:.0f}) scale({s:.2f})" fill="{fill}"/>'
def jasmine(x, y): return f'<use href="#js" x="{x:.0f}" y="{y:.0f}"/>'
def marigold(x, y, s=1): return f'<use href="#mg" transform="translate({x:.0f} {y:.0f}) scale({s:.2f})"/>'
def rose(x, y, s=1): return f'<use href="#rs" transform="translate({x:.0f} {y:.0f}) scale({s:.2f})"/>'
def leafbed(w, y0, y1, n):
    return ''.join(L(rf(0, w), rf(y0, y1), rf(-165, -15), rf(1, 1.8), random.choice(G)) for _ in range(n))

DEFS = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<path id="lf" d="M0 0C6-5 16-5 22 0C16 5 6 5 0 0Z"/>
<g id="js">''' + ''.join(f'<ellipse rx="2.2" ry="4.2" cy="-4" transform="rotate({k*72})" fill="#FFFDF5"/>' for k in range(5)) + '''<circle r="1.6" fill="#E8B84A"/></g>
<g id="mg"><circle r="5" fill="#E98A15"/><circle r="3.6" fill="#F5A623"/><circle r="2" fill="#FBC546"/></g>
<g id="rs"><circle r="6" fill="#E7A3B5"/><circle r="4" fill="#D9809A"/><path d="M-2.4 0a2.4 2.4 0 1 1 4.8 0" stroke="#B85A78" stroke-width=".7" fill="none"/></g>
<g id="diya"><path d="M-14 0C-12 8 12 8 14 0Z" fill="#B5562B"/><path d="M-14 0H14" stroke="#7E3517" stroke-width="1.5"/><path d="M-6 3h12" stroke="#E7A46A" stroke-width="1"/>
<path class="fl" d="M0-14C-4-8-4-3 0 0C4-3 4-8 0-14Z" fill="#FFB52E"/><path class="fl" d="M0-9C-2-6-2-3 0-1C2-3 2-6 0-9Z" fill="#FFF2B0"/></g>
<pattern id="jl" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="#EFE7D3"/><path d="M0 6L6 0L12 6L6 12Z" fill="none" stroke="#CDBF9F"/><circle cx="6" cy="6" r="1.3" fill="#CDBF9F"/></pattern>
<radialGradient id="eye"><stop offset=".3" stop-color="#1B3F8F"/><stop offset=".55" stop-color="#2F8C7A"/><stop offset=".8" stop-color="#E2B74A"/><stop offset="1" stop-color="#2E7D6A" stop-opacity="0"/></radialGradient>
<filter id="wc"><feGaussianBlur stdDeviation="2.2"/></filter>
<linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1D2C4F"/><stop offset=".6" stop-color="#4A3A66"/><stop offset="1" stop-color="#B0607A"/></linearGradient>
<linearGradient id="brass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E9C26A"/><stop offset="1" stop-color="#A87A2A"/></linearGradient>
</defs></svg>'''

HP = '<pattern id="hp" width="30" height="41" patternUnits="userSpaceOnUse">' + ''.join(L(x, 40, a, 1.5, c) for x, a, c in [(-2,-118,G[1]),(1,-62,G[2]),(4,-92,G[3]),(8,-118,G[0]),(11,-62,G[2]),(14,-92,G[1]),(18,-118,G[1]),(21,-62,G[3]),(24,-92,G[2]),(28,-118,G[0])]) + '</pattern>'
DEFS = DEFS.replace('</defs></svg>', HP + '</defs></svg>')

def corner(flip):
    g = []
    for _ in range(40):
        x = rf(-10, 150); y = rf(-10, 110) * (1 - x / 230)
        g.append(L(x, y, rf(-60, 150), rf(1.4, 2.6), random.choice(G)))
    for _ in range(7): g.append(jasmine(rf(20, 120), rf(10, 65)))
    t = ' transform="translate(200 0) scale(-1 1)"' if flip else ''
    return f'<span class="corner {"r" if flip else "l"}"><span class="cg"><img src="img/art/corner.webp" alt="" decoding="async"></span></span>'

def garland(x, y0, y1, white=True):
    s = f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{y1}" stroke="#7A5A2E" stroke-width=".6"/>'
    y = y0 + 4; i = 0
    while y < y1:
        if white:
            s += f'<ellipse cx="{x}" cy="{y}" rx="2.6" ry="3.4" fill="#FFFDF3" stroke="#E6DCC2" stroke-width=".4"/>'
            if i % 3 == 2: s += f'<circle cx="{x}" cy="{y+3.8}" r="1.6" fill="#C0283C"/>'
            y += 6.5
        else:
            s += marigold(x, y, .9 if i % 2 else .8); y += 8.5
        i += 1
    s += f'<circle cx="{x}" cy="{y1+2}" r="2.4" fill="#C0283C"/>'
    return f'<g class="sw" style="animation-delay:-{rf(0,3)}s">{s}</g>'

def toran(w=400, h=70, dense=False, cls=''):
    s = f'<path d="M0 8Q{w/2} 26 {w} 8" stroke="#7A5A2E" stroke-width="1.2" fill="none"/>'
    for i in range(int(w / 14)):
        x = 7 + i * 14; y = 8 + 18 * (1 - ((x - w / 2) / (w / 2)) ** 2)
        s += L(x - 4, y, 90 + rf(-15, 15), 1.2, '#4F7E45')
    step = 22 if dense else 34
    for i in range(int(w / step)):
        x = step / 2 + i * step; y = 8 + 18 * (1 - ((x - w / 2) / (w / 2)) ** 2)
        s += garland(x, y, y + rf(22, h - 16), white=False)
    return f'<svg class="art top toran {cls}" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMin slice" aria-hidden="true">{s}</svg>'

def shrub(cx, cy):
    s = ''
    for _ in range(9):
        a = rf(-1.2, 1.2, 2); Ln = rf(28, 58); x2 = cx + Ln * math.sin(a); y2 = cy - Ln * math.cos(a)
        s += f'<path d="M{cx} {cy}Q{cx+Ln*.3*math.sin(a):.0f} {cy-Ln*.6:.0f} {x2:.0f} {y2:.0f}" stroke="#4B5D3A" stroke-width=".8" fill="none"/>'
        for k in range(8):
            t = .45 + k * .07
            s += f'<circle cx="{cx+(x2-cx)*t+rf(-4,4):.0f}" cy="{cy+(y2-cy)*t+rf(-3,3):.0f}" r="{rf(1.4,2.4)}" fill="{random.choice(["#7A1F3D","#8E2A4A","#5E1830","#A8496A"])}"/>'
    return s

def canopy(cx, cy, R, n):
    out = ''
    for _ in range(n):
        a = rf(0, 6.28, 2); r = R * math.sqrt(random.random())
        out += L(cx + r * math.cos(a), cy + r * math.sin(a) * .8, rf(0, 360), rf(.9, 1.4), random.choice(['#2E4F33', '#3C6340', '#4B7650', '#5D8A5C']))
    return out

PEACOCK = '''<g class="peacock"><path d="M272 210C238 218 204 236 160 258C200 262 246 246 278 222Z" fill="#2E7D6A"/>
<path d="M270 214C242 222 212 238 176 254" stroke="#5FA88E" fill="none"/>''' + ''.join(f'<circle cx="{170+i*16}" cy="{255-i*7.6:.0f}" r="5.2" fill="url(#eye)"/>' for i in range(6)) + '''
<path d="M282 232L280 244M292 233L294 244" stroke="#8A6A3A" stroke-width="1.4"/><ellipse cx="290" cy="216" rx="20" ry="12" fill="#1E4FA3"/>
<path d="M276 212C284 204 298 204 304 214C296 222 284 222 276 212Z" fill="#C99A4A"/><path d="M280 212l20 1M282 216h18" stroke="#9A6E2E" stroke-width=".6"/>
<path d="M298 210C302 196 306 184 310 176L317 178C315 190 311 202 307 214Z" fill="#1E4FA3"/><circle cx="313" cy="173" r="5.5" fill="#1E4FA3"/>
<path d="M318 172l5 2-5 1.5z" fill="#3A3A3A"/><circle cx="314.5" cy="171.5" r="1" fill="#fff"/><path d="M311 168l-3-8M313 167.5v-9M315 168l3-8" stroke="#1E4FA3" stroke-width=".7"/>
<circle cx="308" cy="160" r="1.3" fill="#1E4FA3"/><circle cx="313" cy="158.5" r="1.3" fill="#1E4FA3"/><circle cx="318" cy="160" r="1.3" fill="#1E4FA3"/></g>'''

GARDEN = f'''<svg class="art bot garden" viewBox="0 0 400 300" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
<g class="dz" style="--d:-.6"><g filter="url(#wc)"><path d="M-10 230C40 175 90 150 140 185C185 120 250 115 300 168C340 145 380 150 410 175L410 262L-10 262Z" fill="#CFE0D6" opacity=".85"/>
<path d="M-10 245C50 205 110 196 170 220C230 178 300 185 410 215L410 262L-10 262Z" fill="#AFCDBC" opacity=".8"/></g>
<ellipse class="mist" cx="200" cy="212" rx="150" ry="16" fill="#fff" opacity=".55" filter="url(#wc)"/>
</g><g class="dz" style="--d:.2"><rect x="-10" y="232" width="420" height="38" fill="url(#jl)"/><rect x="-10" y="228" width="420" height="5" fill="#E3D8BE"/>
<path d="M60 300C62 260 58 230 66 200M66 230C74 220 80 214 86 200" stroke="#6B4A2B" stroke-width="5" fill="none" stroke-linecap="round"/>
<g>{canopy(70, 168, 58, 120)}</g>{''.join(garland(x, 140, y) for x, y in [(44, 214), (64, 226), (84, 220), (104, 206)])}
<g transform="translate(84 112)"><path d="M0 0C-4 10-6 24-14 40L-8 40C-2 28 4 14 6 2Z" fill="#B04C8C"/><ellipse cx="2" cy="2" rx="6" ry="9" fill="#C9659F"/><circle cx="4" cy="-6" r="4.6" fill="#E08A4A"/><path d="M8-7l4 2-4 2z" fill="#3A2A1A"/></g>
<g>{shrub(345, 272)}</g>{PEACOCK}</g>
<g class="dz" style="--d:1">{leafbed(400, 276, 298, 30)}{rose(118,286)}{rose(134,290,.8)}{rose(222,288,.9)}{rose(250,292)}</g></svg>'''

def hedge(w, yb, roses=True):
    """Neat clipped hedge: a repeating leaf pattern (#hp in DEFS) along the ground line, roses at a steady rhythm."""
    s = f'<g transform="translate(0 {yb-40})"><rect width="{w}" height="41" fill="url(#hp)"/></g>'
    if roses: s += ''.join(rose(x, yb - 15, .85) for x in range(30, w, 62))
    return s

def base(h=80, roses=True, extra=''):
    return (f'<svg class="art bot base" viewBox="0 0 400 {h}" preserveAspectRatio="xMidYMax slice" aria-hidden="true">'
            f'<rect y="{h-50}" width="400" height="50" fill="url(#jl)"/><rect y="{h-54}" width="400" height="5" fill="#E3D8BE"/>{extra}'
            f'{hedge(400, h-2, roses)}</svg>')

KALASH = '''<svg class="kalash" viewBox="0 0 80 84" aria-hidden="true"><g fill="none" stroke="#B8892E" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
<path d="M40 18C26 10 18 14 12 22C22 20 30 22 38 26"/><path d="M40 18C54 10 62 14 68 22C58 20 50 22 42 26"/><path d="M40 16C34 6 36 0 40-2C44 0 46 6 40 16"/>
<circle cx="40" cy="27" r="8"/><path d="M28 36H52M30 36V40M50 36V40M27 40H53"/><path d="M28 40C16 52 18 72 40 78C62 72 64 52 52 40"/><path d="M24 54C34 58 46 58 56 54"/>
<circle cx="40" cy="64" r="3"/><circle cx="32" cy="63" r="1.2"/><circle cx="48" cy="63" r="1.2"/></g></svg>'''
BIRD = '''<span class="bird" aria-hidden="true"><svg viewBox="0 0 40 24"><path d="M6 14C12 8 24 8 30 11C33 9 36 9 38 11L34 12.5C32 16 24 19 14 17L2 19Z" fill="#C2185B"/>
<circle cx="34" cy="10.6" r=".8" fill="#fff"/><path class="wing" d="M18 12C16 2 22-2 28 0C24 4 22 8 22 13Z" fill="#E0406E"/></svg></span>'''

def lantern_svg(lit=False, col='#F2B640'):
    body = col if lit else '#E9DCC0'
    return (f'<svg viewBox="0 0 56 92" aria-hidden="true"><path d="M20 6H36L40 14H16Z" fill="#9A6E2E"/><circle cx="28" cy="4" r="3" fill="none" stroke="#9A6E2E" stroke-width="1.5"/>'
            f'<path class="body" d="M14 14H42L50 42L42 70H14L6 42Z" fill="{body}"/><path d="M28 14V70M14 14L6 42L14 70M42 14L50 42L42 70M6 42H50" stroke="#7A5420" stroke-width="1.2" fill="none"/>'
            f'<path class="flame" d="M28 32C24 38 24 46 28 50C32 46 32 38 28 32Z" fill="{"#FFF3C4" if lit else "#C9B48A"}"/><path d="M18 70H38L32 78H24Z" fill="#9A6E2E"/><path d="M28 78V90" stroke="#C0283C" stroke-width="2"/><circle cx="28" cy="90" r="2.4" fill="#C0283C"/></svg>')

def goal_btn(i, key, label, sub, col):
    return (f'<button class="goal lan" type="button" data-goal="{key}" aria-pressed="false" style="--c:{col};--d:{[30,52,30][i]}px;animation-delay:-{i*.7}s">'
            f'<span class="chain"></span><img class="lamp" src="img/art/lantern_{dict(glow="gold",energy="orange",weight="green")[key]}.webp" alt="{label}" loading="lazy" decoding="async"></button>')

JHAROKHA = '''<div class="jharokha"><div class="dusk"></div><img class="arch" src="img/art/jharokha.webp" alt="" loading="lazy" decoding="async">
<div class="lans hint" id="lans" role="group" aria-label="Goals">''' + goal_btn(0, 'energy', 'Energy', '', '#F07A3A') + goal_btn(1, 'glow', 'Glow', '', '#F2B640') + goal_btn(2, 'weight', 'Weight', '', '#5FB07A') + '''</div>
</div>
<p class="taphint" id="taphint"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 11V5.5a1.5 1.5 0 0 1 3 0V10m0-1.5a1.5 1.5 0 0 1 3 0V11m0-1a1.5 1.5 0 0 1 3 0v4.5c0 3.6-2.4 6.5-6 6.5-2.6 0-4-1.2-5.4-3.2L4.4 14a1.4 1.4 0 0 1 2.2-1.8L9 14.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>Tap a lantern to light it</p>
<div class="labrow">''' + ''.join(f'<button class="goal gchip" type="button" data-goal="{k}" aria-pressed="false" style="--c:{c}"><b>{t}</b><small>{d}</small></button>' for k, t, d, c in [('energy','Energy','for every function','#F07A3A'),('glow','Glow','from the inside out','#F2B640'),('weight','Weight','feel confident in every outfit','#5FB07A')]) + '''</div>'''

DIYAS = base(90, False, ''.join(f'<use href="#diya" x="{x}" y="{38}" class="d" style="animation-delay:{i*.25}s"/>' for i, x in enumerate([70, 135, 200, 265, 330])))

URLIS = base(100, False, ''.join(
    f'<g transform="translate({x} 46)"><ellipse rx="34" ry="7" fill="#C9973E"/><path d="M-34 0C-30 20 30 20 34 0Z" fill="url(#brass)"/><ellipse rx="30" ry="5" fill="#F2C94C"/>'
    + ''.join(marigold(rf(-22, 22), rf(-2, 2), .8) for _ in range(4)) + jasmine(rf(-10, 10), -1) + '</g>' for x in [90, 310]) +
    '<g transform="translate(200 50)"><ellipse rx="20" ry="5" fill="#C9973E"/><path d="M-20 0C-18 12 18 12 20 0Z" fill="url(#brass)"/><ellipse rx="17" ry="3.5" fill="#E8B23A"/></g>')

NIGHT_LANTERNS = '<div class="art top hang" aria-hidden="true">' + ''.join(
    f'<span style="--d:{d};animation-delay:-{i*.8}s;--c:{c}"><img src="img/art/lantern_{n}.webp" alt="" loading="lazy" decoding="async"></span>' for i, (d, c, n) in enumerate([('7svh', '#F07A3A', 'orange'), ('12svh', '#F2B640', 'gold'), ('9svh', '#E0406E', 'pink'), ('13svh', '#F07A3A', 'orange'), ('7.5svh', '#5FB07A', 'green')])) + '</div>'

HENNA = ('<svg class="art bot henna" viewBox="0 0 400 70" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><rect y="14" width="400" height="56" fill="#1D3A2A"/>'
         '<path d="M0 14H400" stroke="#C9A15A" stroke-width="2"/><g fill="none" stroke="#C9A15A" stroke-width="1" opacity=".8">' +
         ''.join(f'<circle cx="{x}" cy="42" r="14"/><circle cx="{x}" cy="42" r="8"/><path d="M{x-14} 42h28M{x} 28v28"/>' + ''.join(f'<ellipse cx="{x}" cy="24" rx="2.5" ry="6" transform="rotate({k*45} {x} 42)"/>' for k in range(8)) for x in range(20, 420, 46)) + '</g></svg>')

def lights(W=400, cls=''):
    return (f'<svg class="art top lights {cls}" viewBox="0 0 {W} 80" preserveAspectRatio="xMidYMin slice" aria-hidden="true">' +
          ''.join(f'<path d="M0 {y0}Q{W/2} {y0+34} {W} {y0}" stroke="#5A3A20" stroke-width=".8" fill="none"/>' +
                  ''.join(f'<circle class="bulb" cx="{x}" cy="{y0 + 34*0.5*(1-((x-W/2)/(W/2))**2)*2:.0f}" r="3" fill="{random.choice(["#FFD36B","#FF9A5A","#FF6FA0","#FFF3B0"])}" style="animation-delay:-{rf(0,2)}s"/>' for x in range(10, W, 22))
                  for y0 in [6, 26]) + '</svg>')

DHOL = base(110, False, '''<g transform="translate(200 52)"><ellipse cx="-38" cy="0" rx="10" ry="24" fill="#B23A2E"/><rect x="-38" y="-24" width="76" height="48" fill="#C9483A"/>
<ellipse cx="38" cy="0" rx="10" ry="24" fill="#E9D2A6"/><ellipse cx="38" cy="0" rx="7" ry="19" fill="#F3E2BE"/>
<path d="M-38-24L-24 24L-10-24L4 24L18-24L32 24" stroke="#F2C200" stroke-width="1.6" fill="none"/><path d="M-40-24H38M-40 24H38" stroke="#7A2A1F" stroke-width="2"/></g>''' +
           ''.join(marigold(x, 64, 1) for x in [70, 90, 110, 290, 310, 330]))

FIRE = '''<svg class="art bot fire" viewBox="0 0 400 120" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
<rect y="96" width="400" height="24" fill="#4A0A16"/><path d="M0 96H400" stroke="#C9A15A" stroke-width="2"/>
<g transform="translate(200 96)"><path d="M-46 0L-34-26H34L46 0Z" fill="#8A4B2A"/><path d="M-34-26H34" stroke="#C9A15A" stroke-width="2"/>
<g class="flames"><path class="f1" d="M0-96C-22-60-26-40 0-26C26-40 22-60 0-96Z" fill="#FF8A1E"/><path class="f2" d="M-16-70C-28-48-26-36-6-28C0-44-8-56-16-70Z" fill="#FFB52E"/>
<path class="f3" d="M16-72C28-50 26-36 6-28C0-44 8-58 16-72Z" fill="#FFB52E"/><path class="f1" d="M0-62C-10-46-10-36 0-30C10-36 10-46 0-62Z" fill="#FFF2B0"/></g>''' + \
    ''.join(f'<circle class="em" cx="{rf(-30,30,0)}" cy="-40" r="{rf(1,2)}" fill="#FFC266" style="animation-delay:-{rf(0,3)}s"/>' for _ in range(10)) + '''</g>
''' + ''.join(marigold(x, 106, .9) for x in range(10, 400, 18)) + '</svg>'

JHULA = base(150, True, f'''<g class="jhula"><path d="M150 0V96M250 0V96" stroke="#8A6A3A" stroke-width="1.6"/>{garland(150, 4, 80, False)}{garland(250, 4, 80, False)}
<rect x="138" y="96" width="124" height="9" rx="3" fill="#A0652E"/><path d="M140 96Q200 70 260 96" stroke="#C9A15A" stroke-width="1.2" fill="none"/></g>
<g transform="translate(60 108)"><rect x="-18" y="0" width="36" height="34" fill="#E3C99A" stroke="#C9A15A"/><path d="M-22 0H22" stroke="#C9A15A" stroke-width="3"/>{canopy(0, -12, 16, 26)}</g>''')

PALACE = '''<svg class="art bot palace" viewBox="0 0 400 140" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
<path d="M0 140V96H30V78Q42 58 54 78V96H90V70H110V56Q140 20 170 56V70H180V60Q200 24 220 60V70H230V56Q260 20 290 56V70H310V96H346V78Q358 58 370 78V96H400V140Z" fill="#0B2321"/>
<g class="win" fill="#FFD27A">''' + ''.join(f'<rect x="{x}" y="{y}" width="6" height="9" rx="3" style="animation-delay:-{rf(0,4)}s"/>' for x, y in [(40, 100), (120, 84), (136, 84), (152, 84), (190, 78), (204, 78), (244, 84), (260, 84), (276, 84), (356, 100), (70, 112), (330, 112), (196, 110)]) + \
    '</g><path d="M0 140V128H400V140Z" fill="#071917"/></svg>'

def burst(x, y, c, d):
    return (f'<svg class="fw" style="left:{x}%;top:{y}%;animation-delay:{d}s" viewBox="-30 -30 60 60" aria-hidden="true">' +
            ''.join(f'<circle cx="{22*math.cos(k*math.pi/6):.1f}" cy="{22*math.sin(k*math.pi/6):.1f}" r="1.8" fill="{c}"/>' for k in range(12)) +
            ''.join(f'<circle cx="{12*math.cos(k*math.pi/6+.26):.1f}" cy="{12*math.sin(k*math.pi/6+.26):.1f}" r="1.2" fill="#FFF3C4"/>' for k in range(12)) + '</svg>')
FIREWORKS = '<div class="fws" aria-hidden="true">' + burst(22, 30, '#FFD27A', 0) + burst(76, 22, '#FF8FB0', 1.4) + burst(60, 48, '#9FE3D6', 2.6) + '</div>'

CHHATRI = base(150, True, '''<g transform="translate(200 98)"><path d="M-44 0H44" stroke="#C9A15A" stroke-width="4"/><rect x="-38" y="-40" width="6" height="40" fill="#E3C99A"/><rect x="32" y="-40" width="6" height="40" fill="#E3C99A"/>
<rect x="-3" y="-40" width="6" height="40" fill="#E3C99A"/><path d="M-48-40H48L40-48H-40Z" fill="#D9C08E"/><path d="M-36-48Q0-96 36-48Z" fill="#EAD8AE" stroke="#C9A15A"/><path d="M0-84V-96" stroke="#B8892E" stroke-width="2"/><circle cy="-98" r="3" fill="#B8892E"/></g>''')

FLY = '<div class="flyer" aria-hidden="true"><span class="flap"></span></div>'
def P(n, pos, d=0, cls='', lazy=True, img_cls=''):
    """AI-painted cut-out (RunPod FLUX + rembg) in a depth wrapper; pos = CSS for the wrapper."""
    lz = ' loading="lazy"' if lazy else ''
    return f'<div class="dz {cls}" style="--d:{d};{pos}"><img class="{img_cls}" src="img/art/{n}.webp" alt=""{lz} decoding="async"></div>'
def DECO(h, inner, extra=''):
    return f'<div class="art bot deco{extra}" style="height:{h}" aria-hidden="true">{inner}</div>'
LEAVES = '<svg class="leaves" viewBox="0 0 1200 40" preserveAspectRatio="xMidYMax slice" aria-hidden="true">' + hedge(1200, 39) + '</svg>'
TORAN = '<div class="art top toran-x" aria-hidden="true"><img src="img/art/toran.webp" alt="" loading="lazy" decoding="async"></div>'
FIRE2 = ('<svg class="art bot fire" viewBox="0 0 400 120" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><rect y="96" width="400" height="24" fill="#4A0A16"/>'
         '<path d="M0 96H400" stroke="#C9A15A" stroke-width="2"/>' + ''.join(marigold(x, 106, .9) for x in range(10, 400, 18)) + '</svg>')
FAN_DOC = lambda n, r, ph='': (f'<div class="doc"><img src="img/team/{ph}.webp" alt="{n}" loading="lazy" decoding="async">' if ph else '<div class="doc"><i></i>') + f'<div><b>{n}</b>{r}</div></div>'

def widen(svg, kind, W=1200):
    m = re.match(r'<svg class="([^"]+)" viewBox="0 0 400 (\d+)"([^>]*)>(.*)</svg>$', svg, re.S)
    cls, h, rest, inner = m.group(1), int(m.group(2)), m.group(3), m.group(4)
    off = (W - 400) / 2; side = ''
    if kind == 'garden':
        side = ('<g filter="url(#wc)"><path d="M-10 236C120 170 260 150 380 190C520 120 700 120 820 175C940 140 1080 150 1210 185V262H-10Z" fill="#CFE0D6" opacity=".85"/>'
                '<path d="M-10 248C160 205 330 198 520 222C700 185 900 190 1210 220V262H-10Z" fill="#AFCDBC" opacity=".8"/></g>'
                '<rect x="-10" y="232" width="1220" height="38" fill="url(#jl)"/><rect x="-10" y="228" width="1220" height="5" fill="#E3D8BE"/>'
                f'<path d="M1080 300C1078 262 1084 232 1074 204" stroke="#6B4A2B" stroke-width="6" fill="none"/><g>{canopy(1072, 165, 66, 80)}</g>'
                + ''.join(garland(x, 136, y) for x, y in [(1030, 214), (1052, 228), (1092, 228), (1114, 214)]) +
                f'<g>{shrub(120, 274)}{shrub(980, 276)}</g><g>{leafbed(1200, 276, 298, 44)}</g>' + ''.join(rose(rf(0, 1200, 0), rf(282, 294, 0)) for _ in range(10)) +
                ''.join(f'<g transform="translate({x} 300) rotate({r})"><path d="M0 0C-12-48-7-96 7-132C21-96 19-48 0 0Z" fill="{c}"/><path d="M0 0C2-48 5-96 7-132" stroke="#4F7E45" fill="none"/></g>'
                        for x, r, c in [(16, 20, '#7FA65A'), (30, 42, '#6A9A50'), (1186, -24, '#7FA65A'), (1170, -48, '#6A9A50')]))
    elif kind == 'base':
        side = (f'<rect y="{h-50}" width="{W}" height="50" fill="url(#jl)"/><rect y="{h-54}" width="{W}" height="5" fill="#E3D8BE"/>' + hedge(W, h-2))
    elif kind == 'henna':
        side = (f'<rect y="14" width="{W}" height="56" fill="#1D3A2A"/><path d="M0 14H{W}" stroke="#C9A15A" stroke-width="2"/><g fill="none" stroke="#C9A15A" opacity=".8">' +
                ''.join(f'<circle cx="{x}" cy="42" r="14"/><circle cx="{x}" cy="42" r="8"/><path d="M{x-14} 42h28M{x} 28v28"/>' for x in range(20, W + 20, 46)) + '</g>')
        off = 0; inner = ''
    elif kind == 'fire':
        side = f'<rect y="96" width="{W}" height="24" fill="#4A0A16"/><path d="M0 96H{W}" stroke="#C9A15A" stroke-width="2"/>' + ''.join(marigold(x, 106, .9) for x in range(10, W, 18)) + \
               ''.join(f'<use href="#diya" x="{x}" y="92"/>' for x in [120, 260, W - 260, W - 120])
    elif kind == 'palace':
        side = ('<path d="M0 140V100H60V84Q80 60 100 84V100H160V90H240V100H330V86Q350 60 370 86V100H400V140Z" fill="#0B2321"/>'
                f'<g transform="translate({W} 0) scale(-1 1)"><path d="M0 140V100H60V84Q80 60 100 84V100H160V90H240V100H330V86Q350 60 370 86V100H400V140Z" fill="#0B2321"/></g>'
                '<g class="win" fill="#FFD27A">' + ''.join(f'<rect x="{x}" y="{rf(104,118,0)}" width="6" height="9" rx="3" style="animation-delay:-{rf(0,4)}s"/>' for x in [76, 130, 200, 280, 348, W-76, W-130, W-200, W-280, W-348]) + '</g>'
                f'<path d="M0 140V128H{W}V140Z" fill="#071917"/>')
    ph = f'<svg class="{cls} ph" viewBox="0 0 400 {h}"{rest}>{inner}</svg>'
    wd = f'<svg class="{cls} wd" viewBox="0 0 {W} {h}"{rest}>{side}<g transform="translate({off:.0f} 0)">{inner}</g></svg>'
    return ph + wd


CSS = r'''
@font-face{font-family:"Avenir Heavy";src:url(fonts/avenir_heavy-webfont.woff2) format("woff2");font-display:swap}
@font-face{font-family:"Gordita";src:url(fonts/gordita-regular-webfont.woff2) format("woff2");font-display:swap}
:root{--paper:#FBF6EA;--ink:#3A2414;--ink-soft:#5E4632;--green:#075330;--maroon:#8C1C3A;--gold:#B8892E;--yellow:#F2C200;--teal:#17766B;
 --display:"Avenir Heavy",system-ui,sans-serif;--body:"Gordita",system-ui,sans-serif;--ease:cubic-bezier(.22,1,.36,1);
 --pw:clamp(34px,10vw,110px);--top:calc(env(safe-area-inset-top) + 96px)}
*{box-sizing:border-box;margin:0;padding:0;-webkit-tap-highlight-color:transparent}
html{scroll-snap-type:y mandatory;scroll-behavior:smooth;overscroll-behavior-y:none;background:#E9DDC2}
body{font-family:var(--body);font-kerning:none;color:var(--ink);background:#E9DDC2;line-height:1.5;-webkit-font-smoothing:antialiased}
h1,h2,h3,b,summary{font-kerning:normal;font-family:var(--display);font-weight:400}
button{font:inherit;cursor:pointer;touch-action:manipulation;-webkit-user-select:none;user-select:none}
a,label{-webkit-user-select:none;user-select:none}input,select{-webkit-user-select:auto;user-select:auto}
main{position:relative;max-width:760px;margin:0 auto;background:var(--paper);
 background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 .45 0 0 0 0 .38 0 0 0 0 .25 0 0 0 .07 0'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)'/%3E%3C/svg%3E")}
/* persistent palace frame: pillars + jasmine corners */
.frame{position:fixed;top:0;bottom:0;left:50%;width:min(100vw,760px);transform:translateX(-50%);pointer-events:none;z-index:20}
.pillar{position:absolute;top:0;bottom:0;width:var(--pw);overflow:hidden;background:
 linear-gradient(90deg,#D9C08E 0 6%,#F3E6C6 6% 14%,#EAD8AE 14% 18%,#F6ECD2 18% 82%,#EAD8AE 82% 86%,#F3E6C6 86% 94%,#D9C08E 94%);
 box-shadow:inset 0 0 0 1px #CDB27C,0 0 18px rgba(60,30,10,.12);transition:transform .9s var(--ease)}
.pillar.l{left:0}.pillar.r{right:0}
.pillar:after{content:"";position:absolute;left:0;right:0;top:-60px;bottom:-60px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='40' height='56' viewBox='0 0 40 56'%3E%3Cg fill='%23C9A15A'%3E%3Cpath d='M20 10c-4 6-4 12 0 16 4-4 4-10 0-16z'/%3E%3Cpath d='M20 26c-6-1-10 2-12 6 5 1 9-1 12-6zM20 26c6-1 10 2 12 6-5 1-9-1-12-6z'/%3E%3Ccircle cx='20' cy='38' r='2'/%3E%3C/g%3E%3C/svg%3E") center 0/46% auto repeat-y;transform:translate3d(0,var(--sy,0px),0);will-change:transform}
.corner{position:absolute;top:-6px;width:min(38vw,250px);transition:transform 1s var(--ease) .1s,opacity .8s .1s}
.corner.l{left:-14px}.corner.r{right:-14px}
.frame.thin .pillar.l{transform:translateX(-60%)}.frame.thin .pillar.r{transform:translateX(60%)}.frame.thin .corner{transform:translateY(-28%) scale(.86)}
.frame.pre .pillar.l{transform:translateX(-105%)}.frame.pre .pillar.r{transform:translateX(105%)}.frame.pre .corner{transform:translateY(-45%);opacity:0}
/* top bar + film timeline */
.bar{position:fixed;top:0;left:50%;transform:translateX(-50%);width:min(100vw,760px);z-index:40;padding-top:max(8px,env(safe-area-inset-top));display:flex;justify-content:center;pointer-events:none}
.logo{pointer-events:auto;background:rgba(251,246,234,.95);border-radius:0 0 16px 16px;padding:4px 12px 6px;box-shadow:0 4px 14px rgba(60,30,10,.12);margin-top:-8px;padding-top:12px}
.logo img{height:38px;width:auto;display:block}
.skip{pointer-events:auto;position:absolute;right:10px;top:max(10px,env(safe-area-inset-top));min-height:44px;padding:0 14px;border-radius:999px;border:1px solid #D8C49A;background:rgba(251,246,234,.95);font-family:var(--display);font-size:12.5px;color:var(--ink)}
.film{position:fixed;z-index:40;left:50%;transform:translateX(-50%);top:calc(max(8px,env(safe-area-inset-top)) + 58px);width:min(calc(100vw - 2*var(--pw) - 20px),520px);display:flex;gap:4px}
.film i{flex:1;height:3px;border-radius:3px;background:rgba(58,36,20,.16);overflow:hidden;position:relative}
.film i b{position:absolute;inset:0;background:var(--gold);transform-origin:left;transform:scaleX(var(--p,0))}
.film-lbl{position:fixed;z-index:40;left:50%;transform:translateX(-50%);top:calc(max(8px,env(safe-area-inset-top)) + 66px);font-family:var(--display);font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--ink-soft);background:rgba(251,246,234,.9);border-radius:6px;padding:2px 8px;white-space:nowrap}
.on-dark .film i{background:rgba(255,243,226,.25)}.on-dark .film-lbl{background:rgba(20,10,20,.55);color:#FFE3B5}
/* scenes */
.scene{position:relative;height:100vh;height:100svh;scroll-snap-align:start;scroll-snap-stop:always;overflow:hidden;isolation:isolate;display:flex;align-items:center;
 padding:var(--top) calc(var(--pw) + 12px) calc(var(--band,24px) + env(safe-area-inset-bottom))}
.scene[data-frame=thin]{padding-left:calc(var(--pw)*.4 + 14px);padding-right:calc(var(--pw)*.4 + 14px)}
.scene.off{display:none}
.scene>.in{position:relative;z-index:3;width:100%;max-width:560px;margin:0 auto;max-height:100%;overflow-y:auto;scrollbar-width:none;text-align:center;overflow:hidden}
.scene>.in::-webkit-scrollbar{display:none}
.art{position:absolute;left:0;right:0;width:100%;z-index:22;pointer-events:none}.art.bot{bottom:0}.art.top{top:0}
.chap{font-family:var(--display);font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:var(--maroon);display:inline-flex;align-items:center;gap:10px}
.chap:before,.chap:after{content:"";width:20px;height:1px;background:var(--gold)}
h1,h2{font-size:clamp(1.55rem,6.6vw,2.6rem);line-height:1.1;margin:8px 0;color:var(--green);letter-spacing:-.01em}
h1 em,h2 em{font-style:normal;color:var(--maroon)}
.cap{font-size:clamp(.92rem,3.7vw,1.05rem);color:var(--ink-soft);max-width:34ch;margin:0 auto}
.sub{font-size:.9rem;color:var(--ink-soft);margin-top:10px}
.cite{font-size:.7em;vertical-align:super;color:var(--teal);text-decoration:none}
.dark{color:#FFF3E2}.dark h2{color:#FFF3E2}.dark h2 em{color:#FFC266}.dark .chap{color:#FFD18A}.dark .cap,.dark .sub{color:#F2DCC6}
/* scene skies (inside the frame) */
.s-haldi{background:radial-gradient(70% 40% at 50% 18%,#FFF0B8,transparent 70%),linear-gradient(#FFF5D6,#FDE7A6)}
.s-mehendi{background:radial-gradient(60% 40% at 50% 20%,rgba(255,170,90,.28),transparent 70%),linear-gradient(#1C2440,#2B2A52 60%,#3B2B55)}
.s-sangeet{background:radial-gradient(50% 35% at 20% 20%,rgba(255,110,170,.35),transparent 70%),radial-gradient(50% 35% at 85% 30%,rgba(140,120,255,.3),transparent 70%),linear-gradient(#2A0F35,#1C0B26)}
.s-phere{background:radial-gradient(55% 35% at 50% 88%,rgba(255,160,60,.45),transparent 70%),linear-gradient(#6E1424,#4A0A16 70%,#3A0912)}
.s-reception{background:radial-gradient(60% 40% at 50% 10%,rgba(255,224,160,.25),transparent 70%),linear-gradient(#123532,#0D2826)}
/* reveal */
@media (prefers-reduced-motion:no-preference){.scene .line{opacity:.001;transform:translateY(10px)}
 .scene.on .line{opacity:1;transform:none;transition:opacity .7s var(--ease),transform .7s var(--ease)}
 .scene.on .line:nth-child(2){transition-delay:.1s}.scene.on .line:nth-child(3){transition-delay:.2s}.scene.on .line:nth-child(4){transition-delay:.3s}.scene.on .line:nth-child(5){transition-delay:.4s}}
.no-js .scene .line{opacity:1;transform:none}
.scene:not(.vis) *{animation-play-state:paused!important}
/* ambient motion */
.sw{transform-box:fill-box;transform-origin:50% 0;animation:sway 3.6s ease-in-out infinite alternate}
@keyframes sway{from{transform:rotate(-3deg)}to{transform:rotate(3deg)}}
.mist{animation:mist 9s ease-in-out infinite alternate}@keyframes mist{to{transform:translateX(40px)}}
.peacock{transform-box:fill-box;transform-origin:70% 100%;animation:peck 6s ease-in-out infinite}
@keyframes peck{0%,80%,100%{transform:none}86%{transform:rotate(-4deg)}92%{transform:rotate(1deg)}}
.fl{transform-box:fill-box;transform-origin:50% 100%;animation:flick .5s ease-in-out infinite alternate}
@keyframes flick{to{transform:scale(.88,1.1) skewX(3deg)}}
.petals{position:absolute;inset:0;z-index:2;pointer-events:none;-webkit-mask-image:linear-gradient(#000 40%,transparent 90%);mask-image:linear-gradient(#000 40%,transparent 90%)}
.petals i{position:absolute;top:-6vh;width:12px;height:9px;border-radius:60% 40% 60% 40%;opacity:.85;animation:fall linear infinite}
@keyframes fall{0%{transform:translate3d(0,-6vh,0) rotate(0);opacity:0}10%{opacity:.85}100%{transform:translate3d(30px,95vh,0) rotate(320deg);opacity:0}}
/* 1 invite */
.s-invite{--band:40svh;align-items:flex-start}
.s-invite .in{padding-top:2svh}
.kal{position:relative;width:60px;height:64px;margin:0 auto 6px}.kalash{width:100%;height:100%;overflow:visible}
.kalash path,.kalash circle{stroke-dasharray:160;animation:draw 2.2s ease-out both .6s}@keyframes draw{from{stroke-dashoffset:160}}
.bird{position:absolute;left:-30px;top:-2px;width:34px;animation:fly 3.4s cubic-bezier(.35,.1,.3,1) both 1.2s}
.bird .wing{transform-origin:20px 11px;animation:flap .22s ease-in-out 15 alternate 1.2s}
@keyframes flap{to{transform:scaleY(-.6)}}
@keyframes fly{0%{transform:translate(70vw,26svh) scale(.6) rotate(-8deg)}55%{transform:translate(28vw,-6svh) scale(.85) rotate(6deg)}88%{transform:translate(4px,-6px) rotate(-4deg)}100%{transform:none}}
.garden{height:42svh}
.count{display:inline-flex;align-items:baseline;gap:8px;margin-top:14px;padding:8px 16px;border:1px solid #D8C49A;border-radius:999px;background:rgba(255,251,241,.85);font-size:13px;color:var(--ink-soft)}
.count b{font-size:1.5rem;color:var(--maroon);line-height:1}
/* 2 lanterns */
.s-pick{--band:11svh;padding-top:calc(var(--top) - 8px)}
.jharokha{position:relative;width:100%;max-width:400px;height:min(46svh,400px);margin:10px auto 0}
.arch{position:absolute;inset:0;width:100%;height:100%}
.lans{position:absolute;left:14%;right:14%;top:12%;display:flex;justify-content:space-between;align-items:flex-start}
.lan{all:unset;cursor:pointer;display:flex;flex-direction:column;align-items:center;width:31%;min-height:44px;transform-origin:50% 0;animation:swing 3.4s ease-in-out infinite alternate}
.lan:focus-visible{outline:2px solid #FFD18A;outline-offset:4px;border-radius:8px}
.chain{width:1.5px;height:var(--d);background:#9A6E2E}
.lan svg{width:clamp(38px,11vw,56px);overflow:visible;transition:filter .4s,transform .15s}
.lan .body,.lan .flame{transition:fill .4s}
.lan b{font-size:14px;color:#F7EBD0;margin-top:6px}.lan small{font-size:12px;color:#E5D3AE;line-height:1.25;margin-top:2px}
.lan[aria-pressed=true] .body{fill:var(--c)}.lan[aria-pressed=true] .flame{fill:#FFF3C4}
.lan[aria-pressed=true] svg{filter:drop-shadow(0 0 12px var(--c)) drop-shadow(0 0 24px var(--c))}
.lan[aria-pressed=true]{animation-duration:1.6s}.lan:active svg{transform:scale(.94)}
@keyframes swing{from{transform:rotate(-2.5deg)}to{transform:rotate(2.5deg)}}
.parrot{position:absolute;bottom:7.5%;left:0;width:28px;transition:transform .7s cubic-bezier(.3,1.4,.5,1)}
.actions{display:flex;flex-direction:column;align-items:center;gap:8px;margin-top:12px}
.all{min-height:44px;padding:0 20px;border:1.5px solid var(--gold);border-radius:999px;background:none;font-family:var(--display);font-size:14px;color:var(--maroon)}
.all[aria-pressed=true]{background:var(--maroon);color:#FFF3D6;border-color:var(--maroon)}
/* buttons + chips */
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:48px;background:var(--yellow);color:#2A1D04;border:0;border-radius:999px;padding:0 26px;font-family:var(--display);font-size:15px;text-decoration:none;box-shadow:0 8px 20px rgba(242,194,0,.3);transition:transform .16s var(--ease)}
.btn:active{transform:scale(.97)}.go{margin-top:16px}
.q{margin-top:14px}.q h3{font-size:14px;margin-bottom:8px;color:var(--ink)}
.chips{display:flex;flex-wrap:wrap;justify-content:center;gap:8px}
.chip{min-height:44px;background:rgba(255,251,241,.92);border:1.5px solid #D8C49A;border-radius:999px;padding:0 15px;font-size:.88rem;color:var(--ink);transition:transform .16s var(--ease)}
.chip:active{transform:scale(.97)}.chip[aria-pressed=true]{background:var(--maroon);border-color:var(--maroon);color:#FFF6E8}
.s-date{--band:13svh;padding-top:calc(var(--top) + 9svh)}
.toran{height:13svh;z-index:21;top:calc(max(8px,env(safe-area-inset-top)) + 84px)}
/* help cards */
.help{display:grid;gap:8px;margin-top:12px;text-align:left}
.help div{background:rgba(255,252,244,.92);border:1px solid #E3CF9F;border-radius:14px;padding:10px 14px;color:var(--ink);position:relative}
.help div:before{content:"";position:absolute;left:14px;right:14px;top:-1px;height:2px;background:linear-gradient(90deg,transparent,var(--gold),transparent)}
.dark .help div{background:rgba(255,255,255,.08);border-color:rgba(255,214,150,.3);color:#FFF3E2}
.help b{display:block;font-size:.95rem}.help p{font-size:.86rem;margin-top:2px;opacity:.92}
.tier{display:inline-block;font-family:var(--display);font-size:11px;letter-spacing:.08em;text-transform:uppercase;border-radius:999px;padding:3px 8px;margin-top:6px;background:#FFF1CC;color:#7A5A00}
.s-haldi{--band:12svh;padding-top:calc(var(--top) + 10svh)}.s-haldi .toran{height:14svh}
.s-mehendi{--band:8svh;padding-top:calc(var(--top) + 6svh)}
.hang{display:flex;justify-content:space-around;padding:0 calc(var(--pw)*.4 + 6px);top:calc(max(8px,env(safe-area-inset-top)) + 40px);z-index:21}
.hang span{display:flex;flex-direction:column;align-items:center;transform-origin:50% 0;animation:swing 3s ease-in-out infinite alternate}
.hang span:before{content:"";width:1.2px;height:var(--d);background:#9A6E2E}
.hang svg{width:clamp(18px,5.5vw,30px);filter:drop-shadow(0 0 8px var(--c)) drop-shadow(0 0 18px var(--c))}
.flies{position:absolute;inset:0;z-index:2;pointer-events:none}
.flies i{position:absolute;width:4px;height:4px;border-radius:50%;background:#FFE58A;box-shadow:0 0 8px 2px rgba(255,220,120,.7);animation:float 6s ease-in-out infinite alternate}
@keyframes float{50%{opacity:.25}to{transform:translate(24px,-30px)}}
.henna{height:9svh}
.s-sangeet{--band:13svh;padding-top:calc(var(--top) + 5svh)}.lights{height:12svh;top:calc(max(8px,env(safe-area-inset-top)) + 40px);z-index:21}
.bulb{animation:tw 1.4s ease-in-out infinite alternate}@keyframes tw{to{opacity:.35}}
/* 7 phere */
.s-phere{--band:15svh}
.steps{list-style:none;display:grid;gap:6px;margin-top:10px;counter-reset:s;text-align:left}
.steps li{display:flex;gap:10px;align-items:center;background:rgba(255,255,255,.07);border:1px solid rgba(255,214,150,.28);border-radius:12px;padding:7px 12px;color:#FFF3E2}
.steps li:before{counter-increment:s;content:counter(s);flex:none;width:26px;height:26px;border-radius:50%;display:grid;place-items:center;background:radial-gradient(circle at 50% 40%,#FFE08A,#F59E2A);color:#3A0912;font-family:var(--display);font-size:.82rem;box-shadow:0 0 0 rgba(255,180,60,0)}
.s-phere.on .steps li:before{animation:lit .8s var(--ease) both}
'''+''.join(f'.s-phere.on .steps li:nth-child({i+1}):before{{animation-delay:{.3+i*.18:.2f}s}}' for i in range(7))+r'''
@keyframes lit{from{background:#6E3A2A;color:#C9A0A0}to{box-shadow:0 0 14px rgba(255,180,60,.75)}}
.steps li span.d{display:block;font-size:.8rem;opacity:.85}
@media (max-height:900px){.steps li span.d{display:none}}
.when{font-family:var(--display);font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:#FFD18A;margin-right:6px}
.addon{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin-top:10px}
.addon button{min-height:44px;background:rgba(255,255,255,.1);border:1px dashed rgba(255,214,150,.6);color:#FFE3B5;border-radius:999px;padding:0 14px;font-family:var(--display);font-size:.8rem}
.fire{height:16svh}.flames path{transform-box:fill-box;transform-origin:50% 100%}
.f1{animation:flick .6s ease-in-out infinite alternate}.f2{animation:flick .45s ease-in-out infinite alternate-reverse}.f3{animation:flick .52s ease-in-out infinite alternate}
.em{animation:rise 3s linear infinite}@keyframes rise{from{transform:translate(0,0);opacity:1}to{transform:translate(10px,-90px);opacity:0}}
/* 8 family */
.s-family{--band:21svh}.jhula{transform-box:view-box;transform-origin:200px 0;animation:rock 4s ease-in-out infinite alternate}
@keyframes rock{from{transform:rotate(-4deg)}to{transform:rotate(4deg)}}
.s-family .base{height:22svh}
/* 9 reception */
.s-reception{--band:15svh}.palace{height:16svh}
.win rect{animation:tw 2.4s ease-in-out infinite alternate}
.fws{position:absolute;inset:0;z-index:1;pointer-events:none}
.fw{position:absolute;width:90px;height:90px;margin:-45px;opacity:0;animation:boom 4.2s ease-out infinite}
@keyframes boom{0%{transform:scale(.1);opacity:0}8%{opacity:1}40%{transform:scale(1);opacity:.9}70%,100%{transform:scale(1.15);opacity:0}}
.docs{display:grid;grid-template-columns:repeat(2,1fr);gap:8px;margin-top:12px;text-align:left}
.doc{display:flex;gap:8px;align-items:center;background:rgba(255,255,255,.07);border:1px solid rgba(255,214,150,.25);border-radius:12px;padding:7px 9px;color:#E9D6C2;font-size:12px;line-height:1.3}
.doc i{flex:none;width:34px;height:34px;border-radius:50%;background:rgba(255,255,255,.14);box-shadow:0 0 0 2px #C9A15A}
.doc b{display:block;font-size:12.5px;color:#FFF3E2}
.press{display:flex;flex-wrap:wrap;justify-content:center;gap:6px 14px;margin-top:12px;font-family:var(--display);font-size:12px;letter-spacing:.05em;color:#F2DCC6;opacity:.85}
/* 10 faq */
.s-faq{--band:17svh}.s-faq .base{height:18svh}
.faq{margin-top:10px;text-align:left}.faq details{border-top:1px solid #E3CF9F;padding:11px 2px}
.faq summary{cursor:pointer;list-style:none;min-height:24px;font-size:.95rem}.faq summary::-webkit-details-marker{display:none}
.faq summary:after{content:"+";float:right;color:var(--maroon)}.faq details[open] summary:after{content:"\2013"}.faq p{font-size:.9rem;color:var(--ink-soft);margin-top:6px}
.disc{font-size:12px;color:var(--ink-soft);margin-top:12px}
/* 11 rsvp card */
.s-rsvp{--band:9svh}.s-rsvp .base{height:10svh}
.s-rsvp .in{max-width:480px;overflow:visible}
.card{position:relative;background:#FFF8EC;color:#4A0A16;border-radius:6px;padding:20px 20px 14px;text-align:center;
 box-shadow:0 0 0 6px #7A1426,0 0 0 8px #D4A24C,0 24px 50px rgba(60,10,20,.3);
 background-image:radial-gradient(circle at 50% 0%,rgba(212,162,76,.18),transparent 60%),repeating-linear-gradient(45deg,rgba(212,162,76,.05) 0 2px,transparent 2px 12px)}
.card:before{content:"";position:absolute;inset:8px;border:1px solid #D4A24C;border-radius:3px;pointer-events:none}
.kick{font-family:var(--display);font-size:12px;letter-spacing:.26em;text-transform:uppercase;color:#B98A34}
.card h2{font-size:clamp(1.6rem,6.6vw,2.2rem);margin:2px 0 0;color:#7A1426;font-style:italic}
.for{font-size:.86rem;color:#6E3A2A}
.summary{background:rgba(212,162,76,.14);border:1px dashed #D4A24C;border-radius:8px;padding:6px 10px;font-size:.8rem;color:#5A2A1A;margin:8px 0 2px}
form{display:grid;gap:2px;text-align:left;position:relative}
label{font-family:var(--display);font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:#8A5A2E;margin-top:6px}
input,select{font:inherit;font-size:16px;width:100%;min-height:44px;border:0;border-bottom:1.5px solid #D4A24C;border-radius:0;background:transparent;padding:6px 2px;color:#4A0A16}
input:focus,select:focus{outline:none;border-bottom-color:#7A1426}
.row{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.check{display:flex;gap:10px;align-items:center;min-height:44px;text-transform:none;letter-spacing:0;font-family:var(--body);font-size:.82rem;color:#5A2A1A}
.check input{width:20px;height:20px;min-height:0;accent-color:#7A1426}
.is-err{border-bottom-color:#C8102E}
.alert{background:#FFF5F5;border:1px solid #F3C5CB;color:#8E0B20;border-radius:10px;padding:8px 10px;font-size:.86rem}
.card .btn{width:100%;margin-top:8px;background:linear-gradient(180deg,#F5CF5B,#D4A24C);color:#3A0912}
.wa{display:flex;align-items:center;justify-content:center;min-height:44px;font-family:var(--display);font-size:.84rem;color:#7A1426;text-decoration:none}
.venue{font-size:12px;color:#8A5A2E}
.s-rsvp .disc{text-align:center;margin-top:10px}
/* depth + motion: layers move at different speeds while a scene scrolls (--p = scene top / viewport, set by JS) */
@property --in{syntax:'<length>';inherits:false;initial-value:0px}
.scene .art.bot{--in:48px;transform:translate3d(calc(var(--mx,0)*12px),calc(var(--p,0)*70px + var(--in)),0);transition:--in 1.2s var(--ease) .05s}
.scene .art.top{--in:-34px;transform:translate3d(calc(var(--mx,0)*-8px),calc(var(--p,0)*-44px + var(--in)),0);transition:--in 1.1s var(--ease)}
.scene.on .art{--in:0px}
.scene>.in{transform:translate3d(calc(var(--mx,0)*-4px),calc(var(--p,0)*-30px),0)}
.petals,.flies,.stars,.fws{transform:translate3d(0,calc(var(--p,0)*110px),0)}
.dz{transform:translate3d(calc(var(--mx,0)*var(--d)*6px),calc(var(--p,0)*var(--d)*26px),0)}
.cg{transform-box:view-box;transform-origin:0 0;animation:sway2 6s ease-in-out infinite alternate}.corner.r .cg{animation-delay:-3s}
@keyframes sway2{from{transform:rotate(-1.6deg)}to{transform:rotate(1.4deg)}}
.flyer{position:absolute;left:0;top:26%;z-index:2;pointer-events:none;animation:cross 16s linear infinite 2.5s;opacity:0}
.flyer span{display:block;width:26px;animation:bob2 1.3s ease-in-out infinite alternate}
.flyer .wing{transform-origin:20px 11px;animation:flap .2s ease-in-out infinite alternate}
@keyframes cross{0%{transform:translateX(-12vw);opacity:1}45%{transform:translateX(115vw);opacity:1}46%,100%{transform:translateX(115vw);opacity:0}}
@keyframes bob2{to{transform:translateY(-14px)}}
.s-family .flyer{top:30%;animation-delay:1s}
.rays{position:absolute;left:50%;top:-55vmax;width:130vmax;height:130vmax;margin-left:-65vmax;z-index:0;pointer-events:none;opacity:.55;
 background:repeating-conic-gradient(from 0deg,rgba(255,236,170,.55) 0 5deg,transparent 5deg 15deg);
 -webkit-mask-image:radial-gradient(closest-side,#000 20%,transparent 72%);mask-image:radial-gradient(closest-side,#000 20%,transparent 72%);animation:spin 80s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
.stars{position:absolute;inset:0 0 30% 0;z-index:0;pointer-events:none}
.stars i{position:absolute;width:2px;height:2px;border-radius:50%;background:#FFF6D8;animation:tw 2.2s ease-in-out infinite alternate}
.no-js .art{--in:0px}
@media (prefers-reduced-motion:reduce){.scene .art{--in:0px}}
/* AI art layers (RunPod FLUX-schnell + rembg cut-outs in img/art/) */
.deco{position:absolute;left:0;right:0;bottom:0}
.deco .dz{position:absolute}.deco .dz img{display:block;height:100%;width:auto;margin:0 auto}
.deco .dz.full img{width:100%;object-fit:cover;object-position:center bottom}
.deco .leaves{width:100%;height:100%;display:block}
.wdonly{display:none}
.swayb{transform-origin:50% 100%;animation:sway3 7s ease-in-out infinite alternate}@keyframes sway3{from{transform:rotate(-1.2deg)}to{transform:rotate(1.2deg)}}
.peck{transform-origin:60% 100%;animation:peck 6s ease-in-out infinite}
.bounce{transform-origin:50% 100%;animation:bnc .9s ease-in-out infinite alternate}@keyframes bnc{to{transform:translateY(-4%) rotate(-2deg)}}
.rock{transform-origin:50% 0;animation:rock 4s ease-in-out infinite alternate}
.flick{transform-origin:50% 100%;animation:flk 1.6s ease-in-out infinite alternate}@keyframes flk{50%{transform:scale(1.02,.98)}to{transform:scale(.99,1.03)}}
.diya:after{content:"";position:absolute;left:50%;top:-60%;width:120%;aspect-ratio:1;margin-left:-60%;border-radius:50%;background:radial-gradient(rgba(255,190,90,.55),transparent 65%);animation:tw 1.2s ease-in-out infinite alternate}
.fireglow{position:absolute;left:50%;bottom:20%;width:70%;aspect-ratio:1;margin-left:-35%;border-radius:50%;background:radial-gradient(rgba(255,150,40,.55),transparent 62%);animation:tw 1.1s ease-in-out infinite alternate}
.ember{position:absolute;bottom:45%;width:4px;height:4px;border-radius:50%;background:#FFC266;box-shadow:0 0 6px #FF8A1E;animation:rise2 2.6s linear infinite}
@keyframes rise2{from{transform:translateY(0);opacity:1}to{transform:translate(8px,-14svh);opacity:0}}
.toran-x{height:13svh;top:calc(max(8px,env(safe-area-inset-top)) + 80px);z-index:21;overflow:hidden}
.toran-x img{display:block;width:max(100%,560px);height:100%;object-fit:cover;object-position:center top;margin:0 auto}
.s-haldi .toran-x{height:14svh}
.dusk{position:absolute;left:19%;right:19%;top:14%;bottom:12%;border-radius:40% 40% 4px 4px/22% 22% 4px 4px;background:linear-gradient(#1D2C4F,#4A3A66 60%,#B0607A);overflow:hidden}
.dusk:after{content:"";position:absolute;inset:0;background-image:radial-gradient(1px 1px at 20% 30%,#FFF6D8,transparent),radial-gradient(1px 1px at 70% 20%,#FFF6D8,transparent),radial-gradient(1.5px 1.5px at 45% 55%,#FFF6D8,transparent),radial-gradient(1px 1px at 85% 60%,#FFF6D8,transparent),radial-gradient(1px 1px at 30% 75%,#FFF6D8,transparent)}
.arch{position:absolute;inset:0;width:100%;height:100%;object-fit:contain}
.lans{left:22%!important;right:22%!important;top:16%!important}
.lamp{width:clamp(34px,10vw,54px);height:auto;filter:grayscale(.55) brightness(.72);transition:filter .45s,transform .15s}
.lan[aria-pressed=true] .lamp{filter:brightness(1.15) drop-shadow(0 0 10px var(--c)) drop-shadow(0 0 22px var(--c))}
.lan:active .lamp{transform:scale(.94)}
.parrot{width:38px!important;bottom:9%!important}
.hang img{width:clamp(20px,6vw,32px);height:auto;filter:drop-shadow(0 0 8px var(--c)) drop-shadow(0 0 18px var(--c))}
.kalash{width:100%;height:100%;object-fit:contain}
.bird{width:40px!important}.bird img{width:100%;display:block;transform:scaleX(-1)}
.flyer span{width:34px!important}.flyer img{width:100%;display:block}
.corner{display:block}.corner img{display:block;width:100%;transform:scaleY(-1)}.corner.r img{transform:scale(-1,-1)}
.cg{display:block;transform-origin:0 0}.corner.r .cg{transform-origin:100% 0}
@media (min-width:960px){.wdonly{display:block}.phonly{display:none}}
/* review fixes (Dec 2) */
.fitw{transform-origin:50% 0;padding-bottom:12px;transition:transform .5s var(--ease),margin-bottom .5s var(--ease)}
.jharokha{max-width:470px!important;height:min(48svh,440px)!important}
.lans{left:21%!important;right:21%!important;top:15%!important}
.lamp{width:clamp(40px,12.5vw,66px)!important}
.labrow{display:flex;justify-content:center;gap:6px;margin-top:10px}
.gchip{flex:1;max-width:150px;min-height:48px;padding:6px 8px;border-radius:14px;border:1.5px solid #D8C49A;background:rgba(255,251,241,.92);color:var(--ink);display:flex;flex-direction:column;align-items:center;justify-content:center;line-height:1.2;transition:background .3s,border-color .3s,box-shadow .3s}
.gchip b{font-size:14px}.gchip small{font-size:12px;color:var(--ink-soft);margin-top:2px}
.gchip[aria-pressed=true]{background:var(--maroon);border-color:var(--maroon);color:#FFF3D6;box-shadow:0 0 0 3px color-mix(in srgb,var(--c) 45%,transparent)}
.gchip[aria-pressed=true] small{color:#F7DDBF}
.s-mehendi{padding-top:calc(var(--top) + 17svh)!important}
.hang{top:calc(max(8px,env(safe-area-inset-top)) + 30px)!important}
.hang img{width:clamp(24px,7vw,38px)!important}
#book1{margin-top:12px}
@media (max-height:620px){.gchip small{display:none}.gchip{min-height:44px}.jharokha{height:40svh!important}.s-mehendi{padding-top:calc(var(--top) + 12svh)!important}}
.scene .deco{height:var(--band)!important}
.s-phere{--band:23svh}.s-reception{--band:22svh}.deco .taj img{object-position:center 60%;-webkit-mask-image:linear-gradient(transparent,#000 18%);mask-image:linear-gradient(transparent,#000 18%)}.s-family{--band:22svh}.s-faq{--band:18svh}
.hang img{width:clamp(22px,6vw,34px)!important}
@media (max-height:820px){.s-invite{--band:33svh}}
@media (max-height:620px){.s-invite{--band:30svh}.s-phere{--band:19svh}}
/* review fixes 2 (Dec 2) */
.scene>.in{z-index:24}
.taphint{display:flex;align-items:center;justify-content:center;gap:6px;margin-top:8px;font-family:var(--display);font-size:13px;color:var(--maroon);transition:opacity .4s,transform .4s}
.taphint svg{width:20px;height:20px;animation:tap 1.2s ease-in-out infinite}
@keyframes tap{50%{transform:translateY(-4px) scale(.92)}}
.taphint.done{opacity:0;transform:translateY(-4px);pointer-events:none}
.lans.hint .lan .lamp{animation:invite 1.6s ease-in-out infinite}
.lans.hint .lan:nth-child(2) .lamp{animation-delay:.25s}.lans.hint .lan:nth-child(3) .lamp{animation-delay:.5s}
@keyframes invite{50%{filter:grayscale(0) brightness(1.08) drop-shadow(0 0 10px var(--c)) drop-shadow(0 0 18px var(--c))}}
.lans.hint .lan:first-child:after{content:"";position:absolute;left:50%;bottom:-2px;width:46px;height:46px;margin-left:-23px;border-radius:50%;border:2px solid rgba(255,230,170,.9);animation:ring 1.6s ease-out infinite;pointer-events:none}
@keyframes ring{from{transform:scale(.5);opacity:1}to{transform:scale(1.5);opacity:0}}
.lan{position:relative}
.flap{display:block;aspect-ratio:150/139;background:url(img/art/bird-sprite.webp) 0 0/300% 100% no-repeat}
.flyer .flap{animation:flapS .26s steps(1) infinite}
@keyframes flapS{0%{background-position:0 0}50%{background-position:50% 0}}
@keyframes perchpos{to{background-position:100% 0}}
.bird{width:44px!important}
.bird.flap{animation:fly 3.4s cubic-bezier(.35,.1,.3,1) both 1.2s,flapS .26s steps(1) 13 1.2s,perchpos .01s 4.6s forwards}
.perch{position:relative;display:inline-block}
.pbird{position:absolute;left:50%;bottom:58%;width:34px;margin-left:-31px;opacity:0;pointer-events:none}
.pbird{background-position:100% 0}
.s-family.here .pbird{animation:showp .2s 4.3s forwards}@keyframes showp{to{opacity:1}}
.famfly{position:absolute;left:0;top:0;width:34px;z-index:25;opacity:0;pointer-events:none}
.s-family.here .famfly{animation:famfly 4s cubic-bezier(.4,.05,.3,1) .3s both,flapS .26s steps(1) .3s 15}
@keyframes famfly{0%{opacity:1;transform:translate(-50px,42svh)}38%{transform:translate(calc(100vw - 30px),14svh)}52%{transform:translate(calc(100vw - 90px),9svh) scaleX(-1)}
 78%{transform:translate(calc(var(--tx) + 40px),calc(var(--ty) - 30px)) scaleX(-1)}97%{opacity:1;transform:translate(var(--tx),var(--ty))}100%{opacity:0;transform:translate(var(--tx),var(--ty))}}
@keyframes perchin{0%{opacity:1;transform:translate(-80vw,-16svh) scale(.85)}40%{transform:translate(38vw,-30svh) scale(1)}55%{transform:translate(52vw,-22svh) scaleX(-1)}70%{transform:translate(30vw,-14svh) scaleX(-1)}82%{transform:translate(12vw,-8svh)}100%{opacity:1;transform:none}}
.doc img{flex:none;width:42px;height:42px;border-radius:50%;object-fit:cover;object-position:50% 20%;box-shadow:0 0 0 2px #C9A15A,0 0 12px rgba(255,210,122,.35)}
.s-reception.on .doc{animation:lightup .8s var(--ease) both}
.s-reception.on .doc:nth-child(1){animation-delay:0.35s}.s-reception.on .doc:nth-child(2){animation-delay:0.47s}.s-reception.on .doc:nth-child(3){animation-delay:0.59s}.s-reception.on .doc:nth-child(4){animation-delay:0.71s}.s-reception.on .doc:nth-child(5){animation-delay:0.83s}.s-reception.on .doc:nth-child(6){animation-delay:0.95s}
@keyframes lightup{from{box-shadow:0 0 0 rgba(255,210,122,0);border-color:rgba(255,214,150,.25)}50%{box-shadow:0 0 22px rgba(255,210,122,.45);border-color:#FFD27A}to{box-shadow:0 0 0 rgba(255,210,122,0)}}
.press2{margin-top:12px;padding:10px 10px 12px;border-radius:14px;border:1px solid #C9A15A;background:linear-gradient(180deg,rgba(255,224,160,.14),rgba(255,224,160,.04));position:relative;overflow:hidden}
.press2:after{content:"";position:absolute;top:0;bottom:0;width:40%;left:-50%;background:linear-gradient(90deg,transparent,rgba(255,240,200,.25),transparent);transform:skewX(-20deg)}
.s-reception.on .press2:after{animation:shine 2.4s ease-in-out 1.2s 2}
@keyframes shine{to{left:130%}}
.pk{font-family:var(--display);font-size:12px;letter-spacing:.22em;text-transform:uppercase;color:#FFD18A;margin-bottom:8px}
.plogos{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}
.plogos span{background:#FFFDF6;border-radius:8px;height:34px;display:flex;align-items:center;justify-content:center;padding:3px 6px}
.plogos img{max-height:100%;max-width:100%;object-fit:contain}
@media (min-width:960px){.plogos{grid-template-columns:repeat(6,1fr)}.plogos span{height:40px}}
@media (max-height:620px){.press2{display:none}}
@media (max-width:360px){.docs{gap:5px}.doc{padding:5px 6px;gap:6px;font-size:11px}.doc b{font-size:11.5px}.doc img,.doc i{width:30px;height:30px}.doc>div{min-width:0;overflow-wrap:anywhere}}
.docs{grid-template-columns:repeat(2,minmax(0,1fr))}
@media (min-width:960px){.s-reception{--band:32svh}.deco .taj img{object-position:center 38%}.docs{grid-template-columns:repeat(3,minmax(0,1fr))}}
/* Pranamika edits (Dec 2) */
.tri span{display:block}.tri .t1{color:#075330}.tri .t2{color:#17766B}.tri .t3{color:#9A6A1C}
.gchip b{font-family:var(--display);font-weight:400;font-size:15px}.gchip small{font-family:var(--body);font-weight:400;font-size:12.5px;color:var(--ink)}
.gchip[aria-pressed=true] small{color:#FFF3D6}
.doc>div{line-height:1.3}
.clinics2{margin-top:12px}.cgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
.cgrid figure{margin:0;border-radius:10px;overflow:hidden;background:rgba(255,255,255,.06);border:1px solid rgba(255,214,150,.25)}
.cgrid img{display:block;width:100%;aspect-ratio:3/2;object-fit:cover}
.cgrid figcaption{font-size:11.5px;color:#F2DCC6;padding:4px 6px;text-align:left}
@media (min-width:960px){.cgrid{grid-template-columns:repeat(4,minmax(0,1fr))}}
@media (max-height:700px){.cgrid figcaption{display:none}.cgrid img{aspect-ratio:2/1}}
.otp label{margin-top:8px}.otpw{display:flex;gap:8px;align-items:center}.otpw input{letter-spacing:.3em}
.resend{min-height:44px;padding:0 12px;border:1px solid #D4A24C;border-radius:999px;background:none;color:#7A1426;font-family:var(--display);font-size:12px}
.thanks{text-align:center;padding:8px 4px}.thanks h2{font-size:clamp(1.5rem,6vw,2rem);margin:4px 0 8px}.thanks p{font-size:.92rem;color:#5A2A1A}
.nums{display:flex;flex-direction:column;gap:8px;margin-top:12px}
.nums a,.nums span{display:block;padding:10px 12px;border:1px dashed #D4A24C;border-radius:10px;font-family:var(--display);color:#7A1426;text-decoration:none}
.card.sent form,.card.sent .wa,.card.sent .summary,.card.sent>h2,.card.sent .for,.card.sent>.kick,.card.sent .venue{display:none!important}
.steps li:nth-child(4) span.d{display:block!important}
/* fit: small phones */
@media (max-height:720px){:root{--top:calc(env(safe-area-inset-top) + 90px)}
 h1,h2{font-size:clamp(1.4rem,6vw,2.1rem)}.help div{padding:8px 12px}.help p{font-size:.82rem}.press,.venue,.for{display:none}
 .steps{gap:4px}.steps li{padding:5px 10px}.steps li:before{width:22px;height:22px}.card{padding:16px 16px 10px}}
@media (max-height:820px){.s-invite{--band:34svh}.garden{height:36svh}.jharokha{height:37svh}.s-pick{--band:8svh}.s-pick .base{height:9svh}}
@media (max-height:620px){:root{--top:calc(env(safe-area-inset-top) + 86px)}
 .kal{width:46px;height:50px}.s-date .cap,.s-date .q h3{display:none}.s-date{--band:9svh}.s-date .q{margin-top:8px}.go{margin-top:10px}
 .jharokha{height:38svh!important}.s-phere{--band:11svh}.fire{height:12svh}.s-reception{--band:12svh}.palace{height:13svh}
 h1,h2{font-size:clamp(1.3rem,5.8vw,1.8rem);margin:5px 0}.cap{font-size:.86rem}
 .s-haldi .cap,.s-mehendi .cap,.s-sangeet .cap,.s-phere .cap,.s-pick .cap,.s-invite .cap,.s-family .cap{display:none}
 .help{gap:6px;margin-top:8px}.help div{padding:6px 11px}.help b{font-size:.88rem}.help p{font-size:.78rem;line-height:1.35}
 .lan small{display:none}.actions{margin-top:8px;gap:6px}
 .steps{gap:3px;margin-top:6px}.steps li{font-size:.84rem;padding:3px 10px}.addon{margin-top:6px}
 .docs{gap:6px;margin-top:8px}.doc{padding:5px 7px}.faq details{padding:8px 2px}
 .kick,.s-rsvp .disc{display:none}.card h2{font-size:1.45rem}.summary{font-size:.74rem;padding:4px 8px}.check{min-height:40px}
 .s-date,.s-haldi,.s-mehendi,.s-sangeet{padding-top:calc(var(--top) + 4svh)}.s-family{--band:17svh}.s-family .base{height:17svh}.s-faq{--band:12svh}.s-faq .base{height:13svh}}
@media (orientation:landscape) and (max-height:500px){html{scroll-snap-type:none}.scene{height:auto;min-height:100svh}.scene>.in{max-height:none;overflow:visible}.film,.film-lbl{display:none}.art.bot{position:relative;margin-top:16px}}
@media (hover:hover){.chip:hover{border-color:var(--gold)}.btn:hover{filter:brightness(1.04)}}
.wd{display:none}
@media (min-width:960px){
 :root{--pw:96px;--top:112px}
 .frame,.bar{width:min(100vw,1280px)}main{max-width:1280px;box-shadow:0 0 60px rgba(60,30,10,.18)}
 body,html{background:#3A2414 radial-gradient(80% 60% at 50% 0%,#5A3A22,#2A170C)}
 .corner{width:300px}.ph{display:none}.wd{display:block}
 .logo img{height:46px}.film{top:72px;width:min(640px,calc(100vw - 2*var(--pw) - 40px))}.film-lbl{top:81px}
 .scene>.in{max-width:780px}
 h1,h2{font-size:clamp(2.2rem,3.4vw,3.2rem)}.cap{max-width:52ch;font-size:1.08rem}
 .help{grid-template-columns:repeat(3,1fr);gap:14px;margin-top:20px}.help div{padding:16px 18px}
 .s-family .help{grid-template-columns:repeat(2,1fr);max-width:640px;margin-left:auto;margin-right:auto}
 .docs{grid-template-columns:repeat(3,1fr);gap:10px}.doc{padding:10px 12px;font-size:13px}.doc b{font-size:14px}.doc i{width:42px;height:42px}
 .steps{grid-template-columns:1fr 1fr;gap:8px}.steps li:last-child{grid-column:1/-1;max-width:50%;justify-self:center;width:100%}
 .faq{max-width:640px;margin-left:auto;margin-right:auto}
 .s-rsvp .in{max-width:560px}.card{padding:26px 30px 18px}
 .jharokha{max-width:460px}.lan b{font-size:15px}.lan small{font-size:12.5px}
 .hang{padding:0 160px}.hang svg{width:34px}
 .chip{padding:0 20px}.q{margin-top:18px}
 .s-invite .in{max-width:820px}
}
@media (min-width:960px) and (max-height:820px){:root{--top:104px}h1,h2{font-size:clamp(2rem,3vw,2.7rem)}.help div{padding:12px 16px}.steps li span.d{display:none}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*:before,*:after{animation:none!important;transition:none!important}}
'''

def scene(cls, sid, chap, inner, art='', extra_attr='', frame='thin'):
    return f'<section class="scene {cls}" id="{sid}" data-chap="{chap}" data-frame="{frame}"{extra_attr}>{art}<div class="in"><div class="fitw">{inner}</div></div></section>\n'

DISC = 'Information, not a diagnosis. Drips and medicines only after a doctor\'s assessment. No result is guaranteed.'
SCENES = ''.join([
 scene('s-invite', 'invite', 'The invite', f'''<div class="kal line"><img class="kalash" src="img/art/kalash.webp" alt="" decoding="async"><span class="bird flap" aria-hidden="true"></span></div>
<span class="chap line">You're invited</span>
<h1 class="line tri"><span class="t1">Months of planning.</span> <span class="t2">A week of functions.</span> <span class="t3">Every photo, every night.</span></h1>
<p class="cap line">And before all of it: the fittings, the shopping, the running around, and everyone expecting you to look perfect in every photo.</p>''', FLY + DECO('42svh', P('hills','left:0;right:0;bottom:20%;height:42%',-.6,'full',False) + P('jaali','left:0;right:0;bottom:11%;height:13%',.2,'full',False)
 + P('tree','left:-6%;bottom:12%;height:82%',.3,'',False,'swayb') + P('tree','right:-4%;bottom:12%;height:74%',.3,'wdonly',True,'swayb')
 + P('peacock','right:10%;bottom:16%;height:50%',.4,'',False,'peck') + P('shrub','right:-7%;bottom:4%;height:42%',.7,'phonly',False)
 + P('shrub','left:22%;bottom:4%;height:34%',.7,'wdonly') + '<div class="dz" style="--d:1;left:0;right:0;bottom:0;height:17%">' + LEAVES + '</div>'), frame='full'),
 scene('s-pick', 'plan', 'Lanterns', f'''<span class="chap line">Your wedding week</span>
<h2 class="line">What do you need most <em>for the big week?</em></h2>
<p class="cap line">Tap as many as you like. Your plan builds around all of them.</p>
<div class="line">{JHAROKHA}</div>
<div class="actions line"><button class="all" type="button" id="all" aria-pressed="false">Light all three</button><a class="btn" href="#date" id="next1">Next: the date &darr;</a></div>''', widen(base(80), 'base'), frame='full'),
 scene('s-date', 'date', 'The date', '''<span class="chap line">The date</span>
<h2 class="line">When is the wedding, <em>and what's your role?</em></h2>
<p class="cap line">This times your plan to your date and fits it to what the week asks of you.</p>
<div class="q line"><h3>When is the wedding?</h3><div class="chips" role="group" aria-label="Weeks to the wedding" data-q="when">
<button class="chip" type="button" data-v="lt4" aria-pressed="false">Under 4 weeks</button><button class="chip" type="button" data-v="1to3" aria-pressed="false">1 to 3 months</button><button class="chip" type="button" data-v="3plus" aria-pressed="false">3+ months</button></div></div>
<div class="q line"><h3>Your role at the wedding</h3><div class="chips" role="group" aria-label="Your role at the wedding" data-q="who">
<button class="chip" type="button" data-v="Bride" aria-pressed="false">Bride</button><button class="chip" type="button" data-v="Groom" aria-pressed="false">Groom</button><button class="chip" type="button" data-v="Parent" aria-pressed="false">Parent of the couple</button><button class="chip" type="button" data-v="Family" aria-pressed="false">Sibling or friend</button></div></div>
<a class="btn go line" href="#haldi" id="see">Show my wedding plan &darr;</a>''', TORAN + widen(base(90, False), 'base') + DECO('13svh', ''.join(P('diya', f'left:{x}%;bottom:42%;height:34%', .4, 'diya') for x in (8, 27, 46, 65, 84))), frame='full'),
 scene('s-haldi', 'haldi', 'Haldi', '''<span class="chap line">Haldi &middot; Glow</span>
<h2 class="line">Skin that's ready <em>before the haldi.</em></h2>
<p class="cap line">Glow comes from systems that run well on the inside: the right lifestyle, diet and sleep. Collagen rebuilds the surface, but what drives it runs deep, and each process depends on the others.</p>
<div class="help line"><div><b>Check</b><p>Iron, B12 and vitamin D, which show up in skin and hair.</p></div>
<div><b>Basics</b><p>Sleep before midnight, 3 litres of water, protein matched to your diet.</p></div>
<div><b>Therapies</b><p>Glow On The Go &middot; De-Tan &amp; De-Pigment. Your doctor decides what fits after your checks.</p></div></div>''',
  '<div class="rays" aria-hidden="true"></div>' + TORAN + '<div class="petals" data-kind="marigold"></div>' + widen(base(100, False), 'base') + DECO('12svh', P('urli','left:4%;bottom:26%;height:52%',.4) + P('urli','left:50%;margin-left:-14%;bottom:30%;height:44%',.4) + P('urli','right:4%;bottom:26%;height:52%',.4)), ' data-goal="glow"'),
 scene('s-mehendi dark', 'mehendi', 'Mehendi', '''<span class="chap line">Mehendi &middot; Energy</span>
<h2 class="line">Long days, late nights. <em>Keep your energy up.</em></h2>
<p class="cap line">Mehendi, rehearsals, family dinners, early starts. The plan runs in the weeks before, so you walk into the functions with energy to spare.</p>
<div class="help line"><div><b>Check</b><p>Iron and ferritin, B12, vitamin D and thyroid, the usual reasons for running on empty.</p></div>
<div><b>Basics</b><p>About 3 litres of water through the day, a steady bedtime in the weeks before, light dinners.</p></div>
<div><b>Therapies</b><p>Energy &amp; Recover &middot; Fatigue Fighter &middot; ALIV Myers' Cocktail. Your doctor picks what fits after your checks.</p></div></div>''',
  NIGHT_LANTERNS + '<div class="flies"></div>' + widen(HENNA, 'henna'), ' data-goal="energy"'),
 scene('s-sangeet dark', 'sangeet', 'Sangeet', '''<span class="chap line">Sangeet &middot; Weight management</span>
<h2 class="line">Own the dance floor. <em>Feel confident in every outfit.</em></h2>
<p class="cap line">Weight management done steadily, measured in inches and energy, with checks before anything is added.</p>
<div class="help line"><div><b>Check</b><p>Diabetes precursors (HbA1c, fasting sugar), insulin resistance, thyroid and body composition.</p></div>
<div><b>Basics</b><p>Zone 2 cardio, a 16:8 eating window, a calorie deficit with more fibre and protein, about 3 L of water, 7,000 to 10,000 steps set to your body composition, breathing exercises.</p></div>
<div><b>Therapies</b><p>Weight &amp; Metabolism Support, only if your doctor advises it after the checks.</p></div></div>
<p class="sub line" id="wtNote" hidden>With under 4 weeks to go, we'll focus on energy, glow and feeling good. Real weight change takes longer.</p>''',
  lights(cls='ph') + lights(1200, 'wd') + '<div class="petals" data-kind="confetti"></div>' + widen(base(110, False), 'base') + DECO('13svh', P('dhol','left:50%;margin-left:-15%;bottom:22%;height:70%',.4,'',True,'bounce')), ' data-goal="weight"'),
 scene('s-phere dark', 'steps', 'Saat phere', '''<span class="chap line">Saat phere &middot; Your plan</span>
<h2 class="line">Seven steps, <em>timed to your date.</em></h2>
<p class="cap line" id="planFor">Pick your goals and the date above, and this becomes your plan.</p>
<ol class="steps line" id="stepList"></ol><div class="addon line" id="addon"></div>''', widen(FIRE2, 'fire') + DECO('24svh', '<div class="fireglow"></div>' + P('havan','left:50%;margin-left:-18%;bottom:10%;height:78%',.3,'',True,'flick') + ''.join(f'<i class="ember" style="left:{40+k*2.6}%;animation-delay:-{k*.37:.2f}s"></i>' for k in range(8)))),
 scene('s-family', 'family', 'Family', '''<span class="chap line">The family</span>
<h2 class="line">Getting ready together? <em>Bring the who<span class="perch">l<span class="pbird flap" aria-hidden="true"></span></span>e family.</em></h2>
<p class="cap line">Parents, siblings, the bridal party: everyone is on their feet for weeks.</p>
<div class="help line"><div><b>A plan for each person</b><p>Everyone gets their own checks and their own plan, because each body needs something different.</p></div>
<div><b>Book together</b><p>Visits planned together for the family or the bridal party. [Group package to confirm]</p></div></div>''', '<span class="famfly flap" id="famfly" aria-hidden="true"></span>' + widen(base(150, True), 'base') + DECO('22svh', P('jhula','left:50%;margin-left:-13%;bottom:22%;height:76%',.3,'',True,'rock') + P('tulsi','left:6%;bottom:20%;height:52%',.5) + P('tulsi','right:6%;bottom:20%;height:46%',.5,'wdonly'))),
 scene('s-reception dark', 'aliv', 'Reception', '''<span class="chap line">Reception &middot; Who's looking after you</span>
<h2 class="line">Doctors first. <em>Then the drips.</em></h2>
<p class="cap line">ALIV Regenerative Wellness: super-specialised doctors, ICU-trained nurses, clinics in Pune and Mumbai.</p>
<div class="docs line">''' + ''.join(FAN_DOC(n, r, ph) for n, r, ph in [('Dr. Sunita Tandulwadkar', 'Medical Director &amp; Founder', 'Dr-Sunita'), ('Dr. Rajesh Tandulwadkar', 'Medical Director', 'Dr-Rajesh'), ('Rishi Tandulwadkar', 'Founder &amp; CEO', 'rishi'), ('Dr. Samta Singhania', '', 'Dr-Samta'), ('Dr. Sattyasheel Naik', '', 'Dr-Sattyasheel-Naik'), ('[Skin lead]', '[To confirm]', '')]) + '''</div>
<div class="clinics2 line"><p class="pk">Our clinics</p><div class="cgrid">''' + ''.join(f'<figure><img src="img/clinic/{f}.webp" alt="{a}" loading="lazy" decoding="async"><figcaption>{c}</figcaption></figure>' for f, a, c in [('pune-3','IV lounge, ALIV Pune','Pune &middot; IV lounge'),('pune-5','Consultation room, ALIV Pune','Pune &middot; Consultation'),('mumbai-1','Reception, ALIV Mumbai','Mumbai &middot; Reception'),('mumbai-2','ALIV Mumbai','Mumbai &middot; Lounge')]) + '''</div></div>''', '<div class="stars" aria-hidden="true"></div>' + FIREWORKS + DECO('22svh', P('taj','left:0;right:0;bottom:0;height:100%',.2,'full taj'))),
 scene('s-faq', 'faq', 'Questions', f'''<span class="chap line">Before you RSVP</span>
<h2 class="line">The questions <em>everyone asks.</em></h2>
<div class="faq line"><details><summary>Am I too late to start?</summary><p>Usually not. Checks, basics and energy support can start any time. Glow and weight need more weeks to show, and your doctor will tell you honestly what fits the time you have.</p></details>
<details><summary>The wedding is in 4 weeks. Can I still start?</summary><p>Yes. We focus on what can change in four weeks, like energy, hydration and the basics, and tell you plainly what needs longer.</p></details>
<details><summary>Can the groom or family join?</summary><p>Yes. Tell us who is coming and we'll plan visits together.</p></details>
<details><summary>Is it safe right before the wedding?</summary><p>Every protocol is built around your body: what your checks show it is missing and which areas need support. Doctors and a trained medical team plan it, review it every week, monitor every drip and ask how you feel after each session.</p></details></div>
<p class="disc line">{DISC}</p>''', widen(base(150, True), 'base') + DECO('18svh', P('chhatri','left:50%;margin-left:-12%;bottom:24%;height:74%',.3) + P('shrub','right:-4%;bottom:10%;height:52%',.6))),
 scene('s-rsvp', 'rsvp', 'RSVP', f'''<div class="card line"><p class="kick">Shubh Vivah &middot; RSVP</p><h2>You're invited</h2>
<p class="for">to a shaadi-prep consultation with ALIV's doctors</p><p class="summary" id="sum">Goals and date from above appear here.</p>
<form method="post" class="lead-form" id="fm" novalidate>
<input type="hidden" name="source" value="lp-shaadi"><input type="hidden" name="form_position" value="rsvp">
<input type="hidden" name="interest" id="hInterest" value=""><input type="hidden" name="readiness" id="hPlan" value="">
<input type="hidden" name="goal" id="hGoal" value=""><input type="hidden" name="utm_source" value=""><input type="hidden" name="utm_campaign" value=""><input type="hidden" name="utm_content" value="">
<div class="row"><div><label for="n">Name</label><input id="n" name="name" type="text" autocomplete="name" required maxlength="80" placeholder="Your name"></div><div><label for="p">Phone</label><input id="p" name="phone" type="tel" autocomplete="tel" inputmode="numeric" required maxlength="10" placeholder="10-digit mobile"></div></div>
<div class="otp" id="otpRow" hidden><label for="otp">Enter the code we sent to your phone</label><div class="otpw"><input id="otp" name="otp" inputmode="numeric" maxlength="6" autocomplete="one-time-code" placeholder="6-digit code"><button type="button" class="resend" id="resend">Resend</button></div></div>
<input type="hidden" name="phone_verified" id="hVer" value="no">
<div class="row"><div><label for="d">Wedding date</label><input id="d" name="wedding_date" type="date"></div><div><label for="c">City</label><select id="c" name="city"><option>Pune</option><option>Mumbai</option><option>Other</option></select></div></div>
<label class="check"><input type="checkbox" name="group" value="yes"> I'm booking for more than one person</label>
<div class="alert" hidden></div><button class="btn" type="submit" id="sendBtn">Accept the invitation</button></form>
<div class="thanks" id="thanks" hidden><p class="kick">Invitation accepted</p><h2>Thank you<span id="tyName"></span></h2><p>Our team will call you shortly. Please keep an eye out for a call from one of these numbers:</p><p class="nums"><a href="tel:+917719988811">Pune &middot; +91 77199 88811</a><span>Mumbai &middot; [number to confirm]</span></p></div>
<a class="wa" href="https://wa.me/917719988811?text=Hi%20ALIV%2C%20I%27d%20like%20a%20shaadi%20plan." target="_blank" rel="noopener">Prefer WhatsApp? Message us &rarr;</a>
<p class="venue">Venue: ALIV, Bund Garden Rd, Pune &middot; Linking Rd, Khar West, Mumbai</p></div>
<p class="disc line">{DISC}</p>''', widen(base(70), 'base')),
])

JS = r'''
(function(){
 var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return [].slice.call((r||document).querySelectorAll(s))};
 var q=new URLSearchParams(location.search),S={goals:{},when:'',who:''},RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
 function track(n,d){try{if(window.gtag)gtag('event',n,d||{});if(window.fbq)fbq('trackCustom',n,d||{});}catch(x){}}
 var NAMES={energy:'Energy',glow:'Glow',weight:'Weight management'};
 var frame=$('#frame');requestAnimationFrame(function(){requestAnimationFrame(function(){frame.classList.remove('pre')})});
 var all=$$('.scene'),scenes=all,film=$('#film'),lbl=$('#filmLbl'),ticks=[];
 function buildFilm(){scenes=all.filter(function(s){return !s.classList.contains('off')});film.innerHTML='';
  scenes.forEach(function(){var i=document.createElement('i');i.appendChild(document.createElement('b'));film.appendChild(i)});ticks=$$('#film i b')}
 buildFilm();
 function onScroll(){var vh=innerHeight,cur=0;scenes.forEach(function(s,i){var r=s.getBoundingClientRect(),p=Math.min(1,Math.max(0,(vh-r.top)/vh));
  ticks[i].style.setProperty('--p',p.toFixed(3));if(r.top<vh*.6)cur=i});
  var c=scenes[cur];lbl.textContent=(cur+1)+' / '+scenes.length+' · '+c.dataset.chap;
  if(!RM){scenes.forEach(function(s){var r=s.getBoundingClientRect();if(r.bottom>-vh*.2&&r.top<vh*1.2)s.style.setProperty('--p',(r.top/vh).toFixed(3))});frame.style.setProperty('--sy',(-(scrollY*.22)%56).toFixed(1)+'px')}
  all.forEach(function(x){if(x===c&&!x.classList.contains('here')&&x.id==='family'){var pb=x.querySelector('.pbird'),ff=x.querySelector('.famfly');if(pb&&ff){var a=pb.getBoundingClientRect(),z=x.getBoundingClientRect();ff.style.setProperty('--tx',(a.left-z.left)+'px');ff.style.setProperty('--ty',(a.top-z.top)+'px')}}x.classList.toggle('here',x===c)});
  frame.classList.toggle('thin',c.dataset.frame==='thin');document.body.classList.toggle('on-dark',c.classList.contains('dark'))}
 var tick=0;addEventListener('scroll',function(){if(!tick){tick=1;requestAnimationFrame(function(){tick=0;onScroll()})}},{passive:true});
 if(!RM&&matchMedia('(hover:hover) and (pointer:fine)').matches){var pm=0;addEventListener('pointermove',function(e){if(pm)return;pm=1;requestAnimationFrame(function(){pm=0;document.documentElement.style.setProperty('--mx',((e.clientX/innerWidth)*2-1).toFixed(3))})},{passive:true})}
addEventListener('resize',onScroll);onScroll();
 var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('on');track('scene_view',{scene:e.target.dataset.chap});io.unobserve(e.target)}})},{threshold:.25});
 var vis=new IntersectionObserver(function(es){es.forEach(function(e){e.target.classList.toggle('vis',e.isIntersecting)})});
 all.forEach(function(s){io.observe(s);vis.observe(s)});
 /* petals (haldi marigold) + confetti (sangeet) + fireflies (mehendi) */
 if(!RM){$$('.petals').forEach(function(p){var conf=p.dataset.kind==='confetti',cols=conf?['#FFD36B','#FF6FA0','#9FE3D6','#B9A2FF']:['#F3A83B','#F07A2B','#F9C74F'];
  for(var i=0;i<(conf?22:16);i++){var e=document.createElement('i');e.style.left=(Math.random()*100)+'%';e.style.animationDuration=(6+Math.random()*7)+'s';e.style.animationDelay=(-Math.random()*12)+'s';e.style.background=cols[i%cols.length];e.style.scale=String([.7,1,1,1.7][i%4]);if(conf){e.style.width='6px';e.style.height='10px';e.style.borderRadius='2px'}p.appendChild(e)}});
  $$('.stars').forEach(function(f){for(var i=0;i<40;i++){var e=document.createElement('i');e.style.left=(Math.random()*100)+'%';e.style.top=(Math.random()*100)+'%';e.style.animationDelay=(-Math.random()*3)+'s';e.style.opacity=(.3+Math.random()*.7).toFixed(2);f.appendChild(e)}});
  $$('.flies').forEach(function(f){for(var i=0;i<14;i++){var e=document.createElement('i');e.style.left=(8+Math.random()*84)+'%';e.style.top=(10+Math.random()*80)+'%';e.style.animationDelay=(-Math.random()*6)+'s';e.style.animationDuration=(4+Math.random()*4)+'s';f.appendChild(e)}})}
 /* goals = lanterns */
 var goalBtns=$$('.goal'),parrot=$('#parrot');
 function hop(btn){if(!parrot||!btn)return;var j=parrot.parentNode.getBoundingClientRect(),b=btn.getBoundingClientRect();if(!j.width)return;parrot.style.transform='translateX('+(b.left+b.width/2-j.left-14)+'px)'}
 function setGoal(g,on){S.goals[g]=on;goalBtns.forEach(function(b){if(b.dataset.goal===g)b.setAttribute('aria-pressed',on)})}
 goalBtns.forEach(function(b){b.addEventListener('click',function(){setGoal(b.dataset.goal,!S.goals[b.dataset.goal]);hop($('.lan[data-goal="'+b.dataset.goal+'"]'));track('shaadi_goal',{goal:b.dataset.goal,on:!!S.goals[b.dataset.goal]});render()})});
 $('#all').addEventListener('click',function(){var v=!(S.goals.glow&&S.goals.energy&&S.goals.weight);['glow','energy','weight'].forEach(function(g){setGoal(g,v)});hop(goalBtns[1]);track('shaadi_goal',{goal:'all',on:v});render()});
 requestAnimationFrame(function(){hop(goalBtns[0])});
 $$('.chips').forEach(function(grp){$$('.chip',grp).forEach(function(c){c.addEventListener('click',function(){
  $$('.chip',grp).forEach(function(x){x.setAttribute('aria-pressed',x===c)});S[grp.dataset.q]=c.dataset.v;track('shaadi_'+grp.dataset.q,{v:c.dataset.v});render()})})});
 $('#addon').addEventListener('click',function(e){var b=e.target.closest('[data-add]');if(!b)return;setGoal(b.dataset.add,true);track('shaadi_goal',{goal:b.dataset.add,on:true,from:'plan'});render()});
 ['glow','energy','weight'].forEach(function(g){if(q.get('goal')===g||q.get('goal')==='all')setGoal(g,true)});
 if(q.get('who')){var w=$('.chips[data-q=who] .chip[data-v="'+q.get('who')+'"]');if(w)w.click()}
 var WEEKS={lt4:'under 4 weeks','1to3':'1 to 3 months','3plus':'3+ months'};
 function plan(){var g=Object.keys(S.goals).filter(function(k){return S.goals[k]}),w=S.when||'1to3',short=w==='lt4';
  var t=[short?'This week':'Week 1',short?'Day 1':'Week 1','From day 1','Weekly','Every week','Before the functions','After the wedding'];
  var ses=[];if(S.goals.glow)ses.push('Glow On The Go weekly'+(short?' (results usually need 6 to 8 weeks)':' for 6 to 8 weeks'));
  if(S.goals.energy)ses.push('energy drips as your doctor advises');if(S.goals.weight)ses.push('Weight &amp; Metabolism Support on the schedule your doctor sets');
  return [['Doctor consult and checks','Bloods matched to '+(g.length?g.map(function(x){return NAMES[x].toLowerCase()}).join(', '):'your goals')+'.'],
   ['Your written plan','One plan for everything you picked, not '+(g.length||'three')+' separate ones.'],
   ['Basics, every day','Sleep, water, protein'+(S.goals.weight?', zone 2 cardio':'')+'. The part that makes everything else work.'],
   ['Sessions',(ses.length?ses.join('; '):'the sessions your doctor advises')+'.'],
   ['Monitoring','Checks on every drip and a weekly review of how you feel. The plan adjusts to you.'],
   ['Final session','Timed with your doctor so you feel your best at the first function.'],
   ['Review and maintenance','A review once the wedding is over, and a maintenance plan if you want to keep going.']].map(function(s,i){return {when:t[i],t:s[0],p:s[1]}})}
 function render(){var g=Object.keys(S.goals).filter(function(k){return S.goals[k]});
  $$('.scene[data-goal]').forEach(function(s){s.classList.toggle('off',g.length>0&&!S.goals[s.dataset.goal])});buildFilm();onScroll();
  if(g.length){var lh=$('#lans');if(lh)lh.classList.remove('hint');var th=$('#taphint');if(th)th.classList.add('done')}
  var a=$('#all'),three=g.length===3;a.setAttribute('aria-pressed',three);a.textContent=three?'All three lit':'Light all three';
  var miss=['glow','energy','weight'].filter(function(k){return g.length&&!S.goals[k]});
  $('#addon').innerHTML=miss.map(function(k){return '<button type="button" data-add="'+k+'">+ Add '+NAMES[k].toLowerCase()+'</button>'}).join('');
  $('#wtNote').hidden=!(S.when==='lt4');
  $('#stepList').innerHTML=plan().map(function(s){return '<li><div><span class="when">'+s.when+'</span><b>'+s.t+'</b><span class="d">'+s.p+'</span></div></li>'}).join('');
  var who=S.who?S.who+', ':'',sumTxt=who+(g.length?g.map(function(x){return NAMES[x]}).join(' + '):'No goals picked yet')+(S.when?', wedding in '+WEEKS[S.when]:'');
  $('#planFor').textContent=g.length?'Your plan for '+g.map(function(x){return NAMES[x].toLowerCase()}).join(', ')+(S.when?', with the wedding in '+WEEKS[S.when]:'')+'.':'Pick your goals and the date above, and this becomes your plan.';
  $('#sum').textContent=sumTxt;$('#hInterest').value=g.map(function(x){return NAMES[x]}).join(', ');$('#hGoal').value=g.join(',');$('#hPlan').value=sumTxt}
 render();
 function fit(){all.forEach(function(s){if(s.classList.contains('off'))return;var n=s.querySelector('.in'),w=n.firstElementChild;w.style.transform='';w.style.marginBottom='';
  var h=n.clientHeight,H=w.scrollHeight+14,o=+(n.dataset.r||1),r=H>h+1?Math.max(.6,h/H):1;if(Math.abs(r-o)<.04&&o<1)r=o;n.dataset.r=r;if(r<1){w.style.transform='scale('+r.toFixed(3)+')';w.style.marginBottom=(-(H*(1-r))).toFixed(0)+'px'}})}
 fit();addEventListener('resize',fit);addEventListener('load',fit);if(document.fonts)document.fonts.ready.then(fit);
 document.addEventListener('toggle',function(){fit()},true);
 var _r=render;render=function(){_r();fit()};
 var sm=RM?'auto':'smooth';
 $('#skip').addEventListener('click',function(){$('#steps').scrollIntoView({behavior:sm});track('shaadi_skip')});
 $('#next1').addEventListener('click',function(e){e.preventDefault();$('#date').scrollIntoView({behavior:sm})});
 $('#see').addEventListener('click',function(e){var first=$('.scene[data-goal]:not(.off)')||$('#steps');e.preventDefault();first.scrollIntoView({behavior:sm});track('shaadi_see_plan')});
 var f=$('#fm');['utm_source','utm_campaign','utm_content'].forEach(function(k){f.querySelector('[name='+k+']').value=q.get(k)||''});
 var ph=$('#p');ph.addEventListener('input',function(){var c=this.value.replace(/\D/g,'').slice(0,10);if(this.value!==c)this.value=c});
 /* OTP: set OTP.send / OTP.verify to the SMS provider endpoints (POST {phone} / {phone,code} -> JSON {ok:true}).
    Until they are set the form submits without OTP. ?otpdemo=1 shows the flow with code 123456 (preview only). */
 var OTP={send:'',verify:''},demo=q.get('otpdemo')==='1',useOtp=!!(OTP.send&&OTP.verify)||demo,verified=false,sent=false;
 function post(u,d){return fetch(u,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(d)}).then(function(r){return r.json()})}
 function sendCode(){sent=true;$('#otpRow').hidden=false;$('#sendBtn').textContent='Verify and accept';fit();
  return demo?Promise.resolve({ok:true}):post(OTP.send,{phone:ph.value})}
 $('#resend').addEventListener('click',function(){sendCode();track('shaadi_otp_resend')});
 function done(){var fd=new FormData(f);try{fetch(f.getAttribute('action')||location.href,{method:'POST',body:fd}).catch(function(){})}catch(x){}
  try{if(window.fbq)fbq('track','Lead',{form_position:'rsvp',goals:$('#hGoal').value});if(window.gtag)gtag('event','lead_submit',{form_position:'rsvp'})}catch(x){}
  var nm=$('#n').value.trim().split(' ')[0];$('#tyName').textContent=nm?', '+nm:'';f.closest('.card').classList.add('sent');$('#thanks').hidden=false;fit()}
 f.addEventListener('submit',function(e){e.preventDefault();var m=[],n=$('#n'),err=$('.alert',f);[n,ph].forEach(function(x){x.classList.remove('is-err')});err.hidden=true;
  if(!n.value.trim()){m.push('Please enter your name.');n.classList.add('is-err')}
  if(!/^[6-9][0-9]{9}$/.test(ph.value)){m.push('Please enter a 10-digit mobile number.');ph.classList.add('is-err')}
  if(m.length){err.innerHTML='<strong>Almost there.</strong> '+m.join(' ');err.hidden=false;return}
  if(!useOtp||verified){done();return}
  if(!sent){sendCode().then(function(r){if(!r||!r.ok){err.textContent='We could not send the code. Please try again or message us on WhatsApp.';err.hidden=false}}).catch(function(){err.textContent='We could not send the code. Please try again.';err.hidden=false});track('shaadi_otp_sent');return}
  var c=$('#otp').value.trim();if(!/^[0-9]{4,6}$/.test(c)){err.textContent='Please enter the code from the SMS.';err.hidden=false;return}
  (demo?Promise.resolve({ok:c==='123456'}):post(OTP.verify,{phone:ph.value,code:c})).then(function(r){if(r&&r.ok){verified=true;$('#hVer').value='yes';track('shaadi_otp_ok');done()}else{err.textContent='That code did not match. Please check and try again.';err.hidden=false}}).catch(function(){err.textContent='We could not check the code. Please try again.';err.hidden=false})});
 ph.addEventListener('input',function(){if(sent&&!verified){sent=false;$('#otpRow').hidden=true;$('#sendBtn').textContent='Accept the invitation'}});
})();
'''

HTML = f'''<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Your shaadi, in scenes | ALIV Regenerative Wellness</title>
<meta name="description" content="Glow, energy and feeling your best for every function. Pick what you want, tell us the date, and ALIV's doctors build one plan around it.">
<meta name="theme-color" content="#FBF6EA">
<link rel="preload" as="font" type="font/woff2" href="fonts/avenir_heavy-webfont.woff2" crossorigin>
<link rel="preload" as="font" type="font/woff2" href="fonts/gordita-regular-webfont.woff2" crossorigin>
<!-- Shaadi LP (built by tools/build_shaadi_mini.py; edit the builder, not this file). Live file has the tracking block; the preview stubs gtag/fbq. -->
<style>{CSS}</style>
</head>
<body class="no-js">
<script>document.body.classList.remove('no-js')</script>
{DEFS}
<div class="frame pre" id="frame" aria-hidden="true"><div class="pillar l"></div><div class="pillar r"></div>{corner(False)}{corner(True)}</div>
<div class="bar"><a class="logo" href="#invite"><img src="img/logo/aliv-green.webp" alt="ALIV Regenerative Wellness by Dr. Tandulwadkar" width="360" height="214"></a><button class="skip" type="button" id="skip">Skip to my plan</button></div>
<div class="film" id="film" aria-hidden="true"></div><div class="film-lbl" id="filmLbl" aria-hidden="true"></div>
<main>
{SCENES}</main>
<script>{JS}</script>
</body>
</html>
'''
HTML = re.sub(r'\n\s*\n', '\n', HTML)
_w = open(os.path.join(ROOT, 'landing-pages/lp-weight-management/index.html')).read()
TRACK = _w[_w.index('<!-- ===== Tracking'):_w.index('<!-- ===== End tracking ===== -->') + len('<!-- ===== End tracking ===== -->')]
LIVE = HTML.replace('<style>', TRACK + '\n<style>', 1)
open(OUT, 'w').write(LIVE)
d = os.path.dirname(OUT)
mime = {'webp': 'image/webp', 'woff2': 'font/woff2'}
def inl(m):
    p = os.path.join(d, m.group(0))
    return 'data:%s;base64,%s' % (mime[p.rsplit('.', 1)[1]], base64.b64encode(open(p, 'rb').read()).decode()) if os.path.exists(p) else m.group(0)
open(PREV, 'w').write(re.sub(r'(?<![\w/:.])(?:img|fonts)/[\w./-]+\.(?:webp|woff2)', inl, HTML.replace('<style>', '<script>window.gtag=function(){};window.fbq=function(){};</script>\n<style>', 1)))
print('index', len(HTML), 'preview', os.path.getsize(PREV))
