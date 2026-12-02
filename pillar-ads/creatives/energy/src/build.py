"""Energy & Fatigue pillar cards. Reuses the shared drawing kit from the Weight builder."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'weight', 'src'))
from build import page, g, hand_txt, keys, laptop_bag, tote, P, NAVY, GREEN, BLUE, boarding_pass, smart_ring, why_card  # noqa: E402

def note(x, y, lines, w=260, rot=-4, size=36):
    h = 40 + 48 * len(lines)
    return (f'<g transform="rotate({rot} {x+w/2} {y+h/2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#DDEBE3" stroke="{GREEN}" stroke-width="1.6"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="16" fill="#C9DECF"/>'
            + ''.join(hand_txt(x + 20, y + 60 + i * 48, t, size) for i, t in enumerate(lines)) + '</g>')

# ---------- card 1 scenes ----------
def email_scene(v):
    art = g('<rect x="110" y="560" width="470" height="540" rx="6" fill="#FFFFFF"/>'
            + ''.join(f'<path d="M150 {640+i*52} L {540 - (i % 3) * 40} {640+i*52}" opacity=".45"/>' for i in range(9)))
    art += '<rect x="140" y="738" width="420" height="40" fill="#C9DECF" opacity=".85"/>'
    art += hand_txt(150, 610, 'Q3 vendor email', 36)
    art += hand_txt(590, 770, '1', 44, BLUE) + hand_txt(630, 770, '2', 44, BLUE) + hand_txt(670, 770, '3', 44, BLUE)
    art += g('<path d="M585 790 L 710 790" stroke="#245BA3"/>')
    # biscuit packet
    art += g('<rect x="640" y="900" width="250" height="120" rx="8" fill="#E3EAF4"/>' + ''.join(f'<circle cx="{680+i*55}" cy="960" r="18" fill="#FFFFFF"/>' for i in range(4)))
    art += hand_txt(650, 890, 'chocolates', 28, BLUE)
    art += hand_txt(640, 1080, '3:30 p.m.', 40, BLUE)
    art += boarding_pass(620, 600, -5)
    return art

def gymbag_scene(v):
    art = g('<path d="M100 1060 L 980 1060" /><path d="M140 1060 C 140 880, 260 760, 420 740 L 760 740 C 880 760, 960 880, 960 1060" fill="#FFFFFF"/>'
            '<path d="M220 900 L 900 900" opacity=".4"/>')
    art += g('<rect x="380" y="820" width="320" height="170" rx="40" fill="#E3EAF4"/><path d="M450 820 Q 540 740 630 820"/><path d="M400 900 L 680 900" opacity=".5"/>')
    art += hand_txt(300, 1120, 'back seat, Monday to Friday', 34, BLUE)
    if v == 'W':
        art += g('<rect x="720" y="930" width="190" height="56" rx="28" fill="#DDEBE3"/><path d="M740 958 L 890 958" opacity=".5"/>')
    else:
        art += g('<path d="M190 990 Q 190 950 230 946 L 290 962 Q 320 990 300 1010 L 190 1010 Z" fill="#FFFFFF"/>')
    art += note(160, 600, ['gym, 7 p.m.'], 230, -5, 34)
    return art

def saturday_scene(v):
    art = g('<rect x="120" y="580" width="330" height="440" rx="10" fill="#FFFFFF"/><path d="M120 660 L 450 660"/>')
    art += hand_txt(150, 640, 'SATURDAY', 40) + hand_txt(160, 820, '11:04', 110, NAVY)
    art += g('<rect x="600" y="580" width="330" height="440" rx="10" fill="#FFFFFF"/><path d="M600 660 L 930 660"/>')
    art += hand_txt(630, 640, 'MONDAY', 40) + hand_txt(640, 820, '12:00', 110, BLUE)
    art += hand_txt(630, 920, 'running on empty', 36, BLUE)
    art += g('<path d="M470 800 L 580 800 M 560 782 L 580 800 L 560 818" stroke="#245BA3"/>')
    art += g('<path d="M140 1080 Q 300 1040 460 1080" opacity=".5"/>') + hand_txt(150, 1120, 'slept in to recharge', 32, BLUE)
    if v == 'W':
        art += g('<circle cx="820" cy="1100" r="26"/><circle cx="850" cy="1100" r="26"/><circle cx="880" cy="1100" r="26"/>') + hand_txt(700, 1170 - 20, '', 1)
    else:
        art += g('<circle cx="860" cy="1100" r="30" fill="#FFFFFF"/><path d="M860 1100 L 860 1082 M 860 1100 L 874 1108"/><path d="M830 1070 L 830 1040 L 890 1040 L 890 1070 M 830 1130 L 830 1160 L 890 1160 L 890 1130"/>')
    return art

def calendar_scene(v):
    art = g('<rect x="140" y="560" width="800" height="560" rx="10" fill="#FFFFFF"/><path d="M140 640 L 940 640"/>'
            + ''.join(f'<path d="M{140+i*114} 640 L {140+i*114} 1120" opacity=".3"/>' for i in range(1, 7))
            + ''.join(f'<path d="M140 {640+j*120} L 940 {640+j*120}" opacity=".3"/>' for j in range(1, 4)))
    art += hand_txt(170, 615, 'DECEMBER', 40)
    items = [(160, 720, 'dinner, Ritu' if v == 'W' else 'dinner, Sameer'), (500, 840, 'movie'), (270, 960, 'badminton')]
    for x, y, t in items:
        art += hand_txt(x, y, t, 32) + g(f'<path d="M{x-6} {y-10} L {x + 16*len(t)} {y-14}" stroke-width="3.4"/>')
    art += hand_txt(700, 1080, 'cancelled ×3', 36, BLUE)
    return art

def drawer_scene(v):
    art = g('<path d="M120 700 L 960 700 L 960 1080 L 120 1080 Z" fill="#FFFFFF"/><path d="M120 700 L 200 620 L 880 620 L 960 700"/>'
            '<path d="M480 1020 L 600 1020" stroke-width="6"/>')
    art += g('<rect x="200" y="640" width="120" height="150" rx="16" fill="#DDEBE3"/><rect x="215" y="610" width="90" height="34" rx="6"/>')
    art += hand_txt(212, 730, 'gummies', 28)
    art += g(''.join(f'<rect x="{360+i*80}" y="640" width="60" height="150" rx="12" fill="#E3EAF4"/><path d="M{360+i*80} 680 L {420+i*80} 680" opacity=".5"/>' for i in range(3)))
    art += g('<path d="M640 760 L 760 740 L 770 790 L 650 810 Z" fill="#FFFFFF"/><path d="M780 770 L 880 752 L 890 800 L 790 818 Z" fill="#FFFFFF"/>')
    art += hand_txt(650, 860, 'electrolyte sachets', 30, BLUE) + hand_txt(360, 840, 'energy drinks', 30, BLUE)
    art += hand_txt(170, 1130, 'office drawer, Thursday', 32, BLUE)
    if v == 'W':
        art += g('<path d="M220 880 Q 260 840 300 880 Q 260 920 220 880 Z" fill="#E3EAF4"/><path d="M240 870 L 280 890 M 240 890 L 280 870"/>') + hand_txt(320, 900, 'hair clip, lip balm', 28, BLUE)
    else:
        art += g('<path d="M220 860 L 260 850 L 300 990 L 280 1000 L 250 990 Z" fill="#E3EAF4"/>') + hand_txt(320, 940, 'spare tie', 28, BLUE)
    return art

def reports_scene(v):
    art = g('<rect x="120" y="580" width="480" height="520" rx="6" fill="#FFFFFF"/>'
            + ''.join(f'<path d="M160 {680+i*56} L 520 {680+i*56}" opacity=".45"/>' for i in range(6)))
    art += hand_txt(150, 640, 'Blood report', 40)
    art += f'<g transform="rotate(-12 420 960)"><rect x="300" y="910" width="250" height="90" rx="10" fill="none" stroke="{GREEN}" stroke-width="5"/>' \
           f'<text x="330" y="972" font-family="Inter" font-weight="700" font-size="44" fill="{GREEN}">NORMAL</text></g>'
    art += note(650, 640, ['still tired', 'by 4 p.m.'], 280, 4, 40)
    art += tote(700, 900) if v == 'W' else laptop_bag(680, 920)
    return art

# ---------- shared ----------
def mito_art():
    art = g('<path d="M160 640 C 120 760, 160 1000, 330 1060 C 520 1120, 820 1080, 900 920 C 960 780, 880 620, 700 600 C 520 580, 220 560, 160 640 Z" fill="#FFFFFF"/>')
    for (x, y, r) in [(360, 760, -15), (620, 720, 10), (520, 920, -5)]:
        art += g(f'<g transform="rotate({r} {x} {y})"><ellipse cx="{x}" cy="{y}" rx="110" ry="55" fill="#E3EAF4"/>'
                 f'<path d="M{x-80} {y} q 20 -30 40 0 t 40 0 t 40 0 t 40 0" /></g>')
    art += ''.join(f'<circle cx="{x}" cy="{y}" r="8" fill="{GREEN}"/>' for x, y in [(250, 640), (210, 700), (900, 820), (940, 760), (860, 1060), (800, 1100)])
    art += g('<path d="M740 860 l 0 -26 M 727 847 l 26 0 M 731 838 l 18 18 M 749 838 l -18 18"/>')
    art += hand_txt(420, 640, 'mitochondria', 34) + hand_txt(700, 900, 'energy (ATP)', 32, BLUE)
    art += hand_txt(130, 1135, '● B vitamins · magnesium · NAD+', 34, GREEN)
    return art

def causes_art():
    art = ''
    quads = [(120, 560, 'sleep', 'moon'), (560, 560, 'stress', 'cloud'), (120, 850, 'mood', 'face'), (560, 850, 'nutrients', 'dots')]
    for x, y, lab, icon in quads:
        art += g(f'<rect x="{x}" y="{y}" width="400" height="270" rx="14" fill="#FFFFFF"/>')
        cx, cy = x + 120, y + 140
        if icon == 'moon':
            art += g(f'<path d="M{cx+30} {cy-60} A 70 70 0 1 0 {cx+40} {cy+50} A 55 55 0 1 1 {cx+30} {cy-60} Z" fill="#E3EAF4"/>')
        if icon == 'cloud':
            art += g(f'<path d="M{cx-60} {cy+30} C {cx-90} {cy+30}, {cx-90} {cy-20}, {cx-50} {cy-20} C {cx-40} {cy-70}, {cx+30} {cy-70}, {cx+40} {cy-30} C {cx+90} {cy-40}, {cx+100} {cy+30}, {cx+50} {cy+30} Z" fill="#E3EAF4"/>'
                     f'<path d="M{cx-20} {cy+50} l -10 30 M {cx+20} {cy+50} l -10 30"/>')
        if icon == 'face':
            art += g(f'<circle cx="{cx}" cy="{cy}" r="62" fill="#E3EAF4"/><circle cx="{cx-22}" cy="{cy-12}" r="5" fill="#0D3364"/><circle cx="{cx+22}" cy="{cy-12}" r="5" fill="#0D3364"/>'
                     f'<path d="M{cx-26} {cy+26} L {cx+26} {cy+26}"/>')
        if icon == 'dots':
            art += ''.join(f'<circle cx="{cx+dx}" cy="{cy+dy}" r="12" fill="{GREEN}" opacity="{op}"/>' for dx, dy, op in [(-40, -30, 1), (0, -40, .8), (40, -20, .5), (-20, 20, .9), (30, 30, .35)])
        art += hand_txt(x + 220, y + 150, lab, 44)
    art += hand_txt(130, 1160 - 20, 'e.g. B12, vitamin D, iron', 30, GREEN) if False else ''
    return art

def plan_art():
    items = ['Sleep and stress', 'History and reports', 'B12, vitamin D, iron', 'Tests only if needed']
    return (f'<g transform="rotate(-3 540 720)"><rect x="230" y="530" width="620" height="400" rx="6" fill="#FFFFFF" stroke="{NAVY}" stroke-width="2"/>'
            f'<rect x="230" y="530" width="620" height="34" fill="#E3EAF4"/>' + hand_txt(262, 612, 'Energy plan', 46)
            + ''.join(hand_txt(272, 680 + i * 64, t, 36) for i, t in enumerate(items))
            + ''.join(f'<path d="M760 {658+i*64} L 776 {674+i*64} L 810 {640+i*64}" {P.replace(NAVY, GREEN)} stroke-width="5"/>' for i in range(4)) + '</g>')

C1 = {
 'H01': ('Read it three times. Still didn\'t land.', 'A sweet bite gives a short lift. <b>Steady energy is made inside cells, all day.</b>', email_scene, 'Source: Nelson &amp; Cox, Lehninger Principles of Biochemistry'),
 'H02': ('The gym bag went to work and back. Again.', 'Evening plans slip when energy runs out <b>before the day does.</b>', gymbag_scene, ''),
 'H03': ('Slept in Saturday. Tired by Monday noon.', 'Extra weekend sleep helps, <b>but it rarely clears a weekday energy gap.</b>', saturday_scene, 'Source: Depner et al. 2019, Current Biology'),
 'H04': ('Third plan cancelled this month. Not for lack of wanting.', 'Low energy quietly edits the calendar. <b>Social plans usually go first.</b>', calendar_scene, ''),
 'H05': ('A drawer full of quick fixes.', 'Gummies and energy drinks give a short lift. <b>They don\'t show what\'s draining energy.</b>', drawer_scene, ''),
 'H06': ('Reports normal. Energy isn\'t.', 'Normal reports are good news. <b>A doctor can still look at sleep, stress and nutrients together.</b>', reports_scene, ''),
}
SEQ = {'H01': ['mito', 'cause'], 'H02': ['cause'], 'H03': ['cause'], 'H04': ['mito'], 'H05': ['mito'], 'H06': ['cause']}

def shared(name, city=None):
    if name == 'mito':
        return page('Energy is made inside cells.', 'Mitochondria turn food into energy. <b>They need B vitamins, magnesium and NAD+ to do it.</b>', mito_art(),
                    'Sources: Kennedy 2016, Nutrients; Verdin 2015, Science')
    if name == 'cause':
        return page('Tiredness rarely has one cause.', 'Sleep, stress, mood and low nutrients like B12 or vitamin D <b>can all play a part.</b>', causes_art(),
                    'Source: Maisel et al. 2021, BMJ')
    if name == 'plan':
        return page('ALIV plans energy care around you.', 'Doctor-led, starting with your history and reports. <b>IV nutrient therapy only if it fits your plan.</b>', plan_art(), close=city)

def main():
    out = {}
    for h, (head, txt, scene, src) in C1.items():
        for v in 'WM':
            out[f'{h}{v}_card1'] = page(head, txt, scene(v), src)
    for n in ['mito', 'cause']:
        out[f'shared_{n}'] = shared(n)
    for c in ['Pune', 'Mumbai']:
        out[f'plan_{c}'] = shared('plan', c)
    out['shared_why'] = why_card()
    for k, v in out.items():
        open(os.path.join(HERE, f'{k}.html'), 'w').write(v)
    print(len(out))

if __name__ == '__main__':
    main()
