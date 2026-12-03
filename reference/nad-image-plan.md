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

---

## Cell explorer: microscope view + 8 zoom scenes (prompt sheet, ready for RunPod)

How the section works on the page: with nothing tapped, a live fluorescence-microscope view of one cell.
Tap a job: the view zooms into the right spot, the scene plays its cycle twice, then zooms back out.
Each scene = 1 still (FLUX) + 1 short loop (Wan 2.2 image-to-video, 5 s, seamless). Labels are added in code, never in the image.

Shared style suffix for every prompt:
"scientific 3D medical visualisation, photoreal, cinematic macro, volumetric light, shallow depth of field,
deep teal and midnight background, warm orange mitochondrial glow, cyan highlights, ultra detailed, 16:10,
no text, no labels, no watermark, no logos"

### 0. Overview: the cell under the microscope
Science: fluorescence (confocal) image of one human cell: DNA stain in the nucleus, mitochondria stain in the cytoplasm,
actin/microtubule fibres. A flattened senescent neighbour cell at the top-right edge, a small immune cell at the bottom-left.
Still prompt: "confocal fluorescence microscopy image of a single human fibroblast cell, nucleus glowing soft cyan-blue,
branching tubular mitochondria network glowing orange-red throughout the cytoplasm, faint green cytoskeleton fibres,
dark background, circular microscope field of view with soft vignette, a larger flattened dim cell at the top-right edge,
a small round immune cell at the bottom-left edge" + style suffix.
Video prompt: "very slow drift, mitochondria gently wriggle and shimmer, subtle focus breathing, loopable".

### 1. Energy (mitochondria, electron transport chain)
Science: NADH from the TCA cycle hands 2 electrons to Complex I on the inner mitochondrial membrane and becomes NAD+ again.
Electrons pass to Complexes III and IV (oxygen is reduced to water); the complexes pump protons; protons flow back through
ATP synthase, which spins and makes ATP. NAD+ returns to the TCA cycle to pick up more electrons. (Established biology.)
Still: "close-up inside a mitochondrion, folded inner membrane cristae, protein complexes embedded in the membrane,
a turbine-like ATP synthase complex, glowing electrons travelling along the membrane, small bright energy particles released"
+ style suffix.
Video: "electrons flow along the membrane chain, ATP synthase rotor spins, bright ATP particles pop out, loopable, twice per loop".

### 2. DNA repair (PARP1)
Science: PARP1 binds a break in the DNA strand and uses NAD+ to build branched poly(ADP-ribose) chains, which call in repair
proteins (e.g. XRCC1, ligase) that seal the break. Each chain consumes NAD+ and releases nicotinamide. (Established biology.)
Still: "macro of a DNA double helix inside the nucleus with a visible break in one strand, a protein enzyme clamped at the break,
branched glowing chains growing from the enzyme, repair proteins arriving" + style suffix.
Video: "glowing branched chains grow from the enzyme, repair proteins dock, the broken strand rejoins, loopable".

### 3. Sirtuins (SIRT1 in the nucleus)
Science: SIRT1 removes acetyl tags from histones and other proteins. Each reaction uses one NAD+ and releases nicotinamide.
This changes how tightly DNA is packed and which genes are switched on. (Established biology.)
Still: "inside the nucleus, DNA wrapped around histone protein spools like beads on a string, small glowing tags on the histone
tails, an enzyme removing a tag" + style suffix.
Video: "the enzyme moves along the spools plucking off glowing tags, the chromatin tightens slightly, loopable".

### 4. Autophagy and mitophagy
Science: NAD+-dependent sirtuins help switch on autophagy. A membrane cup (phagophore) wraps a damaged mitochondrion into an
autophagosome, which fuses with a lysosome; the contents are broken down and recycled. Strongest evidence is preclinical.
Still: "a damaged dim mitochondrion being enveloped by a curved double-membrane cup inside the cytoplasm, a lysosome nearby
glowing amber" + style suffix.
Video: "the membrane closes around the damaged mitochondrion, the bubble fuses with the lysosome and the contents dissolve
into small particles, loopable".

### 5. Senescence
Science: senescent cells stop dividing and release inflammatory signals (SASP). These signals raise CD38 on nearby immune
cells, which consumes NAD+; lower NAD+ makes repair harder, so more cells tip into senescence. Mostly preclinical.
Still: "a large flattened grey senescent cell with a dull enlarged nucleus beside healthy glowing cells, faint orange
inflammatory particles drifting out of the grey cell" + style suffix.
Video: "inflammatory particles seep out of the grey cell toward neighbours, the healthy cells' glow flickers, loopable".

### 6. Redox balance (NAD+ / NADH)
Science: in glycolysis and the TCA cycle, NAD+ picks up electrons and becomes NADH; in the mitochondria NADH gives them away
and becomes NAD+ again. The NAD+/NADH ratio tells the cell whether to burn fuel or store it. (Established biology.)
Still: "two kinds of glowing molecules shuttling between the cytoplasm and a mitochondrion, one cyan and one orange,
a sugar molecule breaking apart" + style suffix.
Video: "cyan molecules turn orange as they pass the sugar breakdown, orange turn back to cyan entering the mitochondrion, loopable".

### 7. Body clock
Science: the clock proteins CLOCK:BMAL1 switch on the NAMPT gene in a daily rhythm, so NAD+ rises and falls over 24 hours;
NAD+-activated SIRT1 feeds back on CLOCK:BMAL1, closing the loop (Ramsey 2009, mice; doi:10.1126/science.1171641).
Still: "a cell nucleus with a soft circular day-night light gradient sweeping around the cell, warm sunrise light on one side
and cool moonlight on the other" + style suffix.
Video: "light sweeps around the cell like a clock hand, the cell's glow rises and falls with it, loopable".

### 8. Inflammation (CD38)
Science: during inflammation, immune cells (macrophages) raise the enzyme CD38 on their surface, which breaks NAD+ down
into nicotinamide and ADP-ribose, lowering NAD+ in the tissue. Mostly preclinical (Camacho-Pereira 2016).
Still: "a round immune cell (macrophage) with ruffled membrane covered in small enzyme proteins, glowing particles
being pulled in and broken apart at its surface" + style suffix.
Video: "glowing particles drift toward the immune cell and are broken apart at its surface, loopable".

### Checks before use
- A doctor confirms each still is biologically plausible (no invented organelles).
- Same colour grading across all 9 so the zoom transitions feel continuous.
- Export: stills 1600 + 900 px WebP; loops 720p H.264/WebM, under 1.5 MB each, muted, playsinline.

---

## RUN SHEET (start here when RunPod is up)

Order: A. 3D source stills -> B. image-to-3D models -> C. scene stills -> D. scene loops -> E. hero.
Settings for every still: FLUX.1 (Pro/dev), 1536x1024 (or 1024x1024 for 3D sources), 28-35 steps, guidance 3-3.5,
then 2x upscale. Save as PNG. Keep the seed of every keeper and write it in the file name (e.g. `mito_s1234.png`).
Colour grade target for all: deep teal/midnight background, warm orange mitochondria, cyan highlights.

### A. Source stills for 3D models (one object, centred, plain background: image-to-3D needs this)
Shared suffix: "isolated single object, centred, full object in frame, soft even studio lighting, plain neutral
dark grey background, no shadows on background, photoreal scientific 3D render, high detail surface texture, no text"
1. Mitochondrion: "a single mitochondrion, smooth translucent outer membrane, inner membrane folded into cristae
   visible through a cut-away window on one side, warm orange-red tissue colour" + suffix
2. Cell nucleus: "a human cell nucleus, double nuclear membrane with nuclear pores, slightly textured surface,
   one bright nucleolus visible through a cut-away, soft blue colour" + suffix
3. Whole cell cut-away: "a human cell cut in half to show the inside, nucleus in the centre, mitochondria, rough
   endoplasmic reticulum, small vesicles, translucent membrane, teal and orange colours" + suffix
4. DNA segment: "a short DNA double helix segment, glossy, base pairs visible, cyan colour" + suffix
5. Immune cell: "a macrophage immune cell, round body with ruffled membrane and short projections, pale green" + suffix
6. Senescent cell: "a large flattened ageing cell, irregular outline, dull grey colour, enlarged nucleus" + suffix
7. Lysosome: "a small round lysosome vesicle, glossy translucent amber membrane" + suffix
8. ATP synthase: "ATP synthase protein complex, membrane-embedded stalk with a rotating head, scientific
   molecular render, orange and cream" + suffix

### B. Image-to-3D (each still from A -> one GLB)
Model: Hunyuan3D-2 (shape + texture) on RunPod/ComfyUI. Backups: TRELLIS, then Tripo / Meshy (paid API).
Export: GLB, textured, ~20-50k triangles each (decimate if bigger), textures 1024 px (2048 for the whole cell).
I will compress (Draco/Meshopt + KTX2) and wire them in; send the raw GLBs.

### C. Scene stills = section "Cell explorer" above (0. Overview + 1-8), shared style suffix.
### D. Scene loops = the "Video" line under each of 0-8. Wan 2.2 image-to-video, 5 s, 16-24 fps, 720p, loopable.
### E. Hero = image 1 in "Images to make" (glowing mitochondria, empty left side for the headline).

### Hand-off
Put everything in one Google Drive folder, e.g. "NAD LP assets / RunPod <date>", with subfolders
`3d-sources/`, `models/`, `stills/`, `loops/`, `hero/`. Tell me the folder name and I'll pull, check and build.
