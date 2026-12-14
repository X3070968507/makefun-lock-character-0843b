# Lock the Character, Lock the Look

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/X3070968507/makefun-lock-character-0843b/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

One reusable AI video formula for a short animated story that keeps the same character recognizable across scenes, shots, expressions and poses, with a constant voice: a never-rewritten Character Bible and identity anchors, a shot prompt template, continuity controls (seed, reference images, LoRA/adapter, wardrobe/props/background, transitions), sound design (voice profile, dialogue timing, lip-sync, ambience/music/SFX), QC (upscale, interpolation, artifact/flicker checks, export), and a troubleshooting checklist — compressed into a single dense structured formula.

## Entry

> LOCK FORMULA — 1) Character Bible (never rewrite): reference sheet (front/side/back, neutral+6 expressions, 3 poses, palette) + identity anchors verbatim every prompt: [name, age, face/eyes/nose, hair, signature outfit+colors, proportions, mark]. 2) Shot: '[anchors], [action/expression], [wardrobe/prop state], [location], [camera: size+angle+move], [lighting/time], [style] --negative: new face, outfit change, extra fingers, morphing, flicker'. 3) Continuity: same seed + reference image/LoRA/adapter, fixed weight; locked palette/wardrobe/props; storyboard, first/last-frame bridging, match cuts on action/eyeline. 4) Voice: one profile/clone, fixed pitch/pace/accent; dialogue timed to shot, lip-sync, room tone; ambience/music/SFX ducked under lines. 5) QC: upscale, interpolate, deflicker, frame-check vs Bible, color-match, export master+captions. FIX: face drifts→raise reference weight, lower motion; outfit morphs→repeat anchors, simplify action; voice shifts→reuse profile, re-time.

(994 characters, 112 words; gate 1–1000 characters.)

## Run

```bash
python3 main.py
```

Writes the entry text to `/output/entry.txt` (falling back to `./output/entry.txt`) and validates it against the 1000-character gate.

## Test

```bash
python3 test_entry.py
```

## License

MIT — see [LICENSE](LICENSE).
