# Review: Skin v4 + Weight v1 (ad-creative + marketing-council), 2 Dec 2026

> Council section is a simulation built from each advisor's published frameworks, not their actual review.

## A. ad-creative checks
| Check | Skin v4 | Weight v1 | Fix |
|---|---|---|---|
| Character limits (primary ≤125, headline ≤40) | Pass | Pass | — |
| AI tells (contrast reveals, pile-ons, em dashes) | Pass | Pass | — |
| **Hook = 3 parts that don't repeat** (visual, VO, caption) | **Fail**: reel 0–3 s VO and caption say the same line | **Fail**: same | VO says the line; caption names the stake; visual shows the evidence (see §D) |
| **Angle diversity** (3–5 angles per pillar) | **Fail**: one angle (surface vs. inside) | **Fail**: one angle (plateau) | Add 2 angles per pillar (§D) |
| **Test hypothesis that can lose** | Missing | Missing | Added in §E |
| **Grounding** (real reviews, comments, winning ads) | **Missing**: hooks are hypotheses | **Missing** | Collect 20–30 ALIV Google reviews + consult quotes into `pillar-ads/inputs/` before scaling |
| Format tier | Object-only carousel + generated reel = supporting tier | Same | Add one person-fronted reel per pillar (everyday Indian professional, not a doctor, not shown as a client; rule 9) |
| Offer specificity | Card 4 promise is abstract | Card 4 promise is abstract | Say what the consult gives: "Reports read. A written plan you keep." |

## B. Council (Ogilvy, Schwartz, Hopkins; Sutherland as dissenter)
**Schwartz — awareness and sophistication.** Weight and Skin buyers are solution-aware in a sophisticated market: they have heard every diet and every glow claim. His framework says claims are worn out, so the *mechanism* must sell. The scripts already carry mechanisms (leptin/ghrelin, insulin lock; fibroblasts, vitamin C) but bury them on cards 2–3. For this stage he would test the mechanism as the hook. **Bottom line:** move the mechanism up front in one variant.

**Ogilvy — promise and facts.** Strengths: specific facts, captions that work as mini-ads, brand + promise on the final card. Weakness: the promise ("builds the plan around your metabolism") is not a benefit the reader can picture. He would make the final card concrete and keep the science, since facts sell. **Bottom line:** sharpen the promise, keep the facts.

**Hopkins — reason-why and testing.** The planner numbers (72.4 · 72.1 · 72.3 · 72.2) and "Vit C — day 41" are exactly the specificity he valued. He would object to removing the consultation price: a concrete, low-risk first step is the "sample" that sells. He would insist no hook is chosen by opinion; run small, keyed tests. **Bottom line:** test hooks head to head; reconsider showing the first-step price.

**Sutherland (dissent) — psycho-logic.** The scripts solve a logical problem (explain biology). The psychological problem is different: these people fear having wasted effort and fear being judged. Reassurance may beat explanation. His counterintuitive version: give permission, not correction ("Keep the walks. Add what they can't reach."), and frame the consult as a second opinion on what they already do. **Bottom line:** test a permission-led variant with less science.

## C. Where the council disagrees
1. **Mechanism in the hook (Schwartz) vs. situation in the hook (current scripts).** Trade-off: curiosity about "why" vs. instant recognition of "that's me". Settle by A/B on thumb-stop and cost per lead.
2. **Science depth (Ogilvy, Schwartz) vs. reassurance (Sutherland).** Trade-off: authority vs. emotional relief. Settle by testing a low-science permission variant against the current version.
3. **Show the first-step price (Hopkins) vs. no price (user decision, 2 Dec).** Trade-off: concreteness and risk-reversal vs. avoiding price-led framing. Decision stays with the user; flagged only.

## D. Recommended changes
**Reel hooks (split the 3 parts):**
- Skin: Visual = mirror sheen fading morning → lunch. VO = "The morning glow fades by lunch." Caption = "Skincare works on the top layer."
- Weight: Visual = hand writing "72.2" under three near-identical numbers. VO = "Daily walks. Same number for three months." Caption = "The body adapts to eating less."

**Final card promise (both):** headline stays; text becomes concrete:
- Skin: "Doctor-led IV nutrient therapy. Your reports read, a written skin plan you keep."
- Weight: "Doctor-led metabolic therapy. Your reports read, a written plan built on food and movement."

**New angles (hook matrix):**
| Pillar | Angle | Card 1 hook | Motivation |
|---|---|---|---|
| Weight | Mechanism (Schwartz) | "Why the scale stalls after the first few kilos." | Curiosity, solution-aware |
| Weight | Permission (Sutherland) | "Keep the walks. Add what they can't reach." | Relief from wasted effort |
| Weight | FAQ objection card | "Is this a weight-loss injection? Here's what happens at ALIV." | Safety |
| Skin | Mechanism | "Where your glow is made: two layers down." | Curiosity |
| Skin | Permission | "Keep your skincare. Feed the layer it can't reach." | Relief, no judgement |
| Skin | FAQ objection card | "Is this a whitening drip? No. Here's what it does." | Trust, values |

Check before use: FAQ-card wording must pass rule 7 (no statement about the viewer's health) and Meta's weight-loss policy.

## E. Test hypotheses (can lose)
1. Weight mechanism hook beats plateau hook on **cost per lead by ≥15%**, women 35–50, Pune ad set, after ≥1,000 impressions each.
2. Skin permission hook beats surface-vs-inside hook on **thumb-stop rate (3-s views ÷ impressions) by ≥10%**, women 38–48, both cities.
3. FAQ objection card beats mechanism hook on **form completion rate** (leads ÷ form opens), both pillars.
4. Concrete final-card promise beats abstract promise on **CTR to form by ≥10%** (single-variable test).

## F. Next inputs needed
- 20–30 real ALIV reviews and consult quotes (`pillar-ads/inputs/reviews/`).
- Any past ALIV ad screenshots with results (`pillar-ads/inputs/winning-ads/`).
- Comments from past ALIV ads (`pillar-ads/inputs/comments/`).
