# Credit sufficiency vs posting caps — 2026-12-22
Prices/credits checked in full-plan-scope-tier-map-2026-12-22.md. Monthly list, pre-tax; annual equivalents in parentheses.

## The four plans asked about
| Plan | $/mo | Credits | What credits buy (hero model) |
|---|---:|---:|---|
| Higgsfield Plus | $59 ($30 annual) | 1,200 | Seedance 2.5 5s720p=35cr → 34 clips; Wan 5s=7.5cr → 160; Flux image=1cr |
| HeyGen Creator | $29 ($24 annual) | 600 | Avatar 6 Turbo 20cr/min → 30 min; Avatar III 4cr/min → 150 min; Avatar V 48cr/min → 12.5 min |
| CapCut Pro | $19.99 (~$15 annual) | 1,200 | Seedance Mini 720p ≈240s total; Seedance 2.5 720p ≈100s total |
| Runway Standard | $15 ($12 annual) | 625 | Gen-4.5 12cr/s → ~52s; Turbo 5cr/s → 125s |
| **All four together** | **$122.99/mo** | — | **$81/mo annual-equivalent.** Do NOT buy all four per client: overlapping video lanes, credits don't transfer. Pick Higgsfield (ads/social) + HeyGen (avatar, Full/Elite) + CapCut (editor); Runway is the alternative lane, not an add-on. |

## Posting caps being tested
Lean 12 posts / 2 videos×15s · Assistant 30 posts / 8×30s · Full 60 posts / 20×60s · Elite (proposed) Full volume + live Nuance avatar 1,000min + ~8 HeyGen avatar videos.
Image posts are cheap everywhere (1–2cr/image Higgsfield; Gemini Nano Banana daily caps): 12/30/60 posts ≈ 12–120cr — never the bottleneck. **Video seconds are the bottleneck.**

## If we generated every video second with AI: NO above Lean
Full-length AI generation burn (one clean take, no retries):
- Higgsfield Seedance 2.5 (7cr/s): Lean 30s=210cr ✓ · Assistant 240s=1,680cr ✗ (>1,200) · Full 1,200s=8,400cr ✗✗
- CapCut Seedance Mini (5cr/s): Lean 150 ✓ · Assistant 1,200 = exactly cap, zero retries ✗ · Full 6,000 ✗
- Runway Gen-4.5 (12cr/s): Lean 360 ✓ · Assistant 2,880 ✗ · Full 14,400 ✗
- HeyGen Turbo (20cr/min): even all-avatar Full 20min=400cr ✓ (only lane that fits full-length, because it's a talking head, not scene generation)
Retries make it worse: budget 1.5–2× generations per kept clip (owner review gate = more rejects). Full-length generation at Assistant/Full caps would need Higgsfield Ultra 9k / Runway Max-class plans — margin killer, never promise it.

## Production recipe that DOES fit: hero clip + edit
Generate a 5–8s AI hero clip per video; reach 15/30/60s with CapCut editing — templates, captions, client footage/photos, Pomelli assets, motion graphics. Burn at 5s hero, 2× retry budget:
| Lane | Lean 2 vid | Assistant 8 vid | Full/Elite 20 vid | Fits? |
|---|---:|---:|---:|---|
| Higgsfield Seedance 2.5 (35cr/clip) | 140cr | 560cr | 1,400cr | Lean ✓ Assistant ✓ Full ~over by 200 — mix Wan/Kling clips (7.5–18.75cr) or Gemini Veo Lite for overflow ✓ |
| CapCut Mini (~25cr/clip) | 100cr | 400cr | 1,000cr | ✓ all tiers, inside 1,200 |
| Runway Turbo (25cr/clip) / Gen-4.5 (60cr) | 100/240 | 400/960 | 1,000/2,400 | Turbo ✓ Lean/Assistant, over Full; Gen-4.5 Lean only |
| HeyGen Turbo avatar subset (30–60s each) | — | — | 8 avatar vid = 80–160cr | ✓✓ inside 600; Avatar V would be 192–384cr, still ✓ |
| Gemini Pro Flow (Veo Lite 8s=10cr) | 40cr | 160cr | 400cr | ✓✓ inside 1,000/mo + 50/day free pool — the volume safety valve (commercial licence unstated, disclose) |

## Verdict per tier
- **Lean:** easily enough. Gemini Pro + CapCut Free covers it; none of the four paid plans required.
- **Assistant:** Higgsfield Plus alone is enough with hero-clip recipe (560/1,200cr at 2× retries, images included). CapCut Pro optional.
- **Full:** enough ONLY with hero-clip recipe + model mixing + Gemini overflow. Higgsfield Plus + HeyGen Creator + CapCut Pro = $107.99/mo stack lane ($69 annual). Runway Standard does not add capacity that matters — skip unless client wants Runway-specific VFX/editing (Aleph), then it replaces, not stacks.
- **Elite:** same as Full + Nuance 1,000min ($100) + Gemini Ultra ($99.99, 10,000 Flow cr) removes the Full tightness entirely. HeyGen Creator still enough for avatar videos; Nuance is live conversation, separate meter.
- **All four together $122.99/mo** is redundant spend; the right buy per tier is in the tier map. Annual billing: $81/mo equivalent for all four, $69 for the Full trio.
- Guardrails: cap = videos delivered, not generations; 1 revision included (already in matrix); hero-clip recipe written into production SOP so caps stay honest; overage video $2.50/s min $50 already priced.
