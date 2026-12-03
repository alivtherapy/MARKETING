# ALIV Marketing — working memory

## Landing pages (`landing-pages/`)
- Template = live page https://www.alivtherapy.in/lp-nad-plus/ (single-file HTML, inline CSS/JS).
- Structure: nav → hero (+disclaimer) → "what is / why" with accordion → evidence-tiered claims
  (Strong / Mixed / Early) → approach/routes → band image → 3 next steps → safety → Why ALIV
  (doctors photo) → enquiry form (name, phone, city, interest) → FAQ → numbered references
  (PubMed-verified) → footer → sticky mobile CTA.
- Brand tokens: forest green #075330 ink, teal #0C544D/#17766B, yellow #F2C200 = only CTA colour,
  blue #1257A8 = links only. Fonts: Avenir Heavy (display), Gordita (body).
- Tracking IDs reused on every LP: Clarity uxteeaz5rs, Google Ads AW-11058315015, Meta Pixel 429598552784651.
- Pages: `lp-weight-management/` (mobile-first, desktop two-column layer at 960px+).
  Current version: v0.13 (= v0.11 + v0.12 gallery + trust fixes). Preview build: `preview/LATEST-lp-weight-management-preview.html` (single file, assets inlined; only the head tracking block is removed and gtag/fbq are stubbed. Never strip other scripts: a Nov 30 bug removed all JS and broke animations, gender toggle, chat, gallery).
  Gallery: slideshow + thumbnail strip (img/gallery, 1400x933 + 240x160), Pune 8 + Mumbai 8 photos, data in GALLERY_DATA.
  v0.12 was built (credentials band, case cards, founder note, ALIV FAQs) and REJECTED by Rish ("stretched out").
  Live page = v0.11 + slideshow gallery + real clinic addresses.
  v0.13 (funnel review: inform -> add value -> expert -> form): doctors grid shows the weight driver each doctor covers
  (Sunita: PMOS/hormones/pregnancy+menopause; Rajesh: fatty liver/gut/metabolic; Rishi: test-first; Samta: PMOS and
  hormone checks; Labhdy: thyroid and neck; Naik: joints and safe movement). Hidden proof slot (p.proof) above press,
  waiting for a real number or patient quote. Readiness form folded into one line ("Want a doctor to review your
  score? Book a review"). Main form lists what you walk away with from the first visit (body comp, bloods explained,
  written plan); Rish to confirm all three are given at visit 1. "What we check" is a dark band (.ck-band): 4 white
  numbered cards with icon + "Tells us" line, dashed connector on wide screens; "Where the checks lead" as glass cards. v0.12 code kept in git (commit 2156b0a) if needed.
  v0.11 (review round 1): hero eyebrow in caps; "Why the weight stalls" as one readable scroll (no accordion);
  pyramid reordered to ALIV's 4 pillars (01 Protect = lifestyle, 02 Predict = diagnostics, 03 Prevent = IV &
  nutrients, 04 Pilot = Maintenance (renamed from "Prescription" Nov 30; prescription support sits inside it, doctor decides)); base = Sleep | Nutrition | Mobility; doctors = Dr Sunita (Medical
  Director & Founder), Dr Rajesh (Medical Director), Rishi (Founder & CEO), Dr Samta, Dr Labhdy, Dr Sattyasheel
  Naik; "How it works" = Listen. Plan. Review. + what we check + Book your checks form; Programmes separate.
  v0.10: 4 lead forms, all class "lead-form" with shared validation and a hidden form_position
  (readiness = under the readiness check, carries `readiness` score; checks = end of "What we check";
  floating = pop-up from the floating yellow "Book a consultation" button, bottom-left, shown from About ALIV,
  replaces the sticky bar; main = the existing form). Map + clinic info (Pune address, phone, directions;
  Mumbai tab with address TBD) under the main form. Merged: "What works" into the approach pyramid (evidence
  tags + citations per layer); programmes into "What we check". Collapsed references. Drivers accordion cut
  to 4. Safety cut to 3. Doctors: Rajesh, Sunita, Samta, Bhonde. Pre-consultation video slot in the base
  section (set VIDEO_SRC / VIDEO_POSTER in the script when the AI video is ready). No first-visit or timings block.
  v0.9: gallery filled with real Pune photos (lead: IV lounge DSC03105; tiles: reception, IV lounge, consultation
  room, waiting area, BP check, ALIV wall logo). Mumbai tab still placeholders.
  v0.8: base cards have looping SVG animations on top (sleep: watch 11:00 PM -> 6:30 AM, window moon + city
  lights -> sunrise, "7.5 h sleep"; food: plate fills in order protein/fibre/fats/carbs + bottle fills to 3-4 L;
  movement: run-tracker phone, route draws, 5.02 km, zone 2, chips) and crisper points. "Treatment is a
  multiplier" pull quote replaced by a habit guide character (Male/Female toggle) whose face changes with the
  readiness score (0-2 worried, 3-5 neutral, 6-7 happy, 8 celebrating) and gives one next-step tip in priority
  order (sleep, protein, water, walk, food order, window, screens, snacks); sticky on phones.
  Switching guide: current one walks out (man exits left, woman exits right), the other walks in from the opposite side.
  v0.7 (content only, graphics pass later): "Get the base right" section after the approach (sleep / food and
  water / movement, daily additions, "treatment is a multiplier", 8-item readiness check); "What we check, in order"
  between doctors and programmes (body composition -> thyroid -> insulin resistance -> safety screening, plus
  where each result leads); review step = 1-month trial, weekly inches, monthly body comp; FAQs on inches vs kilos
  and after the goal; chat asks which basics are in place and names the missing ones.
  v0.6: NO section menu anywhere (rail and phone strip removed, per Rish). Chat is conversational: greetings,
  thanks, yes/no, "who are you", typed answers to the current question (e.g. "about 3 years"), Hinglish
  ("vajan kam nahi ho raha"), one-letter and swapped-letter typos, and a helpful fallback instead of a dead end.
  v0.5 adds: guided chat flow (ALIV team voice): concern -> how long -> what tried -> signs -> safety check
  (pregnancy, under 18, eating disorder) -> "worth checking" list -> tests + Listen. Plan. Review. -> doubts
  (injections, IV, diet, time, cost, clinics) -> hand-off: prefilled form (interest + hidden chat_summary) or
  WhatsApp with answers. Never asks name/phone, never shows a fee, never names drugs. Free text works at any step.
  Analytics events: chat_open, chat_concern, chat_reflect, chat_book, chat_whatsapp (gtag + fbq trackCustom).
  v0.4 adds: left section rail on wide screens (no button; fully transparent, names turn white over dark sections; current section in red #C8102E), chip strip under the
  top bar on phones; clinic gallery in About ALIV (lounge photo + Pune/Mumbai photo slots to fill);
  Safety and FAQ headings no longer sticky; research charts animate in (bars + numbers from 0, line flows from 0%).
  v0.3 adds: evidence text inline (no "More"), liquid-glass research cards, approach pyramid (labels inside,
  explanations right), structured programme cards (type, level, best for), "Listen. Plan. Review." illustrated
  story (doctor nods), and a guided weight-management chat assistant (rule-based; AI backend hook in code).

## Break the Loop campaign (Nov 2026, Drive: ALIV Content DB + November content calendar)
- Hooks: "Same problem. Same quick fix. Same result." / "Your reports say normal..." / Rishi "Pause. Be honest." reel.
- Channel split: weight-management LP = Google Ads; Break the Loop LP = Meta ads (Break the Loop + pillar ads).
- Pillar ads (Content DB series): Weight, Skin, Energy, Gut, Liver. Loops by pillar: Weight = crash diet;
  Energy & immunity = caffeine, energy (spike-crash), immunity; Gut = antacid, bloating; Liver = weekend detox; Skin = serum.
- LP wireframe v2: preview/wireframe-break-the-loop.html. Phone-first, 6 sections, <100 KB first load. Hero line 2
  swaps to the ad (?loop= / ?pillar= deep links) -> pillar tabs + loop cards (opened loop has the first Book button)
  -> Rishi brand film (Drive C9914.MP4: "symptom, painkiller, comes back... root cause") -> 4 pillars + Listen.
  Plan. Review. -> trust (reused) -> 3-field form (hidden loop/pillar/ad) + WhatsApp + 3 FAQs.
  Pixel: Lead on submit, ViewContent per loop. Meta rule: never address the person's health ("Are you tired?").
- BUILT v0.1: landing-pages/lp-break-the-loop/ (preview: preview/LATEST-lp-break-the-loop-preview.html). Builder script
  lifts CSS/JS/gallery/team/press/footer from the weight page. Loop copy is ours (not Niket's carousels yet),
  7 PubMed-verified refs (Anderson 2001, Drake 2013, Mantantzis 2019, Prather 2015, Reimer 2009, Klein 2015,
  Oyetakin-White 2015). Ad links: ?loop=crash-diet|caffeine|energy|immunity|antacid|bloating|weekend-detox|serum,
  ?pillar=weight|energy|gut|liver|skin, plus utm_source/utm_campaign/utm_content -> hidden fields.
  Film slot: set FILM_SRC/FILM_POSTER (Rishi brand film). Immunity sits under Energy. WhatsApp +91 77199 88811.
  First load ~79 KB over the network on phones.

## NAD+ LP (BUILT v1.0, Nov 30)
- Wireframe: preview/wireframe-nad.html. Weight-page system + live /lp-nad-plus/ content (evidence-by-use cards,
  routes oral NMN vs injectable, salvage-pathway answer, safety, FAQ kept). Changes: hero problem-only (drop Book
  button + "Koregaon Park"), 8 NAD+ jobs as icon cards, research charts, routes merged into 4-pillar pyramid
  (Prevent = oral maintain, Pilot = injectable), "Stop the drain" base + drain check, doctors tied to NAD+ uses,
  Prerna NAD+ story as proof, What-we-check band (no NAD+ test in India), Listen. Plan. Review., walk-away form.
  Rish (Nov 30): drop the pyramid on NAD+ (use oral vs injectable comparison + one line on where NAD+ sits in the
  pillars). Page looks "plain and mono": proposed aww ideas = hero cell battery that recharges on scroll, "drag your
  age" NAD+ decline slider (cited data), animated salvage pathway, deep teal/midnight + cyan glow colour mood with
  glass cards, Rishi "Testing Myself" reel + Prerna story as proof.
  Design v1 built: landing-pages/lp-nad/design-v1.html (preview/nad-design-v1.html): midnight teal + cyan glow,
  hero cell ring drains to 38% then recharges with scroll (nav meter mirrors it), drag-your-age slider (illustrative
  curve, direction only; studies give correlations not %), animated salvage pathway (light section), oral vs
  injectable glass cards with bars. Rish liked the direction -> full page built.
- v1.0: landing-pages/lp-nad/index.html (builder: lp-nad/build.py, lifts components from the weight page; preview:
  preview/LATEST-lp-nad-preview.html). Sections: hero cell (recharges by the drain section) -> What is NAD+ (rate + good
  news on exercise, 8 job icon cards) -> drag your age -> where explored (6 evidence cards, read more) -> salvage
  pathway -> oral vs injectable -> Stop the drain (3 cited habits + 8-tick drain check meter + folded "Book a review",
  form_position drain) -> safety -> About ALIV (creds, gallery, team: Sunita, Rajesh, Rishi, Ramesh Bhonde, Samta,
  Sonali, each tied to an NAD+ use; hidden proof slot for Prerna) -> What we check (inflammation, metabolic,
  vitamins/iron, safety; panel to be confirmed) -> Listen. Plan. Review. + checks form -> FAQ + main form + clinics
  -> refs (7, PubMed-verified incl. de Guia 2019 exercise) -> footer. No chat assistant on this page.
- v1.1 (Rish review): palette = brand teal + mitochondria orange (#FF8A4C) glow. Hero = hand-built SVG glowing
  mitochondrion (Canva generate-image gave only a low-res magenta preview; reference image not reused, rights unknown),
  dims to 38% and recharges with scroll. "What NAD+ does" = interactive cell diagram (8 tabs, auto-tour) where each
  job animates its part. Salvage pathway rebuilt to be accurate: outside ENPP1 (NAD+->NMN), CD73 (NMN->NR), CD38
  (NAD+->NAM); NR in via ENT, NAM crosses; inside NRK1/2 (NR->NMN), NAMPT (NAM->NMN, rate-limiting), NMNAT
  (NMN->NAD+); sirtuins/PARPs spend NAD+ -> NAM recycled; 4-step stepper; ref 8 Covarrubias 2021. Drain check =
  cell that heals as you tick (grey wrinkled -> glowing, mitochondria light up). index.html is now the source of
  truth (lp-nad/build.py only reproduces v1.0).
- v1.2: cell section = "cell explorer": fluorescence-microscope overview (blue nucleus, orange mitochondria network,
  green fibres, senescent + immune neighbours, 8 pulsing hotspots, 10 µm scale bar). Tap a job (tab or hotspot) ->
  camera zooms to that spot -> science scene plays its cycle twice (tab progress bar) -> auto zoom-out. Scenes:
  ETC/ATP synthase, PARP1 + PAR chains, SIRT1 deacetylation, mitophagy + lysosome, senescent SASP -> CD38, NAD+/NADH
  shuttle + ratio, CLOCK:BMAL1 -> NAMPT -> NAD+ -> SIRT1 loop (ref 9 Ramsey 2009), macrophage CD38. SVG placeholders;
  RunPod prompts for overview + 8 scenes (still + Wan loop) are in reference/nad-image-plan.md.
- v1.3: 3D cell explorer = apps/cell-explorer (Vite 8 + React 19 + R3F 9 + drei 10 + postprocessing Bloom, Tailwind v4
  with tw: prefix and NO preflight so it can't restyle the page; reuses page classes .cx-tabs/.cx-card/.glass/.cxz-hud).
  `npm run build` writes landing-pages/lp-nad/explorer/cell-explorer.{js,css} (~366 KB gz JS, mostly three.js).
  Page loads it only when #what is within 800px, and only with WebGL, no reduced-motion, no data-saver; otherwise the
  SVG explorer (#cxz) stays. Scene: rim-lit membrane, distort-material nucleus, instanced glowing mitochondria, fibres,
  NAD+ particles, senescent + immune neighbours, hotspots (Html), gentle auto-rotate/drag; tap -> camera flies to the
  spot, scene (lifted 0.6 in front, dark lens behind) plays cycle x2 -> flies home. Preview inlines the bundle as data URLs.
  Awaiting: channel (Google/Meta), ALIV's pre-NAD+ blood panel, Prerna consent/quote.

## Service LP template (BUILT Dec 1) + Gut sample
- One template for every ALIV service page: template/lp/ (shell.html, base.css, base.js, art/*.svg) + one content file per
  service (content/<slug>.json). Build: `python3 tools/build_lp.py content/gut.json` -> landing-pages/lp-<slug>/ (copies only
  the images it uses from lp-weight-management) + preview/LATEST-lp-<slug>-preview.html (tracking stripped, gtag/fbq stubbed).
- 10 sections: hero (problem only, ?loop= swaps line 2) -> 30-sec self-check (score -> hidden `readiness`) -> what's going on
  (ONE visual, tabs) -> research cards (Strong/Mixed/Early + refs) -> basics first (3 habits) -> How ALIV (4 pillars, Listen.
  Plan. Review., tests) -> safety (red flags) -> Why ALIV (creds, team tied to the condition, gallery, press, proof slot) ->
  form (walk-away list, WhatsApp, clinics) -> FAQ + refs + footer. 2 forms only (main + floating pop-up from #aliv).
  Hidden fields: source, form_position, readiness, loop, utm_source/campaign/content. First load ~48 KB HTML + 77 KB fonts/logo.
- lp-gut sample: hook 'Same bloating. Same antacid. Same result.' (?loop=antacid|bloating), 7 PubMed-verified refs (McDonald
  2018, Makki 2018, Wastyk 2021, Halmos 2014, Imhann 2016, Allen 2018, Cryan 2019). Team: Sunita, Rajesh (gut/liver lead),
  Rishi, Ramesh Bhonde. Gut test panel marked '[ALIV to confirm]'. Proof slot empty.

## Shaadi campaign LP (WIREFRAME v0.1, Dec 1)
- Concept: 'your shaadi, in scenes': one page = a scroll-through wedding film. 9 full-screen scenes (scroll-snap proximity,
  film-timeline bar with chapter ticks, 'Skip to my plan'): 1 Invite (problem only, countdown) -> 2 Planning table (MULTI-select
  goal cards Glow/Energy/Weight + 'I want all three', weeks-to-wedding <4w/1-3m/3m+, who Bride/Groom/Family) -> 3 Haldi = Glow
  -> 4 Mehendi = Energy -> 5 Sangeet = Weight management (feel strong, never body pressure; <4 weeks note: real weight change
  takes longer) -> 6 Saat phere = 7-step plan timed to the date -> 7 Family (safety, last session 5-7 days before, group
  booking) -> 8 Reception (Why ALIV) -> 9 RSVP card form + FAQ. Unpicked goal scenes collapse to one line ('Add glow').
- v0.2 (Rish): every scene = exactly one screen (100svh, snap mandatory + snap-stop, content centred, checked to fit at
  360x640, 390x664, 1366x768). 11 scenes: Invite, Planning (goals only), The date (when + who), Haldi, Mehendi, Sangeet,
  Saat phere (compact 7 rows, details hidden under 900px tall), Family (pregnancy line removed), Reception, Questions (FAQ),
  RSVP = maroon/gold shaadi invitation card ('Shubh Vivah · RSVP', 'You're invited', underline fields). Unpicked goal scenes
  are removed from the film (not collapsed); '+ Add glow' chips sit in Saat phere. Petals fade out (mask + keyframe opacity).
- v0.3 (phone pass): all targets >=44px, text >=12px, user-select off on buttons, overscroll none; fits one screen per
  scene on iPhone SE (568 tall), iPhone 13, Pixel 7 (max-height:620/720 compact rules); phones sideways = normal scroll
  (no snap). Disclaimer also on the Questions scene. Placeholder 'Video loop' tags sit top-right. Imagery brief + prompts:
  reference/shaadi-image-plan.md (9:16 first, subject in top 40%, joyful candid, no medical props, ~$1.60 on RunPod).
- landing-pages/lp-shaadi/index.html (32 KB) + preview/LATEST-lp-shaadi-preview.html. ?goal=glow|energy|weight|all, ?who=Bride.
  Hidden: source lp-shaadi, form_position rsvp, interest, readiness (plan summary), goal, utm_*; fields wedding_date, group.
  Placeholders: scene backgrounds = gradients (data-video slot per scene), [Glow drip]/[Energy drip] names + ingredients,
  evidence labels, group/bridal package, skin lead doctor, scene names need Rish's OK (cultural fit). No tracking block yet.

- Visual direction (Dec 1, Rish ref = animated Pinterest e-invite, pin 1143140317925164170): Indian miniature / Pichwai
  garden illustration: cream handmade paper, carved sandstone pillars framing the screen, banana + neem foliage, peacock,
  parrot, mogra/rose garlands, jaali railing, misty watercolour hills, gold line-art motif top centre, a red bird flying in.
  Layered illustration animated in the page (parallax, birds, petals, sway), NOT photo/AI video. Proposed per-slide
  concepts pending Rish's OK; Ganesha motif = team decision (clinic brand).
- v0.4 BUILT (Dec 1): whole page in the miniature style. Builder tools/build_shaadi_mini.py writes lp-shaadi/index.html +
  preview/LATEST-lp-shaadi-preview.html (edit the builder, not index.html). v0.3 gradient wireframe = git 4dfafad. Fixed palace frame
  (sandstone pillars + jasmine corners) slides in on load and narrows to thin edges on content scenes (data-frame=thin).
  Scenes: Invite (garden, peacock, mogra garlands, kalash + red bird lands) -> Lanterns (jharokha, 3 lantern goal buttons,
  parrot hops, 'Light all three') -> Date (marigold toran, diyas) -> Haldi (yellow, toran, petals, brass urlis) -> Mehendi
  (night, lit lanterns, fireflies, henna border) -> Sangeet (plum, string lights, confetti, dhol) -> Saat phere (maroon,
  sacred fire + embers, step numbers light up like diyas) -> Family (jhula, tulsi) -> Reception (teal night, palace
  silhouette, fireworks) -> Questions (chhatri) -> RSVP (maroon/gold card). Kalash used instead of Ganesha (pending).
  Same copy/logic/form/hidden fields as v0.3. Fits 320x568, 390x844, 1366x768. Desktop (>=960px): 1280 frame on dark wood bg,
  wide art variants (widen(): .ph phone / .wd desktop SVGs), cards in 3 columns, steps 2 columns. 362 KB HTML / 48 KB gzip. Placeholder art;
  Rish wants MORE DETAIL like the reference (Dec 1) -> needs illustrated layers (AI or illustrator), not more hand SVG.

- v0.5 depth + motion (Dec 1-2, Rish chose 'more depth and motion', NOT a 3D engine: 'it's a landing page'): per-scene --p
  (scene top / viewport, set on scroll via rAF) drives layer parallax (bottom art 70px, top art -44px, content -30px, particles
  110px; garden split into .dz depth groups hills/mid/front), art rises in on arrival (@property --in), pillar motif scrolls
  (--sy), jasmine corners sway, red bird flies across invite + family, haldi sun rays, reception stars, petals at 4 depths,
  desktop pointer parallax (--mx). All off under reduced motion.
- RunPod Shaadi art (Dec 1): pod x59ln97mfnazyj (RTX 4090, $0.89/hr, US-TX-3, volume btkpvph4z8) generated 25 elements x 2
  seeds (jobs: reference/runpod/jobs_shaadi.json, Pichwai miniature style, white bg) to /workspace/runpod-slim/ComfyUI/output/shaadi/
  + rembg venv at /workspace/shaadi/venv. MISTAKE: pod was left RUNNING idle ~17 h after a session restart (~$15). STOPPED Dec 2.
  RULE: every pod job must end with a self-stop inside the pod (runpodctl stop pod $RUNPOD_POD_ID) + a send_later check-in.
- v0.6 AI art (Dec 2): 25 RunPod cut-outs (FLUX-schnell + rembg isnet, picks noted in reference/runpod/jobs_shaadi.json run)
  in landing-pages/lp-shaadi/img/art/*.webp (573 KB total, q74, lazy except invite). Builder helpers P(name,pos,depth,cls,lazy,anim)
  + DECO(height, inner) place them as .dz depth layers. Pillars = pillar-cap + pillar-shaft (shaft scrolls). Corners = corner.webp
  flipped. Kept as drawn SVG: front leaves strip, jaali ground bands, henna border, string lights, marigold strip (flowerbed cut-out
  failed). Jharokha opening has a CSS dusk sky behind. Tracking block injected from lp-weight-management on the live file only.
  Downloads: exec-pod base64 parts <1 MiB (tool saves big outputs to files). Pods used Dec 2: rdmlw40qwaewbg (34 min, ~$0.61),
  qshaz2tdi6bmz7 (2 min) both STOPPED. US-TX-3 capacity is often empty: consider moving art off volume btkpvph4z8.
- v0.7 (Dec 2, Rish review): footer = neat repeating hedge pattern (#hp) + evenly spaced roses (was scattered leaves);
  lantern labels moved out of the window into 3 goal chips (.gchip, same data-goal/aria-pressed as the lanterns) under a bigger
  jharokha; NO scrolling inside scenes: .in overflow hidden + fit() scales the .fitw wrapper down (min 0.6) when content is
  taller than the screen (runs on load/resize/fonts/render/details toggle); every .deco height = the scene's --band;
  mehendi lanterns hang on svh-length chains below the jasmine; 'Book your consultation' button on the Invite -> #rsvp
  (event shaadi_book_top; Rish asked, overrides 'hero = problem only' here); pillars back to smooth CSS sandstone + carved
  motif (AI shaft slice tiled with seams). HTML 110 KB / 23 KB gzip.
- v0.8 (Dec 2, Rish review 2): content (.in) z-index above art; fit() adds 14px headroom (Book button was clipped);
  lantern hint = 'Tap a lantern to light it' + pulsing lamps + ring until the first goal is picked; parrot REMOVED;
  team photos (img/team from lp-weight-management: Sunita, Rajesh, Rishi, Samta, Labdhy; skin lead = empty circle) with a
  staggered gold light-up; 'As featured in' = gold-bordered band of 6 press logos (img/press) with a shine sweep;
  red bird = 3-frame sprite img/art/bird-sprite.webp (wings up / level / perched, steps() flap) on the invite + crossing
  flyer, and on Family it flies in and perches on the 'l' of 'whole' (.perch/.pbird); family flyer removed; tree.webp
  cleaned with OpenCV inpaint (white jasmine strings removed).
- v0.9 (Dec 2): lantern tap no longer zooms (hint keeps its space; fit() ignores changes <4% and eases); Family bird =
  scene-level .famfly that flies left edge -> right -> turns -> lands at the 'l' (target from .pbird rect via --tx/--ty;
  restarts each time Family becomes the current scene, class 'here'), then the perched .pbird shows; slide 3 button =
  'Book a consultation' -> #rsvp (event shaadi_book_date), 'See my plan' removed. Rish asked for the Taj Mahal Palace
  (Mumbai) at night on Reception: FLAGGED - the building's image is a registered trademark of IHCL; proposed Gateway of
  India / Marine Drive night instead. Rish (Dec 2): 'Use Taj' -> ALIV accepts the trademark risk.
- v1.0 (Dec 2): Reception art = img/art/taj.webp (FLUX-schnell Pichwai-style Taj Mahal Palace at night, seed 29 of 4,
  pod caucvg6r7md08u 4 min ~$0.08, cropped sky + signature), band 22svh phone / 32svh desktop, top fades into the sky;
  doctor grid uses minmax(0,1fr) + compact cards under 360px wide. palace.webp removed.
- Dec 2: Rish called the Shaadi LP done (v1.0). Open: drip names, group package, skin lead + photo, kalash/Ganesha.
- v1.1 (Dec 2, Pranamika's review): invite h1 = 3 lines in 3 colours (green / teal #17766B / gold #9A6A1C) + prep line
  ('fittings, shopping, running around, everyone expecting you to look perfect'); countdown chip + invite Book button
  REMOVED (overrides Rish's earlier ask). Lanterns: 'Your wedding week / What do you need most', order Energy, Glow, Weight;
  chips = bold issue + regular line. Date: 'what's your role?' (Bride / Groom / Parent of the couple / Sibling or friend),
  button 'Show my wedding plan' (-> first goal scene, event shaadi_see_plan). Haldi copy = glow from internal systems;
  therapies Glow On The Go + De-Tan & De-Pigment. Mehendi = 'Long days, late nights. Keep your energy up.', iron/ferritin,
  3 L water, therapies Energy & Recover / Fatigue Fighter / ALIV Myers' Cocktail. Sangeet = 'Own the dance floor. Feel
  confident in every outfit.', checks HbA1c/fasting sugar/insulin resistance, basics zone 2 + 16:8 + deficit + 7-10K steps
  + breathing, therapy Weight & Metabolism Support. Plan steps: no '5-7 days before', no touch-ups, no fixed spacing;
  step 4 lists real schedules (Glow On The Go weekly 6-8 weeks; weight schedule set by doctor) and always shows on phones.
  Family = 'Getting ready together? Bring the whole family.' (no 'Safe first' / 'nothing new in the last week').
  Reception team: Sunita, Rajesh, Rishi (with roles), Dr Samta, Dr Sattyasheel Naik (names only), [Skin lead]; Labhdy
  removed (cancer surgeon). 'As featured in' -> 'Our clinics' 4 photos (img/clinic pune-3, pune-5, mumbai-1, mumbai-2).
  FAQ: 'everyone asks', 'Am I too late to start?', '4 weeks - can I still start?', safety answer = personalised protocol,
  weekly review, monitoring on every drip. Form: OTP step built (set OTP.send / OTP.verify endpoints in the JS; empty = no
  OTP; ?otpdemo=1 code 123456), hidden phone_verified; submit now posts via fetch and shows a thank-you card with Pune
  +91 77199 88811 and Mumbai [number to confirm]. Needs: SMS provider for OTP, Mumbai number, Glow On The Go / De-Tan
  ingredients (site blocked from cloud), confirm backend accepts fetch POST.
- 3D FILM v0.1 (Dec 1, Rish: 'three.js + react + vite, 3d motion graphic video'): apps/shaadi-film (Vite 8 + React 19 + R3F 9
  + drei + postprocessing Bloom/Vignette). 9 scenes x 4.6 s = 41.4 s, 9:16: invite (bird lands by kalash) -> lanterns light up
  (Glow/Energy/Weight chips) -> haldi -> mehendi -> sangeet -> saat phere (7 diya dots light) -> family -> reception (logo,
  fireworks) -> RSVP end card (CTA + disclaimer). Camera flies through each scene's carved-pillar gateway into the next;
  scenes cross-fade; particles (petals, marigold, confetti, fireflies, embers, fireworks) are pure functions of time.
  Script/copy in src/scenes.ts; captions = DOM overlay (src/Overlay.tsx) driven from the render loop. Art layers exported
  from the LP builder by tools/export_shaadi_layers.py -> public/layers/*.svg. Record: npm run build + npm run preview (port
  4174), then node tools/record_shaadi_film.mjs preview/shaadi-film-v0.1.mp4 (?capture=1 -> window.__frame(t), 1080x1920 30fps).
  Same placeholder art as the LP; better art = swap the SVG layers. No audio yet.

## Design skills + tools (ingested Dec 1)
- Project skills in .claude/skills/ (load at session start; MIT):
  - design-taste-frontend = leonxlnx/taste-skill 2.5.1 (anti-template frontend: layout, copy, photos, motion, checker scripts in
    scripts/ e.g. `node .claude/skills/design-taste-frontend/scripts/gate.mjs page.html`, Node 22 + Chrome). Its automatic Stop
    hook was REMOVED (it blocks replies until its own checks pass). ALIV rules WIN over it: keep real clinic addresses, phone
    and WhatsApp numbers (it says .example / no postcodes), evidence labels + refs, hero = problem only, our section order.
  - Emil Kowalski skills (emilkowalski/skills): animate, choreograph, review-animations, improve-animations,
    find-animation-opportunities, remove-animations, animation-performance, animation-vocabulary, apple-design, gestures,
    mobile-native, break-ui, emil-design-eng, learn-taste, prototype, pick-ui-library, ask-emil (router), plus animate-expo,
    ask-sonner, write-swift (not relevant to LPs). Cheatsheets: reference/design/ui-cheatsheet.md, performance-cheatsheet.md.
- Playwright MCP: .mcp.json (npx @playwright/mcp@latest) for browser control; approve it when Claude Code asks. In cloud
  sessions the built-in Playwright + Chromium (/opt/pw-browsers/chromium) already works without it.

## Brand facts (from alivtherapy.in, Nov 2026)
- Service list (reference/alivtherapy-lp.html, form options + cards): NAD+ Vitality, Fatigue Fighter, Trim & Tone Elixir,
  FatLoss Max, Liver Health & Detox ('Deep Cleanse, Lasting Vitality'), ALIV Myers' Cocktail, De-Tan & De-Pigment, Ageless
  Glow Elixir / Glow on the Glow, PCOS Balancer, Alcohol Liver Reset ('Your Yearly Detox'), Fibromyalgia Relief, Workout
  Support. NO dedicated gut service on the site (Dec 2). Gut angle today = Dr Rajesh (gastro surgeon + liver expert) +
  the two liver drips. Clinic data (PT Registration sheet) also shows B12 / D3 booster shots, FCM (iron) infusions.

- Homepage: "Pioneering Regenerative Medicine & Longevity Since 2016" (therapy pages say "since 2015": unresolved).
- Panel (about-us): Rishi Tandulwadkar (Founder & CEO), Dr Rajesh Tandulwadkar (Gastro Surgeon & Liver Expert),
  Dr Sunita Tandulwadkar (ObGyn & Infertility), Dr Ramesh Bhonde (Scientific Expert), Dr Sattyasheel Naik (Ortho),
  Dr Samta Singhania (ObGyn), Dr Sattyajeet Naik, Dr Labhdy Nirmal (Head & Neck Cancer Surgeon),
  Dr Sonali Dhomane (Infertility), Chandra Venkitaraman (Medical Counselor). Headshots: /assets_web/images/doctor/*.webp
- Press ("As featured on"): Femina, Mid-day, Pune Times, Pune Mirror, BioSpectrum, Sakal, Women Shine, APN News, Dainik.
- Selling points: ICU/paediatric-trained nurses, super-specialised founding doctors, pharma-grade imported ingredients.
- Fat-loss products: Trim & Tone Elixir (IV, L-carnitine + B-complex), FatLoss Max (tirzepatide-based),
  Advanced Metabolic Reset (microdose tirzepatide, NAD+, Tesamorelin; diagnostics HOMA-IR, ApoB, Lp(a), hs-CRP,
  HbA1c, liver enzymes, FibroScan, body composition). Also IV League membership, corporate plans, Gift of Health.

## Rishi's final LP audit (Dec 3, his 'Performance marketing strategy and Meta restrictions' chat) - SUPERSEDES older rules below
- His Claude rebuilt NAD+ (v1.2), Weight (v0.13) and Shaadi into Landing_Pages_Final_2026-12-03.zip (folders lp-nad-plus,
  lp-weight-management, lp-shaadi: index.html + assets/) + Landing_Pages_Team_Brief_2026-12-03.md. Those files are the
  source of truth now; our repo copies are behind until the zip is imported.
- Forms: send only name, mobile (country code, +91 default, 8+ digits), centre (Pune/Mumbai), page, form_position, utm_*,
  gclid, fbclid, whatsapp_ok, updates_ok, measurement_ok, consent_version LP-2026-12-03b, hidden 'website' spam trap; Shaadi
  adds wedding_date, group. What people tick/pick goes ONLY to the lead sheet column M 'What they asked'. POST to a Zapier
  Catch Hook (HOOK_URL); until set, forms show Call/WhatsApp. No OTP (DLT). 3 unticked tick boxes (WhatsApp / updates list /
  measurement). Thank-you: 'Our team will call you, usually within 30 minutes in clinic hours.'
- Under every main form, word for word: 'ALIV Regenerative Medicine & Longevity Clinic · Pune & Mumbai. Your first
  consultation: 30 to 60 minutes with ALIV's medical team. They hear your full story first. Any plan and its costs are
  explained before anything starts. Packages start from ₹25,000.' No other prices anywhere (Meta Instant Form keeps ₹1,500).
- Tracking: Meta pixel = PageView only, NEVER a Lead event (Meta blocks lead events from alivtherapy.in since Apr 2025) and no
  custom events; Google = one generate_lead with form_position only (no page/goal). Leads go back via CAPI / offline
  conversions from the sheet only if measurement_ok. noindex on all LPs. Mask checklists/chat in Clarity.
- Mobile: Book · WhatsApp · Call bar fixed from screen 1; Book button on the opening screen; first form by screen ~2-3;
  body 16 px+, labels 12 px+, taps ~44 px; first load <1.5 MB (images as separate lazy files). Shaadi scenes may grow
  taller than the screen (no shrink-to-fit); pillars hidden under 400 px.
- Copy rules: clinic not test lab (tests never the offer); NO doctor photo tiles - credit line 'Medically reviewed by Dr.
  Sunita Tandulwadkar (Obstetrics & Gynaecology) and Dr. Rajesh Tandulwadkar (GI & Liver Surgery), pioneers in regenerative
  medicine. Last reviewed [date].' + founder tile (Rishi, 'Founder, longevity engineer') + 'Meet our medical team' link;
  no year counts ('since 2016'); no named steps/pillars (no 'Listen. Plan. Review.', no Protect/Predict/Prevent/Pilot on
  pages); no session counts; name = 'ALIV Regenerative Medicine & Longevity Clinic'; footer 'Live Better Now, Age Better
  Later.'; 'client' not 'patient'; 'aging'; no 'best'/'cure'; no weight-loss drug mentions at all (Google refuses).
- Mumbai number used: +91 98220 93069 (from the website; team to confirm). Shaadi = its own Meta lead campaign.

## Page rules from Rish (Nov 2026)
- Say "weight management", never "fat loss" or "weight loss" (body-fat physiology wording is fine; verbs like
  "lose weight" are OK in chat replies).
- PCOS is now called PMOS. Use "PMOS" everywhere; "PMOS (formerly called PCOS)" once per page for recognition.
- Say "Indian", not "South Asian" (WHO cut-offs stay "Asian populations", which is the WHO wording).
- Don't say "slim ones" or anything that calls out body types. Don't claim "losing weight needs an energy
  deficit"; if needed, say "calorie deficit" as part of lifestyle.
- Thyroid: "(more so in women)" is fine; no other gender call-outs.
- ALIV's 4 pillars (YPO deck "Longevity 4.0"): PROTECT the exposome (stop the sparks), PREDICT (measure before
  you add), PREVENT (correct what's actually low), PILOT (the frontier, carefully, last).
- Base of the pyramid is named Sleep | Nutrition | Mobility.
- Doctor order: Dr Sunita Tandulwadkar (Medical Director & Founder), Dr Rajesh Tandulwadkar (Medical Director),
  Rishi Tandulwadkar (Founder & CEO), then the rest. Dr Ramesh Bhonde not on weight pages.
- Hero = the problem only. No ALIV mention, no booking button. Sell later in the page.
- Order: problem → evidence → research → approach → base (lifestyle) → safety → About ALIV (credentials + press)
  → doctors → what we check → programmes → how it works → FAQ → form → references → footer.
- Sticky side headings on desktop (not Safety or FAQ). No section menu of any kind on the page.
- Floating "Book a consultation" button appears only from the About ALIV section; opens the pop-up form.
- Logos: img/logo/aliv-green.webp (light bg), aliv-white.webp (dark bg), aliv-blue.webp (spare).
- "How it works" mantra to keep across materials: Listen. Plan. Review.
- Two versions: v1 = static infographics (`<html data-motion="off">`); v2 = advanced animated (data-motion="on" + plugins).

## ALIV weight-management protocol (from the pre-consultation video, Nov 2026)
- Base of the pyramid: sleep 7-8 h, screens off 1 h before bed; water 3-4 L; protein >= 1 g/kg goal weight;
  meal order protein+fibre -> fats -> carbs; high-GI foods only at end of meals; 10-11 h eating window (9am-7pm),
  nuts/seeds between; morning water with moringa/cinnamon/turmeric; zone 2 incline walking 30-45 -> 60-75 min
  in one go + dead bugs; strength trainers judged on inches.
- Checks: body composition (BMI, fat vs muscle, visceral vs subcutaneous), thyroid (fix first; recheck 6 weeks;
  every 6-9 months with family history), insulin resistance (often missed), safety screening before medication.
- Process: 1-month trial (4-5 weekly sessions), inches weekly, body comp monthly, monthly review; goal 70-80%
  with support, then maintenance top-ups. "Treatment is a multiplier: x zero effort = zero." Inches over kilos.
- Kept OFF the page: drug names and doses, "3-5 kg a month", claims about pharma companies, microdosing organ
  benefits, "IV burns/flushes fat".

## Visual system (lp-weight-management)
- Scroll-triggered, once-only motion; all off under prefers-reduced-motion. No JS libraries.
- Components: live biomarker panel (hero), count-up credentials, press marquee, BMI cut-off infographic,
  animated trial bar/line charts (dark band), layered approach stack, programme cards, step progress line, team grid.

## Typography fix (ALIV-wide)
- Gordita's kerning squeezes the space after a full stop (~half width), so text reads "one.Each".
  Fix: body{font-kerning:none} with headings back to normal. Snippet for the main site: reference/full-stop-spacing-fix.css.

## Speed rules for every LP
- Self-host brand fonts in the LP folder (alivtherapy.in fonts send no CORS headers, so they break on other domains).
  Preload both woff2 files. No Google Fonts.
- Preload the hero image (small version under 700px, full version above). Team/inline images max 480px wide, WebP q~74.
- Clarity and the Meta Pixel library load after the page `load` event; gtag stays async. fbq calls queue, so nothing is lost.
- Animate only transform/opacity; pause infinite animations off-screen; respect prefers-reduced-motion.
- Baseline (Nov 2026, weight-management LP): ~140 KB first load on mobile, ~200 KB after a full scroll, CLS 0.

## Compliance rules for copy
- Every clinical claim gets a citation and an evidence label. No guarantees, no before/after.
- Never name or promote prescription drugs in copy (Indian ad rules + Meta/Google policy);
  medication = "doctor decides after assessment".
- No body-shaming / negative self-image hooks in weight-loss copy (Meta policy).
- NAD+ (Rish, Dec 1): NEVER say NAD+ drops/declines/falls with age (no 'levels fall with age', 'lower in older adults',
  'decline in your sixties'). Frame it as what SPENDS NAD+: inflammation, poor sleep, long sitting, alcohol, stress.

## Photo library (Google Drive "Ambiance Images", reviewed Nov 2026)
- All photos are the Pune clinic: 603/604 Kumar Business Centre, Bund Garden Rd, Pune 411001 (shared floor with
  Solo Clinic IVF & ObGyn; door plaque lists +91 77199 88811). No Mumbai photos exist in Drive.
- Good ALIV/unbranded: Praveen shoot "All" (IV lounges, DSC03105/03058/02962/02973, IV bag, BP check),
  "Photo" (ALIV wall logo 04258, green wave panel 04274, waiting area 04271), ALIV Ambiance phone shots
  (reception 142248, waiting 142610, lounge 142020/142031, consultation 142314).
- Do NOT use: anything Solo-branded (scrubs, signs, IVF awards, gynae/gastro rooms), patient on IV (no consent),
  readable drug labels (lidocaine), "FatLoss & MetaBoost IV" poster ("No Side Effects" claim), patient letters,
  construction shots (04227-04238). Religious idols/guru portraits: team decision.
- Mumbai photos (Drive "Mumbai centre" > "ALIV - Mumbai Launch" > Interior, "Mumbai ALIV facility", folder
  1s7qUvG3… with IMG_33xx/AAB_ DSLR frames): gallery uses IMG_2658 reception, IMG_3313 lounge, IMG_2654 bay,
  IMG_2655 consultation, IMG_3318 waiting, D91C… lounge bay, AAB_1734 logo wall, AAB_1680 "new location" sign.
  Do NOT use: patients on IV (IMG_3315/3316, Still Image 1/2, C_B012xx DSLR), launch guest group photo,
  street signage (lists "FatLoss Max"), award frames (IVF content; crop out). No styled Mumbai exterior exists.
- Missing: styled building exteriors (both cities), team at work with consent; oversized (>10 MB) launch DSLR
  frames AAB_1686–1979 were not reviewed.

## Clinic addresses (alivtherapy.in contact block, Nov 2026)
- Pune: 6th Floor, Kumar Business Centre, Bund Garden Rd, Pune 411001.
- Mumbai: 7th Floor, K L Regalia, Linking Rd, above Helios Luxe Showroom, Khar West, Mumbai 400052.

## Labs
- labs/r3f-test: Vite 8 + React 19 + Tailwind v4 (@tailwindcss/vite) + React Three Fiber 9 / drei 10 test scene
  (spinning torus knot, OrbitControls, local Lightformer studio lights, Tailwind colour toggle). npm run dev.

## Working style (Rish)
- Current preview of every LP is named preview/LATEST-lp-<page>-preview.html (builders write these names); older drafts keep plain names.
- After every round of edits, give a numbered list of the changes made (grouped by section, matched to the reviewer's notes) plus what is still pending.
- RunPod: if Rish hasn't replied within 30 minutes while a pod is running, STOP the pod. Every pod start gets a send_later
  check-in at +30 min and a self-stop at the end of the job inside the pod.
- Report every task in money and time: est. minutes/hours + $ cost (GPU $/hr x time) before and after.

## Open items
- REMINDER (next RunPod session): generate medical-grade cell images for the NAD+ LP (Rish found the SVG cells
  "amateurish"). Full plan, prompts, specs and backup models: reference/nad-image-plan.md. Primary FLUX + Kontext;
  backups Qwen-Image(-Edit), HiDream-I1, SD3.5/SDXL+ControlNet, Gemini image / Imagen 4, gpt-image-1; video Wan 2.2.
  Ask Rish whether RunPod runs ComfyUI or a FLUX endpoint, and which FLUX version (licence).
  RUN SHEET at the bottom of the plan: A 3D source stills -> B image-to-3D (Hunyuan3D-2/TRELLIS) GLBs -> C scene stills
  -> D Wan loops -> E hero. Hand-off via a Google Drive folder (3d-sources/, models/, stills/, loops/, hero/).
  Session Nov 30 (stopped at 11:35 pm): pod 5ue9thvd9zmkpo (Rishi's reel pod, migrated; rsync exit 23 = partial copy,
  check /workspace). ComfyUI address https://5ue9thvd9zmkpo-8188.proxy.runpod.net is allowed in the environment but
  nothing answered on 8188 (ComfyUI not started or port not exposed). RunPod API keys saved for rest.runpod.io (502
  upstream from here) and api.runpod.io (401: key likely needs Read/Write). SSH not usable from cloud. Next: start
  ComfyUI on 8188 (expose HTTP port 8188), then run the run sheet via its API.
  Pod 5ue9thvd9zmkpo is a `runpod-slim` template with NO ComfyUI: don't reuse it. Next time: new pod, L40S/RTX 6000
  Ada 48 GB, a ComfyUI template with FLUX preinstalled, 150 GB+ network volume, HTTP 8188 exposed; allow the new
  <podid>-8188.proxy.runpod.net host, check /system_stats + /object_info for models, then run A-E.
  Dec 1: Runpod MCP plugin connected (exec-pod runs commands inside pods, no SSH needed). Pod ohs6lm217gbvr0
  (aliv-nad-comfyui, L40S US-TX-3, $1.09/hr) + network volume glorious_apricot_wildfowl (btkpvph4z8, 150 GB) at
  /workspace; ComfyUI at /workspace/runpod-slim/ComfyUI. Global volumes (strict_jade_swallow) crash the template: never
  attach. Model: FLUX.1-schnell fp8 (Apache 2.0, commercial OK; FLUX.1-dev is non-commercial). Estimate A-E ~2.5 h GPU.
  RUN A-E DONE Dec 1 (pod stopped 05:45 UTC; 124 min GPU = $2.26). Assets in landing-pages/lp-nad/explorer/assets/:
  models/*.glb (Hunyuan3D-2, meshopt+webp, ~220-330 KB each: mito, nucleus, cell, dna, senescent, atpsynthase;
  lysosome + immune dropped = code-drawn), scenes/<job>-1536|900.webp (FLUX picks), loops/<job>.mp4 (Wan 2.2 TI2V-5B,
  4 s 960x600, 90-220 KB; weak: redox, inflammation). img/ai/hero-1536|768.webp, cell-sick|mid|healthy.webp.
  Scripts: reference/runpod/ (gen.py FLUX, hy3d.py Hunyuan, vid.py Wan, setup_hy3d.sh + fixes: CPATH nvidia/cu13/include,
  torchvision cu132, transformers 4.48.3, diffusers 0.32.2, pymeshlab 2023.12.post3). File transfer: python http.server on
  pod port 8080 under a random path (ComfyUI password via network secret returned 401). Hunyuan licence: commercial OK
  <1M MAU, not EU/UK/KR. Pod ohs6lm217gbvr0 TERMINATED Dec 1 (volume btkpvph4z8 kept: holds all outputs + models).
- v1.4 (Dec 1, assets wired): hero NOW = plain healthy cell (img/ai/hero-cell-900|520.webp, no dim filter, per Rish); was render of mito.glb (three bean-shaped mitochondria, teal bg; the FLUX hero looked like
  red blood cells, rejected) img/ai/hero-mito-900|520.webp, preloaded, radial mask, still dims/recharges via --e.
  Drain check = 3 AI cells (sick/mid/healthy) cross-faded by --h (old SVG .dm parts gone). Explorer: mito.glb = the Energy
  mitochondrion, senescent.glb = top-right neighbour (procedural fallback if load fails); tap a job -> fly in -> Wan loop
  fades in over the canvas (poster = FLUX still), plays 2x (8 s), procedural scene + labels hidden while video plays,
  HUD says 'illustration'. Assets via asset(): window.CX3D_ASSETS (preview data URLs) or CX3D_BASE (default ./explorer/).
  vite emptyOutDir=false (it wiped explorer/assets once). Preview builder now in repo: tools/build_preview_nad.py (6.8 MB).
- Dec 1: explorer overview = realistic cut-away cell (cell.glb, 6.4 wide, cut face at z 0.15; drawn cell kept only as
  load-failure fallback). Hemisphere + key light added, bloom softened (threshold 0.7). Hotspots moved: Energy (-0.62,-0.9),
  Autophagy (1.28,-0.8) onto real mitochondria. HUD: 'Human cell, cut away to show the inside'.
- Dec 1: '38% Cell energy' chip, 'Scroll to recharge' cue, nav energy meter and their recharge script REMOVED (per Rish).
- v1.5 (Dec 1, Rish review): softer palette (midnight #0F3836, glow #93DCD2, mito #E9A27E, ambient dimmed; explorer bg
  matched). REMOVED: drag-your-age graph (#age), Where explored (#explored), salvage pathway (#pathway), horizontal checks
  form in #how. NEW #benefits after #what: '8 benefits' wheel (NAD+ drop centre, 8 nodes + chips, auto-tour, card with
  evidence tier + cite): cellular renewal 8, body clock 9, healthy aging 1-3, focus 2, skin 1, oxidative stress 1,8,
  metabolic 5 (Yoshino 2021 RCT, replaced Bertoldo), mental health 10 (Savitz 2020, mostly preclinical; 'not a treatment for
  depression'). Drain check = 'Tick your symptoms' (8 symptoms; more ticks = sicker cell; result -> readiness). 'Power to
  turn fuel into energy'. Spelling 'aging' (reference titles keep journal spelling). Team: Sunita (MD & Founder), Rajesh
  (MD), Rishi, Samta, Sonali, Labhdy (thyroid and energy), Dr Sattyasheel Naik (recovery, joints); Bhonde removed.
- v1.6 (Dec 1, Rish: 'brighter, a ray of hope'): bright theme layered on top (cream #FFFAF0 + sunrise ambient: gold top-right,
  peach, mint), dark green text, white glass cards, gold-to-teal h1 em, green logo on light nav (58px desktop / 48px phone),
  hero + drain cells cut out to transparent WebP (no dark square), symptom meter + lead boxes + booking card light with
  readable text. 3D explorer window stays dark teal (microscope view).
- Dec 1: salvage pathway section REVERTED to v1.0 (simple animated SVG: broken down outside -> carried in -> rebuilt
  inside, 3 steps) per Rish. The detailed enzyme version (ENPP1/CD73/CD38/NRK/NAMPT/NMNAT stepper) is in git 9b31d2d.
- Rish's knowledge base is in Obsidian on his Mac. Not reachable yet (Remote Control from cloud showed no folders,
  Nov 30). Options: run session on the Mac in ~/ALIV, or copy vault to Google Drive / GitHub (Obsidian Git).
- Forms post to the page itself: works only when hosted on alivtherapy.in beside the /lp-nad-plus/ form handler.
- Weight LP proof line: real count of weight plans or one patient quote (experience only). Confirm Dr Labhdy = thyroid.
- WhatsApp number for chat hand-off: Rish to confirm (single constant WA_NUMBER in the chat script).
- Form backend must accept hidden fields `chat_summary`, `form_position`, `readiness` (and `interest` on mini forms).
- AI pre-consultation video file + poster.
- "Medically reviewed by [DOCTOR NAME]" placeholder on NAD+ and fat-loss pages.
- Confirm which Dr Naik for the team grid (used Dr Sattyasheel Naik, Orthopaedic Surgeon).
- +91 77199 88811 is on the Pune door plaque; confirm it is the WhatsApp/Wati line. Founding year 2015 vs 2016.
