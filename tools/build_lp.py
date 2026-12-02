#!/usr/bin/env python3
"""ALIV service landing page builder.

One template, one content file per service:
    python3 tools/build_lp.py content/gut.json
writes landing-pages/lp-<slug>/index.html (+ img/, fonts/) and preview/LATEST-lp-<slug>-preview.html
(single file: images inlined, tracking removed, gtag/fbq stubbed; all page scripts kept).

Page = 10 sections: 1 hero (problem only) - 2 self-check - 3 what's going on (one visual) - 4 research
- 5 basics first - 6 how ALIV does it (pillars, Listen. Plan. Review., tests) - 7 safety - 8 why ALIV
- 9 form - 10 FAQ, references, footer. Two forms only: main + floating pop-up.
"""
import base64, html, json, os, re, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TPL = os.path.join(ROOT, 'template', 'lp')
SHARED = os.path.join(ROOT, 'landing-pages', 'lp-weight-management')  # source of brand images
E = html.escape


def cite(nums):
    return ''.join(f'<a class="cite" href="#refs">{n}</a>' for n in str(nums).split(',') if n) if nums else ''


def tracking():
    s = open(os.path.join(SHARED, 'index.html'), encoding='utf8').read()
    a = s.index('<!-- ===== Tracking'); b = s.index('</noscript>', a) + len('</noscript>')
    return s[a:b]


def form(c, pos, fid):
    opts = ''.join(f'<option>{E(o)}</option>' for o in c['form']['interest'])
    hidden = ''.join(f'<input type="hidden" name="{k}" value="">' for k in ('readiness', 'loop', 'utm_source', 'utm_campaign', 'utm_content'))
    return f'''<form method="post" class="lead-form" id="{fid}" novalidate>
  <input type="hidden" name="source" value="lp-{c['slug']}"><input type="hidden" name="form_position" value="{pos}">{hidden}
  <label for="{fid}n">Name</label><input id="{fid}n" name="name" type="text" autocomplete="name" required maxlength="80">
  <label for="{fid}p">Phone</label><input id="{fid}p" name="phone" type="tel" autocomplete="tel" required inputmode="numeric" pattern="[0-9]{{10}}" maxlength="10">
  <label for="{fid}c">City</label><select id="{fid}c" name="city" required><option>Pune</option><option>Mumbai</option><option>Other</option></select>
  <label for="{fid}i">What would you like help with?</label><select id="{fid}i" name="interest" required>{opts}</select>
  <div class="alert" hidden></div>
  <button class="btn" type="submit" name="submit" value="1">{E(c['form']['button'])}</button>
</form>'''


def build(path):
    c = json.load(open(path, encoding='utf8'))
    slug = c['slug']; out = os.path.join(ROOT, 'landing-pages', f'lp-{slug}'); os.makedirs(out, exist_ok=True)
    art = lambda name: open(os.path.join(TPL, 'art', name), encoding='utf8').read()
    S = []
    # 1 hero: the problem only (no ALIV, no booking button)
    h = c['hero']
    S.append(f'''<header class="wrap hero">
  <div class="rv in"><span class="eyebrow">{E(h['eyebrow'])}</span>
    <h1 style="margin-top:14px">{E(h['h1'])} <em id="heroEm">{E(h['em'])}</em></h1>
    <p class="lead">{E(h['lead'])}</p>
    <div class="cta"><a class="ghost" href="#check">{E(h['cta'])} &darr;</a></div></div>
  <div class="hero-art" aria-hidden="true">{art(h['art'])}</div>
</header>''')
    # 2 self-check
    k = c['check']
    items = ''.join(f'<label><input type="checkbox" data-tip="{E(i["tip"])}"><span>{E(i["t"])}{cite(i.get("cite"))}</span></label>' for i in k['items'])
    S.append(f'''<section id="check" class="alt"><div class="wrap">
  <div class="sec-h rv"><span class="eyebrow">{E(k['eyebrow'])}</span><h2>{E(k['h2'])}</h2><p class="lead">{E(k['lead'])}</p></div>
  <div class="chk" id="chk"><div class="chk-list">{items}</div>
    <div class="chk-out" id="chkOut" aria-live="polite"><b id="chkN">0 of {len(k['items'])}</b><div class="lvl" id="chkLvl"></div>
      <div class="chk-bar"><i></i></div><p class="next" id="chkNext"></p>
      <p class="next" style="margin-top:12px;font-size:.88rem">{E(k['note'])} <a href="#book">{E(k['link'])}</a></p></div></div>
</div></section>''')
    # 3 what's going on: one visual + tabs
    x = c['explain']
    tabs = ''.join(f'<button type="button" aria-pressed="false">{E(t["tab"])}</button>' for t in x['tabs'])
    S.append(f'''<section id="what" class="dark"><div class="wrap">
  <div class="sec-h rv"><span class="eyebrow">{E(x['eyebrow'])}</span><h2>{E(x['h2'])}</h2><p class="lead">{E(x['lead'])}</p></div>
  <div class="ex" id="ex"><div class="ex-vis" data-k="{x['tabs'][0]['k']}">{art(x['art'])}</div>
    <div><div class="ex-tabs" role="group" aria-label="{E(x['h2'])}">{tabs}</div><div class="ex-card" aria-live="polite"></div>
    <p class="note" style="color:#8FB5AD;margin-top:12px">{E(x['caption'])}</p></div></div>
</div></section>''')
    # 4 research
    r = c['research']; tier = {'Strong': 't-strong', 'Mixed': 't-mixed', 'Early': 't-early'}
    cards = ''.join(f'<div class="card rv"><span class="tier {tier[e["tier"]]}">{E(e["tier"])} evidence</span><h3>{E(e["h"])}</h3><p>{E(e["p"])}{cite(e["cite"])}</p></div>' for e in r['cards'])
    S.append(f'''<section id="research"><div class="wrap">
  <div class="sec-h rv"><span class="eyebrow">{E(r['eyebrow'])}</span><h2>{E(r['h2'])}</h2><p class="lead">{E(r['lead'])}</p></div>
  <div class="ev">{cards}</div><p class="note" style="margin-top:16px">{E(r['key'])}</p>
</div></section>''')
    # 5 basics first
    b = c['base']
    hab = ''.join(f'<div class="card rv"><span class="tag">{E(i["tag"])}</span><h3 style="margin-top:6px">{E(i["h"])}</h3><p style="margin:0">{E(i["p"])}{cite(i.get("cite"))}</p></div>' for i in b['habits'])
    S.append(f'''<section id="base" class="alt"><div class="wrap">
  <div class="sec-h rv"><span class="eyebrow">{E(b['eyebrow'])}</span><h2>{E(b['h2'])}</h2><p class="lead">{E(b['lead'])}</p></div>
  <div class="base">{hab}</div>
</div></section>''')
    # 6 how ALIV does it
    w = c['how']
    pil = ''.join(f'<div><b>{E(p[0])}</b>{E(p[1])}</div>' for p in w['pillars'])
    st = ''.join(f'<div class="card rv"><h3>{E(s[0])}</h3><p style="margin:0">{E(s[1])}</p></div>' for s in w['steps'])
    ts = ''.join(f'<li><b>{E(t[0])}</b>{E(t[1])}</li>' for t in w['tests'])
    S.append(f'''<section id="how"><div class="wrap">
  <div class="sec-h rv"><span class="eyebrow">{E(w['eyebrow'])}</span><h2>Listen. Plan. Review.</h2><p class="lead">{E(w['lead'])}</p></div>
  <div class="pillars rv">{pil}</div><div class="steps">{st}</div>
  <div class="tests rv"><h3>{E(w['tests_h'])}</h3><ul>{ts}</ul><p class="note">{E(w['tests_note'])}</p></div>
</div></section>''')
    # 7 safety
    sf = c['safety']
    sitems = ''.join(f'<div class="card"><h3>{E(i[0])}</h3><p style="margin:0">{E(i[1])}</p></div>' for i in sf['items'])
    urg = ''.join(f'<li>{E(i)}</li>' for i in sf['urgent'])
    S.append(f'''<section id="safety" class="alt"><div class="wrap">
  <div class="sec-h rv"><span class="eyebrow">Safety</span><h2>{E(sf['h2'])}</h2></div>
  <div class="safe"><div class="card urgent"><h3>{E(sf['urgent_h'])}</h3><ul>{urg}</ul></div>{sitems}</div>
</div></section>''')
    # 8 why ALIV
    a = c['aliv']
    cr = ''.join(f'<div><b>{E(x[0])}</b>{E(x[1])}</div>' for x in a['creds'])
    tm = ''.join(f'<figure class="member"><img src="img/team/{m["img"]}" alt="{E(m["name"])}" width="480" height="360" loading="lazy" decoding="async"><div><b>{E(m["name"])}</b><span>{E(m["role"])}</span><em>{E(m["for"])}</em></div></figure>' for m in a['team'])
    gl = ''.join(f'<img src="img/gallery/{g[0]}" alt="{E(g[1])}" width="1400" height="933" loading="lazy" decoding="async">' for g in a['gallery'])
    pr = ''.join(f'<img src="img/press/{p}" alt="{p.split(".")[0].replace("-", " ").title()}" loading="lazy" decoding="async" width="120" height="40">' for p in a['press'])
    proof = f'<p class="proof">{E(a["proof"])}</p>' if a.get('proof') else ''
    S.append(f'''<section id="aliv"><div class="wrap">
  <div class="sec-h rv"><span class="eyebrow">Why ALIV</span><h2>{E(a['h2'])}</h2><p class="lead">{E(a['lead'])}</p></div>
  <div class="creds rv">{cr}</div><div class="team">{tm}</div>{proof}<div class="gal">{gl}</div>
  <p class="note" style="text-align:center;margin-top:26px">As featured in</p><div class="press">{pr}</div>
</div></section>''')
    # 9 form
    f = c['form']
    walk = ''.join(f'<li>{E(i)}</li>' for i in f['walkaway'])
    clin = ''.join(f'<div><b>{E(x[0])}</b><br>{E(x[1])}</div>' for x in c['clinics'])
    wa = c.get('whatsapp', '917719988811')
    S.append(f'''<section id="book" class="alt"><div class="wrap book">
  <div class="rv"><span class="eyebrow">Book</span><h2 style="margin-top:10px">{E(f['h2'])}</h2><p class="lead">{E(f['lead'])}</p>
    <h3 style="margin-top:22px">{E(f['walk_h'])}</h3><ul class="walk">{walk}</ul>
    <a class="wa-btn" href="https://wa.me/{wa}?text={E(f['wa_text'])}" target="_blank" rel="noopener">Prefer WhatsApp? Message us &rarr;</a>
    <div class="clinics">{clin}</div></div>
  <div class="card">{form(c, 'main', 'fm')}<p class="disc">{E(f['privacy'])}</p></div>
</div></section>''')
    # 10 FAQ + references
    fq = ''.join(f'<details><summary>{E(q[0])}</summary><p>{E(q[1])}</p></details>' for q in c['faq'])
    rf = ''.join(f'<li id="r{i + 1}">{E(x[0])} <a href="https://doi.org/{x[1]}" target="_blank" rel="noopener">doi:{x[1]}</a></li>' for i, x in enumerate(c['refs']))
    S.append(f'''<section id="faq"><div class="wrap">
  <div class="sec-h rv"><span class="eyebrow">FAQ</span><h2>The ones people actually ask.</h2></div><div class="faq">{fq}</div>
  <div class="refs" id="refs"><h3 style="margin-top:36px">References</h3><ol>{rf}</ol><p class="disc">{E(c['disclaimer'])}</p></div>
</div></section>''')

    page = open(os.path.join(TPL, 'shell.html'), encoding='utf8').read()
    lp_js = {'swaps': c['hero'].get('swaps', {}), 'levels': k['levels'], 'tabs': [{'k': t['k'], 't': t['t'], 'p': t['p']} for t in x['tabs']]}
    page = (page.replace('{{TITLE}}', E(c['title'])).replace('{{DESC}}', E(c['description'])).replace('{{TRACKING}}', tracking())
            .replace('{{CSS}}', open(os.path.join(TPL, 'base.css'), encoding='utf8').read())
            .replace('{{SECTIONS}}', '\n'.join(S)).replace('{{QUICKFORM}}', form(c, 'floating', 'fq'))
            .replace('{{WA}}', wa).replace('{{LPDATA}}', json.dumps(lp_js, ensure_ascii=False))
            .replace('{{JS}}', open(os.path.join(TPL, 'base.js'), encoding='utf8').read()))
    open(os.path.join(out, 'index.html'), 'w', encoding='utf8').write(page)

    # copy only the images this page uses (+ fonts)
    used = set(re.findall(r'(?:img|fonts)/[\w./-]+\.(?:webp|png|jpg|woff2)', page))
    for u in used:
        src = os.path.join(SHARED, u); dst = os.path.join(out, u)
        if os.path.isfile(src) and not os.path.isfile(dst): os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copy(src, dst)
    missing = [u for u in used if not os.path.isfile(os.path.join(out, u))]

    # preview: inline assets, strip only the tracking block, stub gtag/fbq
    p = page.replace(tracking(), '<script>window.gtag=function(){};window.fbq=function(){};</script>')
    mime = {'webp': 'image/webp', 'png': 'image/png', 'jpg': 'image/jpeg', 'woff2': 'font/woff2'}
    p = re.sub(r'(?<![\w/:.])(?:img|fonts)/[\w./-]+\.(?:webp|png|jpg|woff2)',
               lambda m: 'data:%s;base64,%s' % (mime[m.group(0).rsplit('.', 1)[1]], base64.b64encode(open(os.path.join(out, m.group(0)), 'rb').read()).decode()) if os.path.isfile(os.path.join(out, m.group(0))) else m.group(0), p)
    pv = os.path.join(ROOT, 'preview', f'LATEST-lp-{slug}-preview.html'); open(pv, 'w', encoding='utf8').write(p)
    raw = sum(os.path.getsize(os.path.join(out, u)) for u in used if os.path.isfile(os.path.join(out, u)) and '/gallery/' not in u and '/team/' not in u and '/press/' not in u)
    print(f'lp-{slug}: html {len(page) // 1024} KB, first-load assets ~{raw // 1024} KB (fonts+logo+hero), preview {len(p) // 1024} KB, missing {missing}')


if __name__ == '__main__':
    for p in sys.argv[1:] or [os.path.join(ROOT, 'content', 'gut.json')]:
        build(p)
