import re
W='/home/user/MARKETING/landing-pages/lp-weight-management/index.html'
D='/home/user/MARKETING/landing-pages/lp-nad/design-v1.html'
OUT='/home/user/MARKETING/landing-pages/lp-nad/index.html'
w=open(W,encoding='utf8').read(); L=w.split('\n'); d=open(D,encoding='utf8').read()
def lines(a,b): return '\n'.join(L[a-1:b])
def js_block(c):
    i=w.index(c); return w[i:w.index('})();',i)+5]
TRACK=lines(15,51)
DCSS=d[d.index('<style>')+7:d.index('</style>')]
DJS=d[d.index('<script>')+8:d.index('</script>')]
# components lifted from the weight page (light theme bits)
COMP='\n'.join([lines(251,262),lines(270,275),lines(299,309),lines(366,380),lines(466,473),lines(501,501),lines(801,860),lines(878,918),lines(934,937)])
COMP+='\nfooter .btn{display:inline-flex;background:var(--green-700);color:var(--white)}\n'
JS_GALLERY=js_block('/* --- clinic gallery'); JS_MARQ=js_block('/* --- pause the logo marquee'); JS_CNT=js_block('/* --- count-up for credential')
JS_FORMS=js_block('/* --- all lead forms'); JS_MODAL=js_block('/* --- floating button opens')
GX=w[w.index('<div class="gx" id="gx"'):w.index('</div>\n  <div class="creds',w.index('<div class="gx" id="gx"'))].replace('<img class="gx-img" id="gxImg"','<img class="gx-img" id="gxImg" loading="lazy"')
CREDS=w[w.index('<div class="creds rv"'):w.index('<div class="press">')].replace('Markers checked before any plan','Markers checked before any protocol')
PRESS=w[w.index('<div class="press">'):w.index('</section>',w.index('<div class="press">'))]
PRESS=PRESS[:PRESS.index('</div>\n  </div>')+len('</div>\n  </div>')] if '</div>\n  </div>' in PRESS else PRESS
FOOTER=w[w.index('<footer>'):w.index('</footer>')+9]
FOOTER=FOOTER.replace('<a href="#why-stalls">Why the weight stalls</a><a href="#routes">The approach</a>','<a href="#what">What NAD+ is</a><a href="#explored">Where it\'s explored</a><a href="#routes">Oral or injectable</a>')
FOOTER=FOOTER.replace('offering doctor-led weight management at','offering NAD+ therapy at').replace('Weight management page · v0.13','NAD+ page · v1.0').replace('Weight management page · v0.11','NAD+ page · v1.0')
FOOTER=re.sub(r'<div class="legal">.*?</div>','<div class="legal"><strong>Disclaimer.</strong> The information on this page is for educational purposes only and is not medical advice. NAD+ therapy at ALIV is doctor-led and some applications are investigational. It is not intended to diagnose, treat, cure or prevent any disease, is not standard of care, and is offered only after a medical consultation, with informed consent and monitoring. Outcomes vary between individuals and cannot be guaranteed.</div>',FOOTER,flags=re.S)

REFS=[("Massudi H, et al. Age-associated changes in oxidative stress and NAD+ metabolism in human tissue.","PLoS One. 2012;7(7):e42357. Human skin.","10.1371/journal.pone.0042357"),
("Zhu XH, et al. In vivo NAD assay reveals the intracellular NAD contents and redox state in healthy human brain and their age dependences.","PNAS. 2015;112(9):2876-81. Human brain.","10.1073/pnas.1417921112"),
("Janssens GE, et al. Healthy aging and muscle function are positively associated with NAD+ abundance in humans.","Nat Aging. 2022;2(3):254-63. Human muscle.","10.1038/s43587-022-00174-3"),
("Camacho-Pereira J, et al. CD38 dictates age-related NAD decline and mitochondrial dysfunction through an SIRT3-dependent mechanism.","Cell Metab. 2016;23(6):1127-39. Preclinical: mouse and cell models.","10.1016/j.cmet.2016.05.006"),
("Bertoldo MJ, et al. NAD+ repletion rescues female fertility during reproductive aging.","Cell Rep. 2020;30(6):1670-81. Preclinical: animal model.","10.1016/j.celrep.2020.01.058"),
("Martens CR, et al. Chronic nicotinamide riboside supplementation is well-tolerated and elevates NAD+ in healthy middle-aged and older adults.","Nat Commun. 2018;9:1286. Randomised, placebo-controlled crossover trial.","10.1038/s41467-018-03421-7"),
("de Guia RM, et al. Aerobic and resistance exercise training reverses age-dependent decline in NAD+ salvage capacity in human skeletal muscle.","Physiol Rep. 2019;7(12):e14139. Human training study.","10.14814/phy2.14139")]
refs=''.join(f'<li>{a} <i>{b}</i> <a href="https://doi.org/{x}" target="_blank" rel="noopener">doi:{x}</a></li>' for a,b,x in REFS)
def c(n): return f'<a class="cite" href="#refs">{n}</a>'

JOBS=[("Energy","Carries the electrons your mitochondria use to turn food into ATP.",'<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>'),
("DNA repair","The PARP enzymes that fix daily DNA damage run on NAD+ and use it up.",'<path d="M7 3c0 6 10 6 10 12s-10 6-10 6M17 3c0 6-10 6-10 12M8 7h8M8 17h8"/>'),
("Sirtuins","The enzymes most studied in ageing can't work at all without it.",'<circle cx="12" cy="12" r="4"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4"/>'),
("Autophagy","Cells recycle their own worn-out parts, on an NAD+-linked schedule.",'<path d="M20 12a8 8 0 1 1-3-6.2M20 4v5h-5"/>'),
("Senescence","Helps the body manage cells that stop working but won't die off.",'<circle cx="9" cy="9" r="4"/><circle cx="16" cy="16" r="4"/>'),
("Redox balance","The NAD+/NADH ratio tells cells whether to burn fuel or store it.",'<path d="M4 12h16M12 4l8 8-8 8"/>'),
("Body clock","NAD+ runs on a daily cycle and feeds back into sleep.",'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
("Inflammation",f"As inflammation rises, the enzyme CD38 burns through NAD+ (shown mainly in preclinical work{c(4)}).",'<path d="M12 3c3 4 6 6 6 10a6 6 0 0 1-12 0c0-2 1-4 3-5 0 2 1 3 2 3 0-3 0-5 1-8z"/>')]
jobs=''.join(f'<div class="job"><span class="job-i"><svg viewBox="0 0 24 24">{s}</svg></span><h3>{t}</h3><p>{p}</p></div>' for t,p,s in JOBS)

USES=[("t-strong","Strongest rationale","Energy, fatigue and vitality","NAD+ sits at the centre of mitochondrial energy production, so this is the honest starting point.","Slower recovery, an energy level sleep doesn't restore, and that missing edge people call having lost their zest."),
("t-mixed","Mixed human results","Cognition and focus","Your brain uses about a fifth of your body's energy, which makes it sensitive to how well cells produce it.","Some trials found no clear cognitive benefit. The biology is sound; the clinical picture is not settled, and we tell you that before you start."),
("t-early","Earliest evidence","Mood, stress and resilience","Chronic stress is metabolically expensive and draws on the same currency as everything else.","We are not treating anxiety or depression here. What we can do is find out whether something physical is contributing. If what you need is a psychiatrist, we say so and refer."),
("t-mixed","Mixed human results","Recovery and training load","Small human trials of NAD+ precursors on aerobic capacity and recovery show mixed results.","Where a signal shows up, it tends to be in people who were depleted to begin with. That's what bloodwork is for. It is not a substitute for training or sleep."),
("t-early","Mechanistic, long game","Cellular repair and ageing pathways","DNA repair, autophagy, senescence and the sirtuins: the systems studied in how bodies age.","Measured in months, not weeks. Most of the evidence here is still mechanistic rather than clinical."),
("t-early","Early human research","Reproductive ageing",f"Ovarian NAD+ declines with age, and restoring it improves egg quality in animal models{c(5)}.","Early human work is under way. There is no evidence it raises AMH, and current human data does not support NAD+ for sperm parameters. It sits alongside fertility care, never in place of it.")]
uses=''.join(f'<details class="use"><summary><span class="tier {a}">{b}</span><h3>{t}</h3><p>{p}</p><span class="more">Read more</span></summary><p class="use-more">{m}</p></details>' for a,b,t,p,m in USES)

TEAM=[("Dr-Sunita","Dr. Sunita Tandulwadkar","Medical Director &amp; Founder","Reproductive ageing"),
("Dr-Rajesh","Dr. Rajesh Tandulwadkar","Medical Director","Liver, gut and metabolism"),
("rishi","Rishi Tandulwadkar","Founder &amp; CEO","Leads ALIV's test-first approach"),
("Dr-Ramesh","Dr. Ramesh Bhonde","Scientific Expert","Cell biology and regenerative science"),
("Dr-Samta","Dr. Samta Singhania","Obstetrician &amp; Gynaecologist","Hormone and reproductive health"),
("Dr-Sonali","Dr. Sonali Dhomane","Infertility Specialist","Fertility care alongside NAD+")]
team='<div class="team">'+''.join(f'<figure class="member"><div class="ph"><img src="img/team/{f}.webp" alt="{n}" width="480" height="360" loading="lazy" decoding="async"></div><b>{n}</b><span>{r}</span><em class="wfor">{x}</em></figure>' for f,n,r,x in TEAM)+'</div>'

DRAIN=["I sleep 7 to 8 hours, at about the same time each night","I move for 30 minutes or more on most days","I do some strength training each week","I sit for less than 8 hours a day","I rarely drink alcohol","Most of my food isn't ultra-processed","I get daylight in the morning","My last bloodwork showed no raised inflammation"]
drain=''.join(f'<label><input type="checkbox" data-i="{i}"> {t}</label>' for i,t in enumerate(DRAIN))

CHECKS=[("Inflammation","hs-CRP and related markers","Whether inflammation is spending your NAD+",'<path d="M12 3c3 4 6 6 6 10a6 6 0 0 1-12 0c0-2 1-4 3-5 0 2 1 3 2 3 0-3 0-5 1-8z"/>'),
("Metabolic panel","Blood sugar, lipids, liver","How well your body handles fuel",'<path d="M12 3c3.5 4.5 6 7.5 6 11a6 6 0 0 1-12 0c0-3.5 2.5-6.5 6-11z"/>'),
("Vitamins and iron","B12, vitamin D, ferritin","Whether something simpler explains the fatigue",'<circle cx="12" cy="12" r="8"/><path d="M8 12h8"/>'),
("Safety screening","History, medicines, exclusions","Whether NAD+ is safe for you, and which route",'<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>')]
checks=''.join(f'<li><b>0{i+1}</b><span class="ck-ico"><svg viewBox="0 0 24 24">{s}</svg></span><h3>{t}</h3><p class="ck-tell"><b>Tells us</b>{tell}</p><p>{sub}</p></li>' for i,(t,sub,tell,s) in enumerate(CHECKS))

INTEREST=["Energy that doesn't last the day","Focus and mental sharpness","Stress and resilience","Recovery and training","General ageing and long-term health","Reproductive health","Not sure yet, help me understand"]
opts=''.join(f'<option>{o}</option>' for o in INTEREST)
def mini(pos,btn,extra=''):
    return f'''<form class="lead-form mini" method="post" novalidate>
        <input type="hidden" name="source" value="lp-nad-plus"><input type="hidden" name="form_position" value="{pos}">{extra}
        <div class="mini-row">
          <label><span class="sr">Name</span><input name="name" type="text" autocomplete="name" placeholder="Your name" required maxlength="80"></label>
          <label><span class="sr">Phone</span><input name="phone" type="tel" autocomplete="tel" inputmode="numeric" placeholder="10-digit phone" required maxlength="10"></label>
          <label><span class="sr">City</span><select name="city"><option>Pune</option><option>Mumbai</option><option>Other</option></select></label>
          <button class="btn" type="submit">{btn}</button>
        </div><div class="alert" hidden></div>
        <p class="fine-sm">Reviewed by a doctor first. A reply within one working day.</p>
      </form>'''

NEWCSS='''
:root{--green-900:#04301C;--green-600:#0A6230;--green-200:#CDEADD;--teal-400:#5AA79E;--teal-100:#DCEEEA;--yellow-500:#F2C200;
 --link-dark:#0E4483;--neutral-900:#16211E;--neutral-800:#3A4744;--neutral-700:#5F6E6A;--neutral-300:#C6D3CF;--neutral-200:#DFE7E4;--neutral-100:#EEF3F1;
 --border:var(--neutral-200);--text-longform:var(--neutral-800);--cta:var(--yellow);--cta-hover:var(--yellow-600);--radius:4px;
 --t-strong:var(--glow);--t-mixed:#8FD3C9;--t-early:#6FA8A1}
.tier{display:inline-flex;align-items:center;gap:8px;font-family:var(--display);font-weight:700;font-size:.7rem;letter-spacing:.1em;text-transform:uppercase}
.tier::before{content:'';width:22px;height:4px;background:currentColor;border-radius:1px}
.t-strong{color:var(--t-strong)}.t-mixed{color:var(--t-mixed)}.t-mixed::before{width:14px}.t-early{color:var(--t-early)}.t-early::before{width:7px}
.light .t-strong{color:var(--green-700)}.light .t-mixed{color:var(--teal-600)}.light .t-early{color:var(--teal-400)}
.sec-h{max-width:720px}.sec-h p{color:var(--ink-soft);margin-top:12px}
.light .sec-h p{color:var(--text)}
.split2{display:grid;gap:22px;margin-top:24px}
.callout{padding:22px}
.callout h3{font-family:var(--display);font-size:1.1rem;margin-bottom:6px}
.callout p{color:var(--ink-soft);font-size:.95rem}
.callout .rate{display:block;margin-top:10px;font-family:var(--display);color:var(--glow)}
.jobs{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:24px}
.job{padding:16px;border-radius:16px;background:rgba(255,255,255,.04);border:1px solid rgba(95,242,223,.12)}
.job-i{display:flex;align-items:center;justify-content:center;width:40px;height:40px;border-radius:12px;background:var(--glow-soft);margin-bottom:10px}
.job-i svg{width:22px;height:22px;fill:none;stroke:var(--glow);stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
.job h3{font-family:var(--display);font-size:.98rem}
.job p{font-size:.84rem;color:var(--ink-soft);margin-top:4px;line-height:1.45}
.uses{display:grid;gap:12px;margin-top:24px}
details.use{padding:20px;border-radius:18px;background:linear-gradient(160deg,rgba(255,255,255,.07),rgba(255,255,255,.02));border:1px solid rgba(95,242,223,.16)}
details.use summary{list-style:none;cursor:pointer}
details.use summary::-webkit-details-marker{display:none}
details.use h3{font-family:var(--display);font-size:1.12rem;margin:8px 0 4px}
details.use p{font-size:.9rem;color:var(--ink-soft)}
.more{display:inline-block;margin-top:10px;font-family:var(--display);font-size:.8rem;color:var(--glow)}
.more::after{content:' +'}
details.use[open] .more::after{content:' \\2212'}
.use-more{margin-top:10px;padding-top:10px;border-top:1px solid rgba(95,242,223,.14)}
.drain-h{display:grid;gap:12px;margin-top:22px}
.habit{background:var(--white);border-radius:16px;padding:18px;box-shadow:0 8px 24px rgba(4,48,28,.06)}
.habit h3{font-family:var(--display);font-size:1rem;color:var(--green-700)}
.habit p{font-size:.9rem;margin-top:4px}
.habit .k{font-family:var(--display);font-size:.7rem;letter-spacing:.1em;text-transform:uppercase;color:var(--teal-600)}
.dcheck{display:grid;gap:0;margin-top:22px;background:var(--white);border-radius:18px;overflow:hidden;box-shadow:0 12px 34px rgba(4,48,28,.08)}
.dmeter{background:var(--teal-900);color:var(--white);padding:22px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.dmeter svg{width:150px;height:150px;transform:rotate(-90deg)}
.dmeter .trk{fill:none;stroke:rgba(255,255,255,.12);stroke-width:12}
.dmeter .lvl{fill:none;stroke:var(--glow);stroke-width:12;stroke-linecap:round;stroke-dasharray:377;stroke-dashoffset:377;transition:stroke-dashoffset .5s,stroke .3s;filter:drop-shadow(0 0 6px rgba(95,242,223,.6))}
.dmeter.low .lvl{stroke:#F59E6B;filter:drop-shadow(0 0 6px #F59E6B)}
.dmeter b{font-family:var(--display);font-size:1.5rem;margin-top:-98px;margin-bottom:62px}
.dmeter p{color:var(--teal-200);font-size:.9rem;max-width:280px;min-height:3em}
.dlist{padding:18px 20px}
.dlist h3{font-family:var(--display);color:var(--green-700)}
.dlist label{display:flex;gap:10px;align-items:flex-start;padding:9px 0;font-size:.92rem;color:var(--text);border-top:1px dashed var(--border);cursor:pointer}
.dlist label:first-of-type{border-top:none}
.dlist input{width:18px;height:18px;margin-top:3px;accent-color:var(--teal-600);flex:none}
.lead-box{margin-top:22px;background:var(--green-700);border-radius:16px;color:var(--white)}
.lead-box h3{color:var(--white)}
.lead-fold > summary{list-style:none;cursor:pointer;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px 16px;padding:16px 22px;font-family:var(--display);color:var(--white)}
.lead-fold > summary::-webkit-details-marker{display:none}
.lead-fold > summary b{color:var(--yellow)}
.lead-fold[open] > summary b{display:none}
.lead-fold > .lead-sub,.lead-fold > form{padding:0 22px}
.lead-fold > form{padding-bottom:18px}
.lead-sub{font-size:.9rem;color:#C7E0DB;margin-bottom:12px}
.fine-sm{font-size:.76rem;color:#C7E0DB;margin-top:10px}
.mini .btn{border-radius:8px;width:100%}
.safety{display:grid;gap:12px;margin-top:22px}
.saf{padding:18px}
.saf h3{font-family:var(--display);font-size:1rem}
.saf p{font-size:.9rem;color:var(--ink-soft);margin-top:4px}
.please{margin-top:16px;padding:16px 18px;border-left:3px solid var(--yellow);background:rgba(242,194,0,.06);border-radius:0 12px 12px 0;font-size:.88rem;color:var(--teal-200)}
.please b{color:var(--white)}
#aliv h2,#aliv h3{color:var(--green-700)}
.member em.wfor{display:block;font-style:normal;font-size:.72rem;color:var(--teal-600);line-height:1.35;margin-top:4px}
.cred b{color:var(--green-700)}
.ck-band{margin-top:0;background:transparent;padding:0}
.checks{list-style:none;display:grid;gap:12px;margin-top:22px}
.checks li{position:relative;background:var(--white);border-radius:16px;padding:20px 18px 18px;color:var(--text)}
.checks li > b{position:absolute;top:16px;right:16px;font-family:var(--display);font-size:1.9rem;line-height:1;color:var(--teal-200)}
.ck-ico{display:flex;align-items:center;justify-content:center;width:44px;height:44px;border-radius:12px;background:var(--teal-100);margin-bottom:12px}
.ck-ico svg{width:24px;height:24px;fill:none;stroke:var(--teal-700);stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
.checks h3{font-family:var(--display);color:var(--green-700);font-size:1.08rem;margin-bottom:8px}
.ck-tell{margin:0 0 8px;padding:8px 12px;background:var(--aqua);border-left:3px solid var(--teal-500);border-radius:6px;font-size:.86rem;color:var(--green-700);line-height:1.45}
.ck-tell b{display:block;font-family:var(--display);font-size:.68rem;letter-spacing:.1em;text-transform:uppercase;color:var(--teal-600);margin-bottom:2px}
.checks p{font-size:.86rem}
.notest{margin-top:16px;font-family:var(--display);color:var(--glow);font-size:1rem}
.lpr{display:grid;gap:12px;margin-top:22px}
.lpr .glass{padding:20px}
.lpr b{font-family:var(--display);color:var(--glow);font-size:.78rem;letter-spacing:.14em}
.lpr h3{font-family:var(--display);font-size:1.3rem;margin:4px 0}
.lpr p{font-size:.9rem;color:var(--ink-soft)}
#faq details.q{border-color:rgba(95,242,223,.14)}
#faq details.q summary{color:var(--white)}
#faq details.q .body p{color:var(--ink-soft)}
#faq details.q summary::after{border-color:var(--glow)}
.book{background:linear-gradient(160deg,var(--teal-700),var(--teal-900));border:1px solid rgba(95,242,223,.2);border-radius:22px;padding:26px 22px}
.book .points{list-style:none;margin-top:14px}
.book .points li{position:relative;padding:6px 0 6px 20px;color:var(--teal-200);font-size:.94rem}
.book .points li::before{content:'';position:absolute;left:0;top:15px;width:7px;height:7px;border-radius:50%;background:var(--glow)}
.book .mini.stack label{color:var(--white)}
.book-grid{display:grid;gap:24px}
.clinics{display:grid;gap:12px;margin-top:20px}
.clinic{padding:16px}
.clinic h3{font-family:var(--display);font-size:1rem}
.clinic p{font-size:.88rem;color:var(--ink-soft);margin:4px 0 8px}
.clinic a{color:var(--glow);font-family:var(--display);text-decoration:none;font-size:.88rem}
.refs-sec{padding:20px 0 50px}
.refs-box > summary{cursor:pointer;font-family:var(--display);color:var(--glow);list-style:none}
.refs-box > summary::-webkit-details-marker{display:none}
.refs-box > summary::after{content:' +'}.refs-box[open] > summary::after{content:' \\2212'}
.refs-box .refs{margin-top:10px;font-size:.8rem;color:var(--ink-soft)}
.refs-box .refs li{border-color:rgba(95,242,223,.12)}
.refs-box .refs a{color:var(--teal-200);word-break:break-all}
.refs .who{color:var(--teal-300)}
.reviewed{font-size:.76rem;color:var(--teal-300);margin-top:10px}
footer{color:var(--text)}
footer h2{color:var(--green-700)}
.wa{display:flex;align-items:center;justify-content:center;min-height:48px;margin-top:12px;border:1px solid rgba(255,255,255,.35);border-radius:8px;color:var(--white);text-decoration:none;font-family:var(--display)}
@media(min-width:700px){.jobs{grid-template-columns:repeat(4,1fr)}.uses{grid-template-columns:1fr 1fr}.drain-h{grid-template-columns:repeat(3,1fr)}
 .dcheck{grid-template-columns:300px 1fr}.safety{grid-template-columns:repeat(2,1fr)}.checks{grid-template-columns:1fr 1fr}.lpr{grid-template-columns:repeat(3,1fr)}.clinics{grid-template-columns:1fr 1fr}}
@media(min-width:960px){.split2{grid-template-columns:1.2fr 1fr;gap:40px;align-items:start}.uses{grid-template-columns:repeat(3,1fr)}.safety{grid-template-columns:repeat(4,1fr)}
 .checks{grid-template-columns:repeat(4,1fr)}.book-grid{grid-template-columns:1fr 1fr;gap:44px;align-items:start}.team{grid-template-columns:repeat(6,1fr)}.creds{grid-template-columns:repeat(4,1fr)}}
'''

BODY=f'''
<div class="ambient" aria-hidden="true" id="ambient"></div>
<nav><div class="nav-in">
  <img src="img/logo/aliv-white.webp" alt="ALIV Regenerative Wellness by Dr. Tandulwadkar" width="360" height="214">
  <div class="meter low" id="meter" aria-hidden="true"><span id="meterT">Cell energy 38%</span>
    <svg viewBox="0 0 40 40"><circle class="trk" cx="20" cy="20" r="16"/><circle class="lvl" id="meterR" cx="20" cy="20" r="16" pathLength="100"/></svg></div>
</div></nav>
<main class="wrap">
''' + d[d.index('<!-- 1. HERO'):d.index('<!-- 2. DRAG YOUR AGE')] + f'''
<!-- 2. WHAT NAD+ IS -->
<section id="what">
  <div class="sec-h"><span class="eyebrow">The molecule</span><h2 style="margin-top:12px">What is NAD+?</h2>
  <p>NAD+ is what your cells use to turn food into energy, repair DNA and handle stress. Every cell needs it. Levels fall with age: measured directly in human skin{c(1)}, brain{c(2)} and muscle{c(3)}.</p></div>
  <div class="split2">
    <div class="glass callout"><h3>What's changed is the rate.</h3><p>NAD+ isn't only lost to time. It gets spent by inflammation, broken sleep, sedentary weeks, ultra-processed food and the chemical load of city life. A decline that used to belong to your sixties is turning up twenty years early.</p></div>
    <div class="glass callout"><h3>The good news</h3><p>In older adults who trained regularly, muscle NAD+ was closer to that of young adults{c(3)}. Twelve weeks of aerobic or strength training rebuilt the NAD+-making machinery in muscle, more so in people over 55{c(7)}.</p><span class="rate">Habits move it. That's where we start.</span></div>
  </div>
  <h3 class="tag-note" style="margin-top:34px">What NAD+ does in every cell</h3>
  <div class="jobs">{jobs}</div>
</section>
''' + d[d.index('<!-- 2. DRAG YOUR AGE'):d.index('<!-- 3. SALVAGE PATHWAY')].replace('href="#refs">1','href="#refs">1').replace('<span>Muscle<a class="cite" href="#refs">3</a></span>','<span>Muscle<a class="cite" href="#refs">3</a></span>') + f'''
<!-- 4. WHERE NAD+ IS EXPLORED -->
<section id="explored">
  <div class="sec-h"><span class="eyebrow">Where NAD+ is explored</span><h2 style="margin-top:12px">Every claim carries its evidence.</h2>
  <p>What is established about the biology and what is proven about the therapy are two different things. Each area is labelled by how strong the human evidence is.</p></div>
  <div class="uses">{uses}</div>
</section>
''' + d[d.index('<!-- 3. SALVAGE PATHWAY'):d.index('<div class="refs" id="refs">')].replace('<p class="honest" style="margin-top:22px"><span class="tag-note">','<p class="honest" style="margin-top:22px"><span class="tag-note">').replace('Trials show','Trials show') .replace('Shown in trials<a class="cite" href="#refs">4</a>','Shown in trials<a class="cite" href="#refs">6</a>') + f'''
<!-- 7. STOP THE DRAIN (the free value) -->
<section class="light" id="drain">
  <div class="sec-h"><span class="eyebrow">Before any drip</span><h2 style="margin-top:12px">Stop the drain first.</h2>
  <p>Adding NAD+ while you keep spending it fast is like charging a phone with every app open. These come first, for everyone.</p></div>
  <div class="drain-h">
    <div class="habit"><span class="k">Move</span><h3>Train, both ways</h3><p>Aerobic and strength training each rebuilt NAD+ machinery in muscle in 12 weeks{c(7)}. Steps per day tracked with NAD+ too{c(3)}.</p></div>
    <div class="habit"><span class="k">Sleep</span><h3>Keep a steady clock</h3><p>NAD+ runs on a daily rhythm tied to the body clock. Regular sleep and morning light keep that rhythm steady.</p></div>
    <div class="habit"><span class="k">Load</span><h3>Lower the spending</h3><p>Alcohol is broken down using NAD+, and long-term inflammation raises an enzyme that consumes it{c(4)}. Less of both means less drain.</p></div>
  </div>
  <div class="dcheck" id="dcheck">
    <div class="dmeter low" id="dmeter"><svg viewBox="0 0 140 140"><circle class="trk" cx="70" cy="70" r="60"/><circle class="lvl" id="dLvl" cx="70" cy="70" r="60"/></svg><b id="dScore">0 of 8</b><p id="dMsg">Tick what you already do. See how much you're protecting your NAD+.</p></div>
    <div class="dlist"><h3>What's draining you? A 30-second check</h3>{drain}</div>
  </div>
  <details class="lead-box lead-fold" id="lead-drain">
    <summary><span>Want a doctor to review your score?</span><b>Book a review &rarr;</b></summary>
    <p class="lead-sub">Your answers are attached, so the doctor starts where you are.</p>
    {mini("drain","Book a consultation",'<input type="hidden" name="interest" value="Drain check"><input type="hidden" name="readiness" id="drainCtx" value="">')}
  </details>
</section>

<!-- 8. SAFETY -->
<section id="safety">
  <div class="sec-h"><span class="eyebrow">Safety</span><h2 style="margin-top:12px">Not everyone needs NAD+. Not everyone is ready for it.</h2>
  <p>Supervised, correctly dosed and monitored, NAD+ has a favourable safety profile. That is not the same as it being right for everyone.</p></div>
  <div class="safety">
    <div class="glass saf"><h3>The dose matters</h3><p>Most people arrive with a number they read somewhere. Bloodwork usually points elsewhere, and more is not better.</p></div>
    <div class="glass saf"><h3>The quality matters</h3><p>Source, purity, storage and handling change what you actually receive. It is not a commodity.</p></div>
    <div class="glass saf"><h3>Not everyone qualifies</h3><p>Red flags in bloodwork can rule you out. Pregnancy and breastfeeding are among the exclusions.</p></div>
    <div class="glass saf"><h3>What people report</h3><p>Some feel discomfort during the drip or constipation afterwards; very rarely, an allergic reaction. Our medical and nursing team is on site throughout.</p></div>
  </div>
  <p class="please"><b>Please read.</b> NAD+ is not approved by the US FDA as a treatment for any disease, and NAD+ therapy is not standard of care. Nothing here is medical advice. We encourage an independent medical opinion before you start.</p>
</section>

<!-- 9. ABOUT ALIV + DOCTORS -->
<section class="light" id="aliv">
  <span class="eyebrow">Who can help</span>
  <h2 style="margin-top:12px">ALIV Regenerative Wellness.</h2>
  <p style="max-width:640px;margin-top:10px">A doctor-led regenerative medicine and longevity practice founded by Dr. Tandulwadkar, with clinics in Pune and Mumbai. Ten years of running NAD+ protocols, assessment first, every time.</p>
  {CREDS}
  {GX}
  <h3 style="margin-top:30px;font-family:var(--display)">Our doctors</h3>
  {team}
  <!-- PROOF SLOT: Prerna's NAD+ story in her own words once consent is confirmed, e.g. "I wake up easier, I'm more focused." Labelled: individual experience. Remove hidden. -->
  <p class="proof" hidden></p>
  {PRESS}
</section>

<!-- 10. WHAT WE CHECK -->
<section id="checks">
  <div class="sec-h"><span class="eyebrow">Before any protocol</span><h2 style="margin-top:12px">What we check, in order.</h2>
  <p>There is no clinical NAD+ test in India, and anyone offering one is overselling. What we can measure is everything around it.</p></div>
  <ol class="checks">{checks}</ol>
</section>

<!-- 11. HOW IT WORKS -->
<section id="how" style="padding-top:20px">
  <div class="sec-h"><span class="eyebrow">How it works</span><h2 style="margin-top:12px">Listen. Plan. Review.</h2></div>
  <div class="lpr">
    <div class="glass"><b>01</b><h3>Listen</h3><p>Consultation and bloodwork. Some people need further tests before the question of NAD+ can be answered.</p></div>
    <div class="glass"><b>02</b><h3>Plan</h3><p>Your results set the route, dose and course length. NAD+ usually sits inside something broader built around the same goal.</p></div>
    <div class="glass"><b>03</b><h3>Review</h3><p>Courses are defined, not open-ended. No signal by the review point means the plan changes, not extends.</p></div>
  </div>
  <div class="lead-box" style="padding:22px">
    <h3 style="font-family:var(--display)">Book your consultation and checks.</h3>
    <p class="lead-sub">Reviewed by a doctor before anything starts.</p>
    {mini("checks","Book a consultation",'<input type="hidden" name="interest" value="Booking the checks">')}
  </div>
</section>

<!-- 12. FAQ + FORM -->
<section id="book">
  <div class="book-grid">
    <div id="faq">
      <span class="eyebrow">Questions</span><h2 style="margin-top:12px">The ones people actually ask.</h2>
      <div style="margin-top:16px">
      <details class="q"><summary>How will I know if NAD+ is right for me?</summary><div class="body"><p>You won't from reading, and neither would we. It depends on your bloodwork, history, medicines and what you're trying to change. Some people who come in for NAD+ leave with something else recommended instead.</p></div></details>
      <details class="q"><summary>Can you test my NAD+ levels?</summary><div class="body"><p>No, and neither can anyone else in India. There is no clinical NAD+ test here. We measure everything around it: inflammatory markers, metabolic panel, sleep, body composition, and how you respond across the course.</p></div></details>
      <details class="q"><summary>Does NAD+ therapy actually work?</summary><div class="body"><p>The biology is well established. How much raising it changes how you feel or function is still being studied, and the evidence is stronger for some uses than others. We've labelled which is which on this page.</p></div></details>
      <details class="q"><summary>How long before I know if it's working?</summary><div class="body"><p>Weeks, not days. Judged on repeat bloodwork alongside how you feel, not either on its own. No signal by the review point means we change the plan, not extend it.</p></div></details>
      <details class="q"><summary>Is it safe?</summary><div class="body"><p>Under supervision, correctly dosed and monitored, NAD+ has a favourable safety profile. It isn't suitable for everyone; pregnancy and breastfeeding are among the exclusions. Your risks are discussed at your consultation.</p></div></details>
      <details class="q"><summary>What does it cost?</summary><div class="body"><p>It depends on the route, dose and course length your results call for. You'll get a clear quote after the consultation, before anything starts.</p></div></details>
      </div>
      <div class="clinics">
        <div class="glass clinic"><h3>ALIV Pune</h3><p>6th Floor, Kumar Business Centre, Bund Garden Road, Pune 411001</p><a href="https://www.google.com/maps/search/?api=1&query=ALIV+Regenerative+Wellness,+Kumar+Business+Centre,+Bund+Garden+Road,+Pune+411001" target="_blank" rel="noopener">Get directions &rarr;</a></div>
        <div class="glass clinic"><h3>ALIV Mumbai</h3><p>7th Floor, K L Regalia, Linking Road, Khar West, Mumbai 400052</p><a href="https://www.google.com/maps/search/?api=1&query=ALIV+Regenerative+Wellness,+K+L+Regalia,+Linking+Road,+Khar+West,+Mumbai+400052" target="_blank" rel="noopener">Get directions &rarr;</a></div>
      </div>
    </div>
    <div class="book">
      <span class="eyebrow">Begin</span><h2 style="margin-top:12px">Is NAD+ right for you?</h2>
      <p style="color:var(--teal-200);margin-top:8px">What you walk away with from the first visit, whether or not you continue:</p>
      <ul class="points"><li>Your bloodwork explained in plain words</li><li>A straight answer on whether NAD+ has a role for you, or what does</li><li>A written plan, with review points</li></ul>
      <!-- BACKEND: posts to this page like /lp-nad-plus/. -->
      <form class="lead-form mini stack" method="post" novalidate style="margin-top:14px">
        <input type="hidden" name="source" value="lp-nad-plus"><input type="hidden" name="form_position" value="main">
        <label>Name<input name="name" type="text" autocomplete="name" required maxlength="80"></label>
        <label>Phone<input name="phone" type="tel" autocomplete="tel" inputmode="numeric" required maxlength="10" placeholder="10-digit phone"></label>
        <label>City<select name="city"><option>Pune</option><option>Mumbai</option><option>Other</option></select></label>
        <label>Area of interest<select name="interest">{opts}</select></label>
        <div class="alert" hidden></div>
        <button class="btn" type="submit" style="margin-top:16px">Book a consultation</button>
      </form>
      <a class="wa" href="https://wa.me/917719988811?text=Hi%20ALIV%2C%20I%27d%20like%20to%20know%20more%20about%20NAD%2B." target="_blank" rel="noopener">Or chat on WhatsApp</a>
      <p class="fine-sm">An enquiry, not a commitment. A reply within one working day.</p>
    </div>
  </div>
</section>

<section class="refs-sec" id="refs">
  <details class="refs-box"><summary>The publications behind this page</summary><ol class="refs">{refs}</ol></details>
  <p class="reviewed">Medically reviewed by [DOCTOR NAME, QUALIFICATION] · Last reviewed [DATE]</p>
</section>
</main>
{FOOTER}

<button class="fab-book" id="fabBook" type="button" data-open-form aria-haspopup="dialog">Book a consultation</button>
<dialog class="lead-modal" id="leadModal" aria-labelledby="leadModalH">
  <button class="lm-x" type="button" aria-label="Close" data-close-form>&times;</button>
  <h2 id="leadModalH">Book a consultation</h2>
  <p class="lead-sub" style="color:var(--neutral-700)">A doctor reviews it first. A reply within one working day.</p>
  <form class="lead-form mini stack" method="post" novalidate>
    <input type="hidden" name="source" value="lp-nad-plus"><input type="hidden" name="form_position" value="floating">
    <label>Name<input name="name" type="text" autocomplete="name" required maxlength="80"></label>
    <label>Phone<input name="phone" type="tel" autocomplete="tel" inputmode="numeric" required maxlength="10" placeholder="10-digit phone"></label>
    <label>City<select name="city"><option>Pune</option><option>Mumbai</option><option>Other</option></select></label>
    <label>Area of interest<select name="interest">{opts}</select></label>
    <div class="alert" hidden></div>
    <button class="btn" type="submit" style="margin-top:16px">Book a consultation</button>
  </form>
</dialog>
'''

JS=DJS.replace("target=document.getElementById('routes')","target=document.getElementById('drain')") + f'''
{JS_GALLERY}
{JS_MARQ}
{JS_CNT}
{JS_FORMS}
{JS_MODAL}
/* drain check */
(function(){{
  var cbs=[].slice.call(document.querySelectorAll('#dcheck input')), lvl=document.getElementById('dLvl'), sc=document.getElementById('dScore'),
      msg=document.getElementById('dMsg'), box=document.getElementById('dmeter'), ctx=document.getElementById('drainCtx');
  var TIPS=['Start with sleep: the same bedtime most nights.','Add movement: 30 minutes on most days.','Add strength training once or twice a week.','Break up long sitting with short walks.','Cut back on alcohol.','Swap one ultra-processed meal a day.','Get morning daylight.','Ask your doctor about an inflammation marker (hs-CRP).'];
  function upd(){{ var n=cbs.filter(function(c){{return c.checked}}).length; lvl.style.strokeDashoffset=377*(1-n/8); sc.textContent=n+' of 8';
    box.classList.toggle('low',n<5); var miss=cbs.filter(function(c){{return !c.checked}});
    msg.textContent = n===8?'Your base looks strong. Bloodwork shows what else is going on.': (n>=5?'A good base. Next: ':'Lots of drain to stop first. Next: ')+(n<8?TIPS[+miss[0].dataset.i]:'');
    if(ctx) ctx.value=n+' of 8; missing: '+miss.map(function(c){{return c.parentNode.textContent.trim()}}).join('; ');
    try{{ if(window.gtag) gtag('event','drain_check',{{score:n}}); }}catch(x){{}} }}
  cbs.forEach(function(c){{ c.addEventListener('change',upd); }});
}})();
/* floating button from About ALIV */
(function(){{ var f=document.getElementById('fabBook'), a=document.getElementById('aliv');
  function chk(){{ f.classList.toggle('show', a.getBoundingClientRect().top < innerHeight*0.6); }} addEventListener('scroll',chk,{{passive:true}}); chk(); }})();
/* citations open the reference list */
(function(){{ var box=document.querySelector('.refs-box'); [].slice.call(document.querySelectorAll('.cite')).forEach(function(a){{ a.addEventListener('click',function(){{ box.open=true; }}); }}); }})();
'''

PAGE=f'''<!DOCTYPE html>
<html lang="en" data-version="v1.0">
<head>
<meta charset="utf-8">
<meta name="aliv-lp-version" content="nad-plus v1.0">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>NAD+ Therapy | ALIV Regenerative Wellness, Pune &amp; Mumbai</title>
<meta name="description" content="Doctor-led NAD+ therapy in Pune and Mumbai. Bloodwork first, oral or injectable as your results decide, and every claim labelled by the strength of its evidence.">
<link rel="preload" as="font" type="font/woff2" href="fonts/avenir_heavy-webfont.woff2" crossorigin>
<link rel="preload" as="font" type="font/woff2" href="fonts/gordita-regular-webfont.woff2" crossorigin>
{TRACK}
<style>
{DCSS}
{COMP}
{NEWCSS}
</style>
</head>
<body>
{BODY}
<script>
{JS}
</script>
</body>
</html>'''
PAGE=PAGE.replace('.design-note{','.design-note-x{')
open(OUT,'w',encoding='utf8').write(PAGE)
print(len(PAGE)//1024,'KB')
