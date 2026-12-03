# Shaadi LP: background imagery and video plan

Page: `landing-pages/lp-shaadi/index.html` (wireframe v0.3). Every scene has a `data-video` slot: one still (poster, loads first)
and one 4-6 s silent loop. Phone is the main screen, so every asset is made **vertical 9:16 first** (1080x1920), plus a
16:9 crop (1920x1080) for desktop.

## The feeling
Joy, excitement, happiness. A wedding week seen from the inside, the way a friend with a camera remembers it: laughter
mid-sentence, petals in the air, warm light, hands and colour. Celebration, never "fixing" anyone.

## Rules for every frame
- **Composition for text.** Text sits over the middle and lower half of the screen. Keep the subject and faces in the **top 40%**;
  the lower 60% soft (bokeh, fabric, petals, out-of-focus crowd). The page adds a gradient, so no hard detail there.
- **Light.** Warm, golden, soft. Morning gold for haldi, fairy lights for mehendi and sangeet, firelight for phere,
  chandelier warmth for reception.
- **People.** AI-generated or licensed models only. Never real patients, never anyone recognisable without consent.
  A mix of Indian skin tones, body types and ages (grandparents, cousins, friends). Bride AND groom; families together.
- **Ad rules.** No before/after, no scales or measuring tapes, no "transformation", no body comparisons, no medical
  props (no IV bags, needles or clinic) in the wedding scenes. Weight-management scene shows people dancing and
  having fun, not bodies.
- **Respect.** Rituals shown warmly and accurately. No deity close-ups, no priests' faces in focus, no mocking or
  exaggeration. Rish to confirm the scene names fit our audience.
- **Brand.** Colour accents can lean marigold, rose and gold; ALIV teal appears only in the page UI, not forced into scenes.
- **Video.** 4-6 s, seamless loop (first and last frame close), slow camera (gentle push-in or drift), 24 fps, no cuts,
  no text, no logos, no sound. Target 150-300 KB per phone loop after compression.

## Shared prompt pieces
Style suffix (add to every still):
`candid documentary wedding photography, joyful, warm golden light, shallow depth of field, soft bokeh, vibrant but natural
colours, 35mm film look, vertical 9:16 composition, main subject in the upper third, soft out-of-focus lower half, no text,
no watermark, no logos`

Negative (where the model supports it):
`text, letters, watermark, logo, distorted hands, extra fingers, plastic skin, oversaturated, harsh flash, medical
equipment, syringe, iv bag, scale, measuring tape, before and after, sad, crying, dark mood`

## Scene by scene

| # | Scene | Still prompt (add the style suffix) | Video motion prompt |
|---|---|---|---|
| 1 | **The invite** | an ornate Indian wedding invitation card opening on a table scattered with marigold petals and rose petals, warm morning window light, gold foil details, petals falling through the air | petals drift down slowly, the card flap opens a little, soft light flicker, slow push-in, loopable |
| 2 | **Planning table** | close-up of happy hands of a young Indian couple and their friends choosing between colourful invitation cards and fabric swatches on a wooden table, laughter, chai cups, marigold strings in the background | hands pick up and swap cards, a friend laughs and points, gentle camera drift, loopable |
| 3 | **The date** | a wall calendar with one date circled in red lipstick, a bride's hand with bangles pinning a marigold to it, sunlit room, excited mood | the marigold is pinned, bangles shimmer, light moves across the wall, loopable |
| 4 | **Haldi = Glow** | joyful haldi ceremony, a young Indian bride in a yellow outfit laughing as cousins smear turmeric paste on her cheeks, marigold flower canopy, bright morning sunlight, yellow and orange tones, glowing skin | cousins playfully dab haldi, bride laughs and throws her head back, petals fall, slow push-in, loopable |
| 5 | **Mehendi = Energy** | lively mehendi night, a bride with intricate henna on her hands smiling while friends dance around her, fairy lights, green and pink drapes, cushions, warm evening glow | friends sway and clap, fairy lights twinkle, the bride raises her hennaed hands proudly, loopable |
| 6 | **Sangeet = Weight management** | energetic sangeet dance floor, a happy Indian couple and friends dancing together, colourful stage lights in pink and violet, confetti in the air, everyone smiling, fun not posed | the couple twirls, friends dance in rhythm, confetti drifts, light beams sweep slowly, loopable |
| 7 | **Saat phere = the plan** | close-up of the sacred wedding fire, a bride's and groom's hands tied with a red cloth knot, marigold garlands, warm firelight, soft smoke, reverent and joyful | flames dance gently, the couple's hands move slowly forward in a circle, embers float upward, loopable |
| 8 | **Family = safety + groups** | an Indian family getting ready together, mother fixing the bride's dupatta, grandmother smiling, sisters taking a selfie in a mirror, warm room light, garlands on the dressing table | mother adjusts the dupatta, sisters laugh at the phone, grandmother claps softly, loopable |
| 9 | **Reception = Why ALIV** | elegant Indian wedding reception, couple on a flower-decked stage greeting smiling guests, chandeliers and warm golden fairy lights, champagne and gold tones, joyful and graceful | slow pan across the glowing stage, guests raise hands to bless the couple, lights shimmer, loopable |
| 10 | **Questions** | a bride and her best friend sitting on a bed among wedding outfits and jewellery boxes, chatting and laughing, soft afternoon light, cosy and happy | the friends laugh and lean in, light shifts softly, a dupatta flutters, loopable |
| 11 | **RSVP card** | (still only, no video) maroon and gold textured invitation paper with subtle paisley foil, a few marigold petals and a red thread at the edges, top-down, empty centre for the card | (none, or a 3 s loop of petals settling at the edges) |

## How we make them (next RunPod session)
- Stills: FLUX.1-schnell (Apache 2.0, commercial OK) on the network volume `glorious_apricot_wildfowl`, 4 seeds per scene,
  1088x1920 (9:16) + 1920x1088 (16:9). Script: `reference/runpod/gen.py` with a jobs file per scene.
- Loops: Wan 2.2 TI2V-5B image-to-video from the picked still (`reference/runpod/vid.py`), 4 s, 24 fps, 720x1280 for
  phones and 1280x720 for desktop; compress with ffmpeg (CRF ~30, faststart, muted).
- Review: I pick the best seed per scene against the rules above (hands, faces, respect, no medical props), you approve.
- Estimate: ~1.5 h on an L40S (~$1.60). FLUX.1-dev or a paid model (for more realistic faces) only if you approve the
  licence or cost.
- Page wiring: poster loads first, loop only when the visitor is one scene away, stills only under reduced motion or
  data-saver; weight per scene ~150-300 KB on phones.
