#!/usr/bin/env python3
"""Export the Shaadi page's SVG art as standalone layer files for the 3D film (apps/shaadi-film/public/layers).
Reuses the art functions in build_shaadi_mini.py (running it also rebuilds the page, unchanged)."""
import os, re, runpy
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
g = runpy.run_path(os.path.join(ROOT, 'tools/build_shaadi_mini.py'))
OUT = os.path.join(ROOT, 'apps/shaadi-film/public/layers'); os.makedirs(OUT, exist_ok=True)
defs = re.search(r'<defs>(.*)</defs>', g['DEFS'], re.S).group(1)

def save(name, svg, px=1600):
    m = re.search(r'viewBox="([\d.\- ]+)"', svg); vb = [float(v) for v in m.group(1).split()]
    w, h = px, round(px * vb[3] / vb[2])
    svg = re.sub(r'<svg[^>]*>', f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="{m.group(1)}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid meet"><defs>{defs}</defs>', svg, count=1)
    svg = svg.replace('href="#', 'xlink:href="#').replace('xlink:xlink:', 'xlink:')
    open(os.path.join(OUT, name + '.svg'), 'w').write(svg); return name, w, h

def bare(svg):  # drop classes that only drive CSS animation
    return re.sub(r'\sclass="[^"]*"', '', svg)

L = {}
def add(name, svg, px=1600): n, w, h = save(name, bare(svg), px); L[n] = (w, h)

add('garden', g['GARDEN'], 2000)
add('base', g['base'](80), 1600)
add('toran', g['toran'](400, 70, True), 2000)
add('diyas', g['DIYAS'], 1600)
add('urlis', g['URLIS'], 1600)
add('henna', g['HENNA'], 1600)
add('lights', g['lights'](400), 2000)
add('dhol', g['DHOL'], 1600)
add('fire', g['FIRE'], 1600)
add('jhula', g['JHULA'], 1600)
add('palace', g['PALACE'], 1600)
add('kalash', g['KALASH'], 600)
add('corner', g['corner'](False), 1200)
arch = re.search(r'<svg class="arch".*?</svg>', g['JHAROKHA'], re.S).group(0).replace(' preserveAspectRatio="none"', '')
add('jharokha', arch, 1400)
for c, col in [('gold', '#F2B640'), ('orange', '#F07A3A'), ('green', '#5FB07A'), ('pink', '#E0406E')]:
    add('lantern-' + c, g['lantern_svg'](True, col), 400)
bird = re.search(r'<svg viewBox="0 0 40 24">.*?</svg>', g['BIRD'], re.S).group(0)
add('bird', bird, 400)
parrot = re.search(r'<svg class="parrot".*?</svg>', g['JHAROKHA'], re.S).group(0)
add('parrot', parrot, 300)
# carved sandstone pillar (new, for the gateways)
motif = ''.join(f'<g transform="translate(60 {y})" fill="#C9A15A"><path d="M0-14c-6 9-6 17 0 23 6-6 6-14 0-23z"/><path d="M0 9c-9-1-15 3-18 9 8 1 14-1 18-9zM0 9c9-1 15 3 18 9-8 1-14-1-18-9z"/><circle cy="26" r="3"/></g>' for y in range(120, 960, 64))
pillar = ('<svg viewBox="0 0 120 1000"><defs><linearGradient id="ps" x1="0" x2="1"><stop offset="0" stop-color="#C9AE78"/><stop offset=".08" stop-color="#F3E6C6"/>'
          '<stop offset=".5" stop-color="#F8EFD8"/><stop offset=".92" stop-color="#EAD8AE"/><stop offset="1" stop-color="#BFA06A"/></linearGradient></defs>'
          '<rect x="8" y="60" width="104" height="900" fill="url(#ps)"/><rect x="20" y="60" width="2" height="900" fill="#D9C08E"/><rect x="98" y="60" width="2" height="900" fill="#D9C08E"/>'
          + motif + '<path d="M0 60H120L108 30H12Z" fill="#E3CC9C"/><rect x="-4" y="10" width="128" height="22" rx="6" fill="#D9C08E"/><path d="M10 10Q60-14 110 10Z" fill="#EAD8AE"/>'
          '<rect x="0" y="960" width="120" height="40" fill="#D9C08E"/><rect x="-6" y="952" width="132" height="12" fill="#E3CC9C"/></svg>')
add('pillar', pillar, 360)
open(os.path.join(OUT, 'sizes.json'), 'w').write(__import__('json').dumps(L, indent=0))
print(len(L), 'layers ->', OUT)
