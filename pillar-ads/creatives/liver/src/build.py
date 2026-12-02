"""Liver pillar cards. Reuses the shared drawing kit from the Weight builder."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'weight', 'src'))
from build import page, g, hand_txt, keys, laptop_bag, tote, P, NAVY, GREEN, BLUE, why_card  # noqa: E402

def note(x, y, lines, w=260, rot=-4, size=36):
    h = 40 + 48 * len(lines)
    return (f'<g transform="rotate({rot} {x+w/2} {y+h/2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#DDEBE3" stroke="{GREEN}" stroke-width="1.6"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="16" fill="#C9DECF"/>'
            + ''.join(hand_txt(x + 20, y + 60 + i * 48, t, size) for i, t in enumerate(lines)) + '</g>')

def persona(v, x=760, y=960):
    if v == 'W':
        return tote(x, y - 60) if y < 1000 else g(f'<circle cx="{x}" cy="{y}" r="24"/><circle cx="{x+28}" cy="{y}" r="24"/><circle cx="{x+56}" cy="{y}" r="24"/>')
    return keys(x, y)

LIVER = ('M180 700 C 300 620, 620 600, 860 650 C 920 670, 930 740, 880 790 C 760 900, 520 980, 360 1000 '
         'C 260 1010, 200 960, 230 900 C 250 860, 300 840, 330 820 C 260 800, 170 780, 180 700 Z')

def liver(fill='#FFFFFF', dx=0, dy=0, s=1.0):
    return f'<g transform="translate({dx} {dy}) scale({s})">' + g(f'<path d="{LIVER}" fill="{fill}"/><path d="M560 640 C 540 720, 520 800, 470 900" opacity=".35"/>') + '</g>'

# ---------- card 1 scenes ----------
def december(v):
    art = g('<rect x="120" y="560" width="840" height="520" rx="10" fill="#FFFFFF"/><path d="M120 640 L 960 640"/>'
            + ''.join(f'<path d="M{120+i*120} 640 L {120+i*120} 1080" opacity=".3"/>' for i in range(1, 7))
            + ''.join(f'<path d="M120 {640+j*110} L 960 {640+j*110}" opacity=".3"/>' for j in range(1, 4)))
    art += hand_txt(150, 615, 'DECEMBER', 40)
    cells = [(140, 700), (380, 700), (620, 700), (260, 810), (500, 810), (860, 810), (140, 920), (380, 920), (740, 920)]
    art += ''.join(hand_txt(x, y, 'dinner', 30) for x, y in cells)
    art += g('<circle cx="905" cy="1030" r="40" stroke="#045332" stroke-width="4"/>') + hand_txt(880, 1042, '1', 40, GREEN)
    art += hand_txt(460, 1130, 'Jan: liver check-up', 38, GREEN)
    return art + persona(v, 860, 1085)

def monday(v):
    art = g('<rect x="130" y="600" width="380" height="460" rx="12" fill="#FFFFFF"/><path d="M130 680 L 510 680"/>')
    art += hand_txt(160, 660, 'MONDAY, 9 a.m.', 38)
    art += hand_txt(170, 760, 'standup', 36) + hand_txt(170, 830, 'client call', 36) + hand_txt(170, 900, 'review', 36)
    art += g('<path d="M600 1060 L 600 820 Q 600 780 640 780 L 760 780 Q 800 780 800 820 L 800 1060 Z" fill="#E3EAF4"/><path d="M640 780 L 640 740 L 760 740 L 760 780"/>')
    art += hand_txt(612, 900, 'detox', 34) + hand_txt(612, 940, 'tea', 34)
    art += g('<circle cx="880" cy="1000" r="54" fill="#FFFFFF"/><path d="M856 980 Q 880 960 904 980"/><circle cx="880" cy="1000" r="20" fill="#DDEBE3"/>')
    art += hand_txt(820, 1100, 'lemon water', 32, BLUE)
    return art + persona(v, 580, 1085)

def report_line(v, line, title='Liver function test'):
    art = g('<rect x="120" y="570" width="520" height="540" rx="6" fill="#FFFFFF"/>'
            + ''.join(f'<path d="M160 {700+i*58} L 560 {700+i*58}" opacity=".45"/>' for i in (0, 1, 3, 4, 5)))
    art += hand_txt(150, 640, title, 40)
    art += '<rect x="148" y="786" width="460" height="52" fill="#C9DECF" opacity=".9"/>'
    art += f'<text x="162" y="822" font-family="Inter" font-weight="600" font-size="30" fill="{NAVY}">{line}</text>'
    art += g('<path d="M140 846 Q 380 858 620 842" stroke="#045332" stroke-width="4"/>')
    art += (tote(720, 760) if v == 'W' else laptop_bag(700, 780))
    art += note(690, 960, ['look closer'], 240, 4, 38)
    return art

def ultrasound(v):
    art = g('<rect x="120" y="570" width="520" height="540" rx="6" fill="#1D3A5F"/>')
    art += f'<g transform="translate(170 640)"><path d="M210 0 L 0 360 Q 210 420 420 360 Z" fill="#2E4E78" stroke="#8FA7C7" stroke-width="2"/></g>'
    art += f'<text x="150" y="1080" font-family="Inter" font-weight="600" font-size="28" fill="#F8F7F4">Impression: grade 1 fatty liver</text>'
    art += (tote(720, 760) if v == 'W' else laptop_bag(700, 780))
    art += note(690, 960, ['ask what', 'it means'], 240, 4, 38)
    return art

def detox_shelf(v):
    art = g('<path d="M120 900 L 960 900 M 120 900 L 120 914 L 960 914 L 960 900"/>')
    for i, (x, lab) in enumerate([(160, 'detox'), (330, 'cleanse'), (500, 'liver tonic')]):
        art += g(f'<rect x="{x}" y="700" width="140" height="200" rx="10" fill="#{"E3EAF4" if i != 1 else "DDEBE3"}"/><path d="M{x} 750 L {x+140} 750"/>')
        art += hand_txt(x + 12, 820, lab, 30)
    art += g('<rect x="700" y="760" width="230" height="140" rx="6" fill="#FFFFFF"/><path d="M720 800 L 900 800 M 720 840 L 880 840" opacity=".45"/>')
    art += hand_txt(712, 790, 'check-up 2025', 26) + hand_txt(712, 880, 'check-up 2026', 26, BLUE)
    art += hand_txt(140, 990, 'same line, two years running', 34, BLUE)
    return art + persona(v, 200, 1080)

def work_dinners(v):
    art = ''
    for i, (x, y, r) in enumerate([(160, 640, -6), (380, 620, 4), (600, 650, -3)]):
        art += f'<g transform="rotate({r} {x+110} {y+170})">' + g(f'<rect x="{x}" y="{y}" width="220" height="340" rx="10" fill="#E3EAF4"/><path d="M{x+30} {y+60} L {x+190} {y+60}" opacity=".5"/>') + \
            hand_txt(x + 30, y + 130, ['Tue', 'Thu', 'Fri'][i], 40) + hand_txt(x + 30, y + 180, ['client', 'team', 'vendor'][i], 32) + '</g>'
    art += hand_txt(170, 1060, 'three dinner bills, one week', 36, BLUE)
    art += g('<rect x="820" y="900" width="140" height="84" rx="6" fill="#FFFFFF"/><path d="M840 930 L 940 930 M 840 954 L 910 954" opacity=".5"/>')
    return art + persona(v, 860, 1085)

# ---------- shared ----------
def glut_art():
    art = liver()
    art += ''.join(f'<circle cx="{x}" cy="{y}" r="10" fill="{GREEN}" opacity="{o}"/>' for x, y, o in
                   [(300, 760, 1), (360, 820, 1), (430, 740, 1), (500, 800, .9), (560, 720, .8), (640, 780, .6), (700, 700, .45), (760, 760, .3)])
    art += g(''.join(f'<path d="M{x} {y} l 0 -22 M {x-11} {y-11} l 22 0"/>' for x, y in [(820, 720), (780, 830), (860, 800)]))
    art += hand_txt(220, 600, 'glutathione: the liver\'s own antioxidant', 32, GREEN)
    art += hand_txt(640, 1040, 'late nights and alcohol', 30, BLUE) + hand_txt(640, 1074, 'use it up faster', 30, BLUE)
    return art

def fatty_art():
    art = liver('#FFFFFF')
    art += ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#E3EAF4" stroke="{NAVY}" stroke-width="2"/>' for x, y, r in
                   [(320, 760, 26), (400, 820, 18), (480, 740, 22), (560, 800, 16), (640, 720, 20), (700, 780, 14), (380, 900, 16)])
    art += hand_txt(220, 600, 'small fat droplets inside liver cells', 32)
    art += hand_txt(600, 1040, 'often no symptoms', 34, BLUE)
    return art

def plan_art():
    items = ['Reports: SGPT, GGT', 'Ultrasound if needed', 'Food, sleep, alcohol', 'IV support if it fits']
    return (f'<g transform="rotate(-3 540 720)"><rect x="230" y="530" width="620" height="400" rx="6" fill="#FFFFFF" stroke="{NAVY}" stroke-width="2"/>'
            f'<rect x="230" y="530" width="620" height="34" fill="#E3EAF4"/>' + hand_txt(262, 612, 'Liver plan', 46)
            + ''.join(hand_txt(272, 680 + i * 64, t, 36) for i, t in enumerate(items))
            + ''.join(f'<path d="M760 {658+i*64} L 776 {674+i*64} L 810 {640+i*64}" {P.replace(NAVY, GREEN)} stroke-width="5"/>' for i in range(4)) + '</g>')

C1 = {
 'H01': ('December: nine dinners. January: a check-up.', 'The liver handles every late dinner quietly. <b>A January check-up shows how it is coping.</b>', december, ''),
 'H02': ('Weekend done. Monday feels heavy.', 'Lemon water and detox teas feel cleansing. <b>Lasting liver support starts with reports and habits.</b>', monday, ''),
 'H03': ('One line on the check-up: SGPT 68.', 'A raised liver enzyme is worth a closer look, <b>with a doctor and your full reports.</b>', lambda v: report_line(v, 'SGPT (ALT) 68 U/L'), ''),
 'H04': ('The ultrasound said grade 1 fatty liver.', 'Fatty liver is common and often silent. <b>A doctor-led plan looks at food, movement and reports.</b>', ultrasound, 'Source: Younossi et al. 2016, Hepatology'),
 'H05': ('Detox teas on the shelf. Same report next year.', 'Detox teas have little evidence behind them. <b>A doctor-led plan looks at what does.</b>', detox_shelf, 'Source: Klein &amp; Kiat 2015, J Hum Nutr Diet'),
 'H06': ('Client dinner Tuesday. Team dinner Friday.', 'Work dinners add up. <b>The liver keeps working long after the table clears.</b>', work_dinners, ''),
}
SEQ = {'H01': ['glut', 'fatty'], 'H02': ['glut'], 'H03': ['fatty'], 'H04': ['fatty'], 'H05': ['glut'], 'H06': ['glut']}

def shared(name, city=None):
    if name == 'glut':
        return page("The liver's own antioxidant gets used up.", 'Glutathione helps the liver neutralise toxins. <b>Alcohol and late nights use it up faster.</b>', glut_art(), 'Source: Lu 2013, Biochim Biophys Acta')
    if name == 'fatty':
        return page('Fat can build up in the liver quietly.', 'About one in four adults has fatty liver. <b>Many feel nothing.</b>', fatty_art(), 'Source: Younossi et al. 2016, Hepatology')
    if name == 'plan':
        return page("ALIV starts with a doctor's liver check.", 'Reports, ultrasound if needed, and habits, including drinking less. <b>IV support only if it fits.</b>', plan_art(), close=city)

def main():
    out = {}
    for h, (head, txt, scene, src) in C1.items():
        for v in 'WM':
            out[f'{h}{v}_card1'] = page(head, txt, scene(v), src)
    for n in ['glut', 'fatty']:
        out[f'shared_{n}'] = shared(n)
    for c in ['Pune', 'Mumbai']:
        out[f'plan_{c}'] = shared('plan', c)
    out['shared_why'] = why_card()
    for k, v in out.items():
        open(os.path.join(HERE, f'{k}.html'), 'w').write(v)
    print(len(out))

if __name__ == '__main__':
    main()
