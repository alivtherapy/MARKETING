"""Builds all Weight pillar card HTML files (final style, same system as Skin)."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))

HEAD = '''<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Caveat:wght@500;700&display=block" rel="stylesheet">
<link href="base.css" rel="stylesheet">
<style>.close{position:absolute;left:96px;top:958px;width:888px;padding:26px 32px;border:2px solid var(--navy);border-radius:18px;background:#fff}
.close .l1{font-size:30px;font-weight:600}.close .l2{margin-top:10px;font-size:26px;opacity:.88}.close .fine{margin-top:16px;font-size:18px;opacity:.65}</style>
</head><body class="wide">
<svg class="layer" width="1080" height="1350"><filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="3" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 0.05  0 0 0 0 0.2  0 0 0 0 0.39  0 0 0 0.05 0"/></filter><rect width="1080" height="1350" filter="url(#grain)"/></svg>
<svg class="layer" viewBox="0 0 1080 1350"><defs><filter id="pencil"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2.2"/></filter></defs>'''
P = 'filter="url(#pencil)" stroke="#0D3364" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"'
NAVY, GREEN, BLUE = '#0D3364', '#045332', '#245BA3'

def g(svg): return f'<g {P}>{svg}</g>'
def hand_txt(x, y, s, size=34, c=NAVY, rot=0):
    r = f' transform="rotate({rot} {x} {y})"' if rot else ''
    return f'<text x="{x}" y="{y}" font-family="Caveat" font-weight="700" font-size="{size}" fill="{c}"{r}>{s}</text>'

def page(headline, text_html, art, source='', close=None):
    src = f'<div class="source">{source}</div>' if source else ''
    cl = ''
    if close:
        cl = f'''<div class="close"><div class="l1">First consultation · 30 to 60 minutes · ALIV {close}</div>
<div class="l2">Bring your reports. Tests only if needed, costs stated up front.</div>
<div class="fine">Reviewed by ALIV's medical team. For awareness only, not a substitute for medical advice.</div></div>'''
    return f'''{HEAD}{art}</svg><div class="frame"></div><div class="logo">ALIV</div>
<div class="text"><h1>{headline}</h1><p>{text_html}</p></div>{src}{cl}</body></html>'''

# ---------- props ----------
def planner(nums, x=110, y=600):
    rows = ''.join(hand_txt(x+40, y+120+i*62, f'wk {i+1}', 30, BLUE) + hand_txt(x+140, y+120+i*62, n, 40) for i, n in enumerate(nums))
    art = g(f'''<path d="M{x} {y} L {x+440} {y} L {x+440} {y+340} L {x} {y+340} Z" fill="#FFFFFF"/>
<path d="M{x+220} {y} L {x+220} {y+340}" opacity=".5"/>
<path d="M{x+250} {y+80} L {x+410} {y+80} M {x+250} {y+140} L {x+410} {y+140} M {x+250} {y+200} L {x+410} {y+200} M {x+250} {y+260} L {x+410} {y+260}" stroke="{BLUE}" stroke-width="1.6" opacity=".45"/>''')
    return art + hand_txt(x+30, y+52, 'Weekly weight', 34) + rows

def hand(kind, x=470, y=760):
    cuff = (f'<path d="M{x+120} {y-40} L {x+210} {y-80} L {x+240} {y-10} L {x+150} {y+30} Z" fill="#E3EAF4"/>'
            f'<path d="M{x+128} {y-28} L {x+214} {y-66} M {x+140} {y+4} L {x+228} {y-34}" stroke="{BLUE}" stroke-width="2" opacity=".7"/>') if kind == 'W' else \
           (f'<path d="M{x+120} {y-40} L {x+210} {y-80} L {x+240} {y-10} L {x+150} {y+30} Z" fill="#FFFFFF"/>'
            f'<circle cx="{x+180}" cy="{y-24}" r="6"/>')
    watch = f'<rect x="{x+98}" y="{y-26}" width="30" height="44" rx="6" transform="rotate(-24 {x+113} {y-4})" fill="#F8F7F4"/>'
    palm = (f'<path d="M{x+120} {y-40} C {x+70} {y-50}, {x+20} {y-30}, {x} {y} C {x-10} {y+20}, {x+10} {y+40}, {x+40} {y+40} '
            f'C {x+80} {y+42}, {x+120} {y+40}, {x+150} {y+30}"/>'
            f'<path d="M{x+30} {y-20} C {x+10} {y-34}, {x-20} {y-28}, {x-30} {y-10}"/>')
    pen = f'<path d="M{x-80} {y+30} L {x+40} {y-30}" stroke-width="6"/><path d="M{x-80} {y+30} L {x-92} {y+38}" stroke-width="3"/>'
    return g(pen + palm + cuff + watch)

def shoes(x=640, y=1060):
    s = ''.join(f'<path d="M{x+dx} {y} Q {x+dx} {y-46} {x+dx+46} {y-50} L {x+dx+100} {y-30} Q {x+dx+130} {y-4} {x+dx+118} {y+14} L {x+dx} {y+14} Z" fill="#FFFFFF"/>'
                f'<path d="M{x+dx+30} {y-38} L {x+dx+60} {y-26} M {x+dx+40} {y-48} L {x+dx+70} {y-34}"/>' for dx in (0, 150))
    return g(s)

def tiffin(x=610, y=930):
    return g(f'<rect x="{x}" y="{y}" width="90" height="120" rx="12" fill="#E3EAF4"/><path d="M{x} {y+40} L {x+90} {y+40} M {x} {y+80} L {x+90} {y+80}"/>'
             f'<path d="M{x+15} {y} Q {x+45} {y-40} {x+75} {y}"/>')

def lanyard(x=760, y=900):
    return g(f'<path d="M{x} {y} Q {x+30} {y-90} {x+100} {y-70} Q {x+160} {y-50} {x+130} {y}"/>'
             f'<rect x="{x+30}" y="{y-10}" width="110" height="74" rx="8" fill="#FFFFFF" transform="rotate(-6 {x+85} {y+27})"/>'
             f'<circle cx="{x+62}" cy="{y+24}" r="14"/><path d="M{x+86} {y+14} L {x+128} {y+10} M {x+86} {y+34} L {x+118} {y+30}" opacity=".7"/>')

def keys(x=640, y=980):
    return g(f'<circle cx="{x}" cy="{y}" r="22"/><path d="M{x+18} {y+14} L {x+80} {y+50} L {x+72} {y+62} M {x+60} {y+40} L {x+54} {y+52}"/>'
             f'<rect x="{x-60}" y="{y-20}" width="40" height="56" rx="10" fill="#E3EAF4"/>')

def laptop_bag(x=780, y=880):
    return g(f'<rect x="{x}" y="{y}" width="180" height="130" rx="10" fill="#E3EAF4"/><path d="M{x+40} {y} Q {x+90} {y-70} {x+140} {y}"/><path d="M{x+20} {y+40} L {x+160} {y+40}" opacity=".5"/>')

def tote(x=800, y=860):
    return g(f'<path d="M{x} {y} L {x+150} {y} L {x+136} {y+150} L {x+14} {y+150} Z" fill="#E3EAF4"/><path d="M{x+30} {y} Q {x+75} {y-80} {x+120} {y}"/>')

def thermostat(x=330, y=820, r=170, label=True):
    art = g(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFFFF"/><circle cx="{x}" cy="{y}" r="{r-24}" opacity=".35"/>'
            + ''.join(f'<path d="M{x+ (r-30)*c:.0f} {y+(r-30)*s:.0f} L {x+(r-8)*c:.0f} {y+(r-8)*s:.0f}"/>' for c, s in [(-0.87,0.5),(-1,0),(-0.87,-0.5),(-0.5,-0.87),(0,-1),(0.5,-0.87),(0.87,-0.5),(1,0),(0.87,0.5)])
            + f'<path d="M{x} {y} L {x-105} {y+60}" stroke-width="7"/><circle cx="{x}" cy="{y}" r="14" fill="#0D3364"/>')
    if label:
        art += hand_txt(x-150, y+r+50, 'metabolic rate turned down', 32, BLUE)
        art += hand_txt(x-r+30, y-r+60, 'low', 30) + hand_txt(x+r-80, y-r+60, 'high', 30)
    return art

def brain_signals(x=760, y=760):
    art = g(f'<path d="M{x-90} {y} C {x-110} {y-70}, {x-40} {y-120}, {x+10} {y-100} C {x+60} {y-130}, {x+120} {y-80}, {x+110} {y-20} '
            f'C {x+130} {y+40}, {x+70} {y+80}, {x+20} {y+60} C {x-30} {y+90}, {x-100} {y+60}, {x-90} {y} Z" fill="#FFFFFF"/>'
            f'<path d="M{x-40} {y-60} Q {x} {y-30} {x-20} {y+10} M {x+40} {y-70} Q {x+20} {y-20} {x+60} {y+20}" opacity=".5"/>')
    art += hand_txt(x-110, y+150, 'leptin (fullness) fades', 32, NAVY) + hand_txt(x-110, y+196, 'ghrelin (hunger) rises', 32, GREEN)
    art += g(f'<path d="M{x-30} {y+90} L {x-30} {y+118}" stroke-dasharray="4 6" opacity=".5"/>')
    return art

def door(x=110, y=560):
    return g(f'<rect x="{x}" y="{y}" width="330" height="560" rx="6" fill="#FFFFFF"/><rect x="{x+30}" y="{y+30}" width="270" height="220" rx="4" opacity=".4"/>'
             f'<rect x="{x+30}" y="{y+290}" width="270" height="230" rx="4" opacity=".4"/><circle cx="{x+300}" cy="{y+300}" r="10"/>'
             f'<path d="M{x+430} {y+40} L {x+430} {y+70} Q {x+430} {y+84} {x+444} {y+84}"/>')

def keep_note(x, y, rot=-6):
    return (f'<g transform="rotate({rot} {x+70} {y+50})"><rect x="{x}" y="{y}" width="150" height="104" fill="#DDEBE3" stroke="{GREEN}" stroke-width="1.6"/>'
            f'<rect x="{x}" y="{y}" width="150" height="16" fill="#C9DECF"/>' + hand_txt(x+28, y+76, 'keep', 50) + '</g>')

def fridge(x=110, y=550):
    return g(f'<rect x="{x}" y="{y}" width="420" height="590" rx="18" fill="#FFFFFF"/><path d="M{x} {y+190} L {x+420} {y+190}"/>'
             f'<path d="M{x+380} {y+60} L {x+380} {y+150} M {x+380} {y+240} L {x+380} {y+340}" stroke-width="6"/>')

def fridge_note(x=150, y=780):
    return (f'<g transform="rotate(-3 {x+150} {y+130})"><rect x="{x}" y="{y}" width="320" height="270" fill="#DDEBE3" stroke="{GREEN}" stroke-width="1.6"/>'
            f'<rect x="{x}" y="{y}" width="320" height="20" fill="#C9DECF"/>'
            + hand_txt(x+24, y+80, 'crash diet', 38) + hand_txt(x+24, y+150, 'plan on my reports', 38) + hand_txt(x+24, y+220, 'food I can keep', 38)
            + g(f'<path d="M{x+20} {y+68} L {x+180} {y+64}" stroke-width="3"/><path d="M{x+250} {y+50} L {x+290} {y+90} M {x+290} {y+50} L {x+250} {y+90}" stroke-width="5"/>'
                f'<path d="M{x+250} {y+136} L {x+266} {y+152} L {x+296} {y+118}" stroke="{GREEN}" stroke-width="5"/>'
                f'<path d="M{x+250} {y+206} L {x+266} {y+222} L {x+296} {y+188}" stroke="{GREEN}" stroke-width="5"/>') + '</g>')

def chair_dupatta(x=640, y=820):
    return g(f'<path d="M{x} {y} L {x} {y+300} M {x+200} {y} L {x+200} {y+300} M {x} {y+150} L {x+200} {y+150} M {x} {y} L {x+200} {y}"/>'
             f'<path d="M{x+10} {y+6} Q {x+100} {y+120} {x+190} {y+6} Q {x+200} {y+80} {x+170} {y+150}" stroke="{BLUE}" stroke-width="3.4"/>')

def lunchbox(x=650, y=1020):
    return g(f'<rect x="{x}" y="{y}" width="170" height="90" rx="14" fill="#E3EAF4"/><path d="M{x} {y+30} L {x+170} {y+30}"/>')

def tape(x=300, y=900, r=60):
    return g(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFFFF"/><circle cx="{x}" cy="{y}" r="20"/>'
             f'<path d="M{x+50} {y+30} L {x+330} {y+110} L {x+322} {y+132} L {x+44} {y+52}"/>'
             + ''.join(f'<path d="M{x+80+i*40} {y+40+i*11} l -4 14"/>' for i in range(6)))

def belt(x=110, y=640, w=860):
    return g(f'<path d="M{x} {y} L {x+w} {y} L {x+w} {y+60} L {x} {y+60} Z" fill="#FFFFFF"/><rect x="{x+w-80}" y="{y-14}" width="70" height="88" rx="8"/>'
             + ''.join(f'<circle cx="{x+w-140-i*50}" cy="{y+30}" r="8"/>' for i in range(4))) + \
        f'<ellipse cx="{x+w-190}" cy="{y+30}" rx="18" ry="12" fill="#E3EAF4" stroke="{NAVY}" stroke-width="2"/>' + hand_txt(x+w-310, y+120, 'the worn notch', 32, BLUE)

def report(x=110, y=560):
    lines = ''.join(f'<path d="M{x+40} {y+130+i*58} L {x+300} {y+130+i*58}" opacity=".45"/>' for i in (0, 1, 3, 4, 5))
    return g(f'<rect x="{x}" y="{y}" width="480" height="560" rx="6" fill="#FFFFFF"/>{lines}') + \
        f'<rect x="{x+28}" y="{y+218}" width="420" height="50" fill="#C9DECF" opacity=".9"/>' + \
        hand_txt(x+40, y+70, 'Annual health check', 38) + \
        f'<text x="{x+44}" y="{y+253}" font-family="Inter" font-weight="600" font-size="28" fill="{NAVY}">HbA1c 6.1 · borderline</text>' + \
        g(f'<path d="M{x+30} {y+272} Q {x+240} {y+284} {x+450} {y+270}" stroke="{GREEN}" stroke-width="4"/>')

def glasses(x=700, y=1060):
    return g(f'<circle cx="{x}" cy="{y}" r="26"/><circle cx="{x+70}" cy="{y}" r="26"/><path d="M{x+26} {y-4} Q {x+35} {y-12} {x+44} {y-4}"/>')

def organs():
    art = g('''<path d="M200 640 C 150 760, 160 980, 260 1080 C 360 1150, 640 1150, 760 1080 C 880 980, 890 760, 840 640" stroke-dasharray="12 10" opacity=".55"/>''')
    art += f'<g {P.replace(NAVY, GREEN)} stroke-width="16" opacity=".22"><path d="M300 700 C 260 800, 270 940, 340 1010"/><path d="M740 700 C 780 800, 770 940, 700 1010"/><path d="M380 1040 C 460 1070, 580 1070, 660 1040"/></g>'
    art += g('''<path d="M330 700 C 400 660, 560 660, 600 700 C 560 760, 420 780, 340 760 Z" fill="#E3EAF4"/>
<path d="M610 690 C 680 680, 720 720, 700 770 C 680 800, 630 790, 610 760 Z" fill="#FFFFFF"/>
<path d="M380 840 q 40 -34 80 0 t 80 0 t 80 0 M 380 900 q 40 -34 80 0 t 80 0 t 80 0 M 380 960 q 40 -34 80 0 t 80 0 t 80 0"/>''')
    art += hand_txt(470, 640, 'under-the-skin layer', 30, BLUE) + hand_txt(120, 1135, 'visceral deposits: around the organs', 34, GREEN)
    art += g('<circle cx="830" cy="1020" r="40" fill="#FFFFFF"/><circle cx="830" cy="1020" r="13"/><path d="M866 1036 L 960 1066 L 954 1082 L 860 1052"/>')
    art += hand_txt(760, 940, 'a waist measure', 28, BLUE) + hand_txt(760, 972, 'tracks it better', 28, BLUE)
    return art

def plan_notepad():
    return (f'<g transform="rotate(-3 540 720)"><rect x="230" y="530" width="620" height="400" rx="6" fill="#FFFFFF" stroke="{NAVY}" stroke-width="2"/>'
            f'<rect x="230" y="530" width="620" height="34" fill="#E3EAF4"/>'
            + hand_txt(262, 612, 'Metabolism plan', 46)
            + ''.join(hand_txt(272, 680+i*64, t, 36) for i, t in enumerate(['Reports', 'HbA1c · lipids · thyroid', 'Waist, not just weight', 'Tests only if needed']))
            + ''.join(f'<path d="M760 {658+i*64} L 776 {674+i*64} L 810 {640+i*64}" {P.replace(NAVY, GREEN)} stroke-width="5"/>' for i in range(4))
            + '</g>')


# ---------- premium props ----------
def smart_ring(x=700, y=980):
    return g(f'<ellipse cx="{x}" cy="{y}" rx="34" ry="14" fill="#E3EAF4"/><ellipse cx="{x}" cy="{y-8}" rx="34" ry="14" fill="#FFFFFF"/>') + hand_txt(x-40, y+50, 'smart ring', 28, BLUE)

def padel(x=780, y=860):
    return g(f'<ellipse cx="{x+70}" cy="{y+70}" rx="70" ry="85" fill="#FFFFFF"/><path d="M{x+70} {y+155} L {x+70} {y+250}" stroke-width="10"/>'
             + ''.join(f'<circle cx="{x+40+i*30}" cy="{y+50+j*30}" r="4"/>' for i in range(3) for j in range(3)))

def studio_bag(x=780, y=870):
    return g(f'<path d="M{x} {y} L {x+170} {y} L {x+160} {y+150} L {x+10} {y+150} Z" fill="#E3EAF4"/><path d="M{x+30} {y} Q {x+85} {y-80} {x+140} {y}"/>'
             f'<path d="M{x+180} {y+20} L {x+180} {y+150}" stroke-width="16" opacity=".5"/>') + hand_txt(x, y+190, 'studio bag + mat', 28, BLUE)

def boarding_pass(x=620, y=640, rot=-6):
    return (f'<g transform="rotate({rot} {x+160} {y+60})">' + g(f'<rect x="{x}" y="{y}" width="320" height="120" rx="10" fill="#FFFFFF"/><path d="M{x+230} {y} L {x+230} {y+120}" stroke-dasharray="6 6"/>')
            + hand_txt(x+20, y+50, 'BOM → SIN', 34) + hand_txt(x+20, y+95, 'Business · 6:10', 26, BLUE) + '</g>')

def why_card():
    art = g('''<rect x="110" y="560" width="860" height="560" rx="8" fill="#FFFFFF"/>
<rect x="160" y="600" width="300" height="360" rx="6"/><path d="M310 600 L 310 960 M 160 780 L 460 780" opacity=".4"/>
<path d="M170 610 C 200 700, 190 820, 220 950 M 450 610 C 420 700, 430 820, 400 950" stroke="#245BA3" opacity=".6"/>
<path d="M560 1040 L 560 860 Q 560 800 620 800 L 780 800 Q 840 800 840 860 L 840 1040"/>
<path d="M540 900 L 860 900 L 880 1040 L 520 1040 Z" fill="#E3EAF4"/>
<path d="M580 1040 L 570 1090 M 820 1040 L 830 1090"/>
<rect x="890" y="930" width="60" height="110" rx="6"/><path d="M905 930 L 905 900 Q 920 870 935 900 L 935 930"/>
<path d="M640 650 L 760 650 L 760 740 L 640 740 Z" opacity=".5"/>''')
    art += hand_txt(170, 1010, 'private treatment suite', 34, BLUE)
    return page('Doctor-led. Private. Since 2015.', 'Founded by super-specialist doctors. ICU-trained nurses. <b>Pharmaceutical-grade, internationally sourced.</b>', art, 'Source: alivtherapy.in, Why choose ALIV')

# ---------- copy ----------
SRC = {
 'kre': 'Source: Kreitzman et al. 1992, Am J Clin Nutr',
 'adapt': 'Sources: Rosenbaum &amp; Leibel 2010, Int J Obes; Sumithran et al. 2011, NEJM',
 'visc': 'Sources: Després &amp; Lemieux 2006, Nature; Ross et al. 2020, Nat Rev Endocrinol',
 'who': 'Source: WHO guidelines on physical activity, 2020',
 'ross': 'Source: Ross et al. 2020, Nat Rev Endocrinol',
 'dl': 'Source: Després &amp; Lemieux 2006, Nature',
 'kre_rl': 'Sources: Kreitzman et al. 1992; Rosenbaum &amp; Leibel 2010',
 'rl': 'Source: Rosenbaum &amp; Leibel 2010, Int J Obes',
}
W_NUMS, M_NUMS = ['72.4', '72.1', '72.3', '72.2'], ['84.9', '84.6', '84.8', '84.6']

def card1(h, v):
    w = v == 'W'
    nums = W_NUMS if w else M_NUMS
    props_w = smart_ring(590, 985) + studio_bag(780, 600)
    props_m = smart_ring(590, 985) + padel(820, 560)
    if h == 'H01':
        art = planner(nums) + hand(v) + shoes() + (props_w if w else props_m)
        return page('Daily walks. Same number for three months.', 'The first kilos often leave fast. <b>Much of that early loss is water stored with carbs.</b>', art, SRC['kre'])
    if h == 'H02':
        art = planner(nums) + thermostat(760, 720, 110, label=False) + hand_txt(670, 880, 'body adapts', 32, BLUE) + (studio_bag(640, 950) if w else padel(660, 920))
        return page('Why weight loss stalls after the first kilos.', 'Much of the early loss is water. <b>Then the body lowers its burn to protect stores.</b>', art, SRC['kre_rl'])
    if h == 'H03':
        art = door() + shoes(150, 1080) + keep_note(170, 940) + (tote(620, 650) if w else laptop_bag(600, 680)) + g('<path d="M600 640 L 600 610"/>')
        return page("Keep the walks. Add what they can't reach.", 'Daily walks help heart and mood. <b>A stalled metabolism often needs more than steps.</b>', art, SRC['who'])
    if h == 'H04':
        art = fridge() + fridge_note() + (chair_dupatta() if w else lunchbox() + keys(760, 940))
        return page('Is this another diet?', 'No. <b>A doctor reads your reports and plans around your metabolism, with food you can keep.</b>', art)
    if h == 'H05':
        if w:
            art = planner(['72.2', '72.2']) + tape(640, 840) + hand_txt(640, 1050, 'tape mark moved', 32, BLUE)
            head = 'The scale says 72. The tape says more.'
        else:
            art = belt() + tape(330, 860) + planner(['84.6', '84.6'], 110, 980) if False else belt() + tape(330, 880)
            head = 'The scale says 84. The tape says more.'
        return page(head, 'Weight shows how much. <b>Waist size hints at where it sits, and visceral deposits matter most.</b>', art, SRC['ross'])
    if h == 'H06':
        art = report() + (tote(680, 820) + glasses(700, 1070) if w else belt(640, 1060, 330) + keys(700, 880))
        return page('One line on the health check: borderline.', 'Borderline sugar often travels with visceral deposits. <b>A doctor reads both, then plans.</b>', art, SRC['dl'])

def shared(name, city=None):
    if name == 'adapt':
        return page('Eat less, and the body adapts.', 'As weight drops, the body burns fewer calories and hunger hormones rise. <b>Leptin falls; ghrelin climbs.</b>', thermostat(330, 820) + brain_signals(780, 760), SRC['adapt'])
    if name == 'visc':
        return page("The scale can't see visceral deposits.", 'Visceral deposits sit around the organs. <b>They blunt insulin\'s signal, so the body stores more.</b>', organs(), SRC['visc'])
    if name == 'burn':
        return page('The body turns its burn down.', 'After weeks of eating less, <b>the body burns fewer calories to protect its stores.</b>', thermostat(540, 820, 200), SRC['rl'])
    if name == 'plan':
        return page('ALIV builds the plan around your metabolism.', 'Doctor-led metabolic therapy, monitored throughout. <b>Your reports read, a written plan with food and movement.</b>', plan_notepad(), close=city)

def main():
    out = {}
    for h in ['H01', 'H02', 'H03', 'H04', 'H05', 'H06']:
        for v in 'WM':
            out[f'{h}{v}_card1'] = card1(h, v)
    for n in ['adapt', 'visc', 'burn']:
        out[f'shared_{n}'] = shared(n)
    for c in ['Pune', 'Mumbai']:
        out[f'plan_{c}'] = shared('plan', c)
    out['shared_why'] = why_card()
    for k, v in out.items():
        open(os.path.join(HERE, f'{k}.html'), 'w').write(v)
    print(len(out))

if __name__ == '__main__':
    main()
