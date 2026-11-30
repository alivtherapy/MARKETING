# NAD+ landing page: medical-grade image plan (for the next RunPod session)

Status: waiting. Do this the next time RunPod is running. Page: `landing-pages/lp-nad/index.html` (v1.1).
Goal: replace the hand-drawn SVG cells with photoreal, scientific-render images, keeping every interaction in code on top.

## Images to make

| # | Image | Variants | Used for |
|---|-------|----------|----------|
| 1 | Hero: glowing mitochondria in brand teal + warm orange, dark background, empty space on the left for the headline | 1 (+ optional 5 s loop video) | Hero. CSS dims it to 38% and recharges it on scroll. |
| 2 | Master cell cross-section: nucleus (DNA visible), mitochondria, ER, lysosomes, ribosomes | 8 edits, identical framing, one part glowing in each: mitochondria / DNA strand / nucleus halo / recycling bubble (autophagosome) / a grey senescent neighbour cell / cytoplasm balance glow / soft day-night rim light / membrane enzymes flaring | "What NAD+ does" cell diagram. Tabs crossfade between variants; code overlays pulsing rings, particles, labels. |
| 3 | Healing cell | 3: sick (shrunken, grey, broken mitochondria, debris) / recovering / healthy (plump, glowing) | The 30-second check. Blends by score. |
| 4 | Molecule icons: NAD+, NMN, NR, NAM as glowing ball-and-stick renders, transparent background | 4 | Nodes in the salvage pathway diagram (diagram and labels stay in code). |

## Prompt style (base)
"scientific 3D render, human cell cross-section, electron-microscopy inspired, photoreal, volumetric light,
shallow depth of field, deep teal and warm orange glow, dark midnight background, high detail, no text, no labels, no watermark"

Variant edits (Kontext / edit model), always: "keep the exact same composition, camera and lighting; only change ...".

## Specs
- Generate at 2048 px or more, upscale 2x (4x-UltraSharp / ESRGAN), export WebP q~75: hero 1600 + 900 wide, others 1200 + 700.
- No text in images. All labels stay in HTML/SVG.
- A doctor checks every final image for biological accuracy before go-live.
- Licence check before ads: FLUX.1 [schnell] (Apache 2.0) and FLUX Pro / Kontext Pro API are fine for commercial use; FLUX.1 [dev] has its own licence, confirm terms.

## Models, in order of preference
Primary: FLUX.1 (Pro or dev) for images, FLUX.1 Kontext for the same-framing edits.
Open-weight backups (run on RunPod / ComfyUI):
- Qwen-Image + Qwen-Image-Edit: strong photoreal, very good consistent edits (best Kontext alternative).
- HiDream-I1: strong detail and prompt following.
- Stable Diffusion 3.5 Large, or SDXL fine-tunes (e.g. Juggernaut XL) with ControlNet to lock composition across variants.
- HunyuanImage: good scientific-render look.
Hosted API backups (no GPU needed):
- Google Gemini image model ("Nano Banana") or Imagen 4: excellent at keeping the same scene across edits.
- OpenAI gpt-image-1: good at following detailed edit instructions.
- Recraft or Ideogram: good for clean molecule icons.
Video (optional hero loop): Wan 2.2 image-to-video (RunPod), HunyuanVideo or LTX-Video as backups.
Model names and versions move fast: confirm what is current on RunPod on the day.

## Build steps once images exist
1. Hero: swap the SVG for `<img>` (srcset), keep the `--e` CSS filter recharge; optional `<video>` on desktop only.
2. Cell: stack the 8 variants in one frame, crossfade on tab; overlay SVG with the same viewBox as the image for hotspots.
   Optional precise mode: cut organelle masks with SAM 2 and light them with CSS (mix-blend-mode: screen).
3. Healing cell: 3 stacked images, opacity mix by score (0-8).
4. Pathway: replace node pills with molecule icons; keep arrows, enzymes and labels in SVG.
5. Re-run QA (forms, errors, overflow, first-load weight) and rebuild `preview/lp-nad-preview.html`.
